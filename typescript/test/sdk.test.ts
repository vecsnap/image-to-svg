/**
 * `@vecsnap/sdk` on a fake `fetch` — what the hand-written layer adds to the generated one: `vectorize` sends a file as
 * the form, WAITS through a 202 and asks again with the same idempotency key; every refusal is a `VecSnapError`; the
 * generated operations are bound to the client; a webhook is checked by the Standard's own known answer. The SDK against
 * the real API is tested where the API is built, before each release.
 */
import { test } from "node:test";
import assert from "node:assert/strict";

import { unwrap, VecSnap, VecSnapError, signWebhook, verifyWebhook, WebhookVerificationError } from "../src/index.ts";

type Call = { url: string; method: string; headers: Headers; body: unknown };

function fakeFetch(answers: Array<(call: Call) => Response>) {
  const calls: Call[] = [];
  const fetch = async (input: RequestInfo | URL, init?: RequestInit) => {
    const request = input instanceof Request ? input : new Request(String(input), init);
    const call = { url: request.url, method: request.method, headers: request.headers, body: init?.body ?? (request.body ? await request.clone().text() : null) };
    calls.push(call);
    const answer = answers.shift();
    if (!answer) throw new Error(`no answer left for ${call.method} ${call.url}`);
    return answer(call);
  };
  return { fetch: fetch as typeof globalThis.fetch, calls };
}

const json = (status: number, body: unknown, headers: Record<string, string> = {}) => () =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...headers } });
const conversion = (status: string) => ({ object: "conversion", id: "c1", status, livemode: false });
const vectorized = { ...conversion("completed"), files: { web: "https://files.example/web.svg" }, filesExpireAt: "2026-10-25T12:00:00Z" };

test("vectorize: a file goes as the form, with the key, an idempotency key and the wait; a 200 is the answer", async () => {
  const { fetch, calls } = fakeFetch([json(200, vectorized)]);
  const vecsnap = new VecSnap({ apiKey: "vs_test_x", baseUrl: "https://api.example/v1/", fetch });
  const result = await vecsnap.vectorize({ file: new Uint8Array([1, 2, 3]), filename: "logo.png", options: { maxColors: 4 } });
  assert.equal(result.files.web, "https://files.example/web.svg");
  const [call] = calls;
  assert.equal(call!.url, "https://api.example/v1/vectorize");
  assert.equal(call!.headers.get("authorization"), "Bearer vs_test_x");
  assert.match(call!.headers.get("idempotency-key") ?? "", /^[0-9a-f-]{36}$/);
  const form = call!.body as FormData;
  assert.equal((form.get("file") as File).name, "logo.png");
  assert.equal(form.get("wait"), "30");
  assert.equal(form.get("options"), '{"maxColors":4}');
});

test("single lines: the `centerline` preset and its line ends are the API's own, sent as given (typed from its document)", async () => {
  // The input type is the generated document's (`VectorizeData`), so a preset the API offers is never refused by the SDK's types:
  // it once allowed `"default"` alone while the API took `"centerline"` (2026-12-03). `test:sdk` typechecks this file.
  const { fetch, calls } = fakeFetch([json(200, vectorized), json(200, vectorized)]);
  const vecsnap = new VecSnap({ apiKey: "vs_test_x", baseUrl: "https://api.example/v1/", fetch });
  await vecsnap.vectorize({ file: new Uint8Array([1]), filename: "line.png", preset: "centerline", options: { lineEnds: "flat" } });
  const form = calls[0]!.body as FormData;
  assert.equal(form.get("preset"), "centerline");
  assert.deepEqual(JSON.parse(String(form.get("options"))), { lineEnds: "flat" });
  await vecsnap.vectorize({ url: "https://example.com/line.png", preset: "centerline" });
  assert.equal(JSON.parse(String(calls[1]!.body)).preset, "centerline");
});

test("vectorize WAITS through a 202: reads the conversion until it ends (past a 429), then asks each format for its link — never the request again", async () => {
  const done = { ...conversion("completed"), unlocked: true, result: { anchorPoints: 118, fileSize: 1, formats: [{ id: "web" }, { id: "design" }] } };
  const { fetch, calls } = fakeFetch([
    json(202, conversion("processing")),
    json(429, { error: { code: "rate_limited", message: "slow down" } }, { "retry-after": "1" }),
    json(200, conversion("processing")),
    json(200, done),
    json(200, { url: "https://files.example/web.svg", expiresIn: 3600 }),
    json(200, { url: "https://files.example/design.svg", expiresIn: 3000 }),
  ]);
  const vecsnap = new VecSnap({ apiKey: "vs_test_x", fetch });
  const result = await vecsnap.vectorize({ url: "https://example.com/logo.png" }, { wait: 5 });
  assert.equal(result.status, "completed");
  assert.deepEqual(result.files, { web: "https://files.example/web.svg", design: "https://files.example/design.svg" });
  assert.ok(Date.parse(result.filesExpireAt) > Date.now() + 2_900_000, "the files last as long as the shortest link");
  assert.deepEqual(
    calls.map((c) => `${c.method} ${new URL(c.url).pathname}${new URL(c.url).search}`),
    ["POST /v1/vectorize", "GET /v1/conversions/c1", "GET /v1/conversions/c1", "GET /v1/conversions/c1", "GET /v1/conversions/c1/download?format=web", "GET /v1/conversions/c1/download?format=design"],
  );
});

test("past the 202, a failure says which conversion and which key: the caller picks the SAME one up", async () => {
  const { fetch } = fakeFetch([json(202, conversion("processing"))]);
  await assert.rejects(new VecSnap({ apiKey: "k", fetch }).vectorize({ inputKey: "inputs/x.png", idempotencyKey: "my-key" }, { timeoutMs: 10 }), (e: unknown) => {
    assert.ok(e instanceof VecSnapError);
    assert.deepEqual([e.code, e.conversionId, e.idempotencyKey], ["timeout", "c1", "my-key"]);
    return true;
  });
  const aborted = fakeFetch([json(202, conversion("processing"))]);
  const controller = new AbortController();
  const waiting = new VecSnap({ apiKey: "k", fetch: aborted.fetch }).vectorize({ inputKey: "inputs/x.png" }, { signal: controller.signal });
  setTimeout(() => controller.abort(new Error("stop")), 20);
  await assert.rejects(waiting, /stop/, "an abort ends the wait at once");
});

test("exactly one input, or none", async () => {
  const { fetch } = fakeFetch([]);
  await assert.rejects(new VecSnap({ apiKey: "k", fetch }).vectorize({}), (e: unknown) => e instanceof VecSnapError && e.code === "invalid_request");
  await assert.rejects(new VecSnap({ apiKey: "k", fetch }).vectorize({ url: "u", inputKey: "k" }), (e: unknown) => e instanceof VecSnapError && e.code === "invalid_request");
});

test("a refusal is a VecSnapError: its code, status, request id, and Retry-After", async () => {
  const { fetch } = fakeFetch([json(429, { error: { code: "rate_limited", message: "slow down", requestId: "req_1" } }, { "retry-after": "12" })]);
  await assert.rejects(new VecSnap({ apiKey: "k", fetch }).vectorize({ url: "https://example.com/a.png" }), (e: unknown) => {
    assert.ok(e instanceof VecSnapError);
    assert.deepEqual([e.code, e.status, e.requestId, e.retryAfter], ["rate_limited", 429, "req_1", 12]);
    return true;
  });
  const missing = fakeFetch([json(404, { error: { code: "not_found", message: "no conversion c9" } })]);
  await assert.rejects(new VecSnap({ apiKey: "k", fetch: missing.fetch }).conversion("c9"), (e: unknown) => e instanceof VecSnapError && e.code === "not_found" && e.status === 404);
});

test("no key, no client; the generated operations come bound to the key", async () => {
  const saved = process.env.VECSNAP_API_KEY;
  delete process.env.VECSNAP_API_KEY;
  try {
    assert.throws(() => new VecSnap(), (e: unknown) => e instanceof VecSnapError && e.code === "missing_api_key");
  } finally {
    if (saved !== undefined) process.env.VECSNAP_API_KEY = saved;
  }
  const { fetch, calls } = fakeFetch([json(200, { object: "credits", balance: 3 })]);
  const result = await new VecSnap({ apiKey: "vs_live_k", fetch }).api.getCredits();
  assert.equal(calls[0]!.headers.get("authorization"), "Bearer vs_live_k");
  assert.deepEqual(result.data, { object: "credits", balance: 3 });
});

const refusedPass = json(401, { error: { code: "invalid_pass", message: "This app's sign-in is unknown, ended or past its hour." } });

test("a pass: sent as the bearer; refused, refreshed ONCE for the calls refused together, each call made again with the fresh pass", async () => {
  let asked = 0;
  let release!: () => void;
  const held = new Promise<void>((done) => (release = done));
  const refreshPass = async () => {
    asked += 1;
    await held;
    return "vsp_fresh";
  };
  const credits = json(200, { object: "credits", balance: 3 });
  const { fetch, calls } = fakeFetch([refusedPass, refusedPass, credits, json(200, conversion("processing")), credits]);
  const vecsnap = new VecSnap({ pass: "vsp_old", refreshPass, fetch });
  const both = Promise.all([vecsnap.api.getCredits(), vecsnap.conversion("c1")]);
  await new Promise((done) => setImmediate(done));
  release();
  const [balance, read] = await both;
  assert.equal(asked, 1);
  assert.deepEqual(balance.data, { object: "credits", balance: 3 });
  assert.equal(read.status, "processing");
  // The next call carries the fresh pass from the start: no refusal, no second refresh.
  await vecsnap.api.getCredits();
  assert.equal(asked, 1);
  assert.deepEqual(calls.map((call) => call.headers.get("authorization")), ["Bearer vsp_old", "Bearer vsp_old", "Bearer vsp_fresh", "Bearer vsp_fresh", "Bearer vsp_fresh"]);
});

test("a call refused AFTER another's refresh is sent again with the new pass, never refreshed a second time", async () => {
  let asked = 0;
  let late!: (answer: Response) => void;
  const held = new Promise<Response>((done) => (late = done));
  const calls: string[] = [];
  const fetch = (async (input: RequestInfo | URL, init?: RequestInit) => {
    const request = input instanceof Request ? input : new Request(String(input), init);
    calls.push(`${new URL(request.url).pathname} ${request.headers.get("authorization")}`);
    if (calls.length === 2) return held; // B: answered only after A's refresh is done
    return request.headers.get("authorization") === "Bearer vsp_old" ? refusedPass() : json(200, { object: "credits", balance: 3 })();
  }) as typeof globalThis.fetch;
  const vecsnap = new VecSnap({ pass: "vsp_old", refreshPass: async () => (asked++, "vsp_fresh"), fetch });
  const a = vecsnap.api.getCredits();
  const b = vecsnap.api.getCredits();
  await a;
  late(refusedPass());
  await b;
  assert.equal(asked, 1);
  assert.deepEqual(calls, ["/v1/credits Bearer vsp_old", "/v1/credits Bearer vsp_old", "/v1/credits Bearer vsp_fresh", "/v1/credits Bearer vsp_fresh"]);
});

test("a pass's refresh: a form is sent again whole; no fresh pass is the refusal itself; any other 401, and a key, never refresh", async () => {
  const form = fakeFetch([refusedPass, json(200, vectorized)]);
  const vecsnap = new VecSnap({ pass: "vsp_old", refreshPass: async () => "vsp_fresh", fetch: form.fetch });
  await vecsnap.vectorize({ file: new Uint8Array([1, 2, 3]), filename: "logo.png" });
  assert.equal(form.calls[1]!.headers.get("authorization"), "Bearer vsp_fresh");
  assert.equal(((form.calls[1]!.body as FormData).get("file") as File).name, "logo.png");
  assert.equal(form.calls[1]!.headers.get("idempotency-key"), form.calls[0]!.headers.get("idempotency-key"));

  const ended = fakeFetch([refusedPass]);
  await assert.rejects(new VecSnap({ pass: "vsp_old", refreshPass: async () => null, fetch: ended.fetch }).conversion("c1"), (e: unknown) => e instanceof VecSnapError && e.code === "invalid_pass");
  assert.equal(ended.calls.length, 1);

  // A refresh that FAILED (offline) is no ending: the call fails with the refresh's own error, never `invalid_pass`, and the
  // next call refreshes again.
  const offline = fakeFetch([refusedPass, refusedPass, json(200, { balance: 1 })]);
  let tries = 0;
  const flaky = new VecSnap({ pass: "vsp_old", refreshPass: async () => (++tries === 1 ? Promise.reject(new TypeError("offline")) : "vsp_fresh"), fetch: offline.fetch });
  const failed = await flaky.api.getCredits();
  const error = "error" in failed ? failed.error : undefined;
  assert.ok(error instanceof TypeError && error.message === "offline", "the refresh's own error, as a failed request's");
  await assert.rejects(unwrap(failed), (e: unknown) => e instanceof VecSnapError && e.code !== "invalid_pass");
  assert.equal((await flaky.api.getCredits()).data?.balance, 1);
  assert.equal(tries, 2);

  let asked = 0;
  const other = fakeFetch([json(401, { error: { code: "invalid_api_key", message: "no" } })]);
  await assert.rejects(new VecSnap({ pass: "vsp_old", refreshPass: async () => (asked++, "vsp_fresh"), fetch: other.fetch }).conversion("c1"));
  const keyed = fakeFetch([refusedPass]);
  await assert.rejects(new VecSnap({ apiKey: "vs_live_k", refreshPass: async () => (asked++, "vsp_fresh"), fetch: keyed.fetch }).conversion("c1"));
  assert.equal(asked, 0);
});

test("download: the format's link, or a refusal naming the formats there are", async () => {
  const { fetch } = fakeFetch([() => new Response("<svg/>", { status: 200 })]);
  const vecsnap = new VecSnap({ apiKey: "k", fetch });
  assert.equal(new TextDecoder().decode(await vecsnap.download(vectorized)), "<svg/>");
  await assert.rejects(vecsnap.download(vectorized, "design"), (e: unknown) => e instanceof VecSnapError && e.code === "format_unavailable");
});

// standard-webhooks `libraries/python/tests/test_webhooks.py` `test_sign_function` — the specification's own vector.
const SECRET = "whsec_MfKQ9r8GKYqrTwjUPD8ILPZIo2LaLaSw";
const ID = "msg_p5jXN8AQM9LWM0D4loKWxJek";
const AT = 1614265330;
const BODY = '{"test": 2432232314}';

test("webhooks: the Standard's known answer; verified with any of several signatures; refused when forged, stale or bare", async () => {
  assert.equal(await signWebhook(BODY, SECRET, ID, AT), "v1,g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE=");
  const at = new Date(AT * 1000);
  const headers = { "webhook-id": ID, "webhook-timestamp": String(AT), "webhook-signature": `v1,AAAA v1,g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE=` };
  assert.deepEqual(await verifyWebhook(BODY, headers, SECRET, at), { test: 2432232314 });
  assert.deepEqual(await verifyWebhook(BODY, new Headers(headers), SECRET, at), { test: 2432232314 }, "a Headers object as well");
  const capitalized = { "Webhook-Id": ID, "Webhook-Timestamp": String(AT), "Webhook-Signature": headers["webhook-signature"] };
  assert.deepEqual(await verifyWebhook(BODY, capitalized, SECRET, at), { test: 2432232314 }, "a plain object, its names in any case");
  const reason = async (body: string, h: Record<string, string>, now = at) =>
    verifyWebhook(body, h, SECRET, now).then(() => "ok", (e: unknown) => (e as WebhookVerificationError).reason);
  assert.equal(await reason(`${BODY} `, headers), "bad_signature");
  assert.equal(await reason(BODY, headers, new Date((AT + 301) * 1000)), "stale");
  assert.equal(await reason(BODY, { "webhook-id": ID }), "missing_headers");
});
