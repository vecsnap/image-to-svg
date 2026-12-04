/**
 * `@vecsnap/sdk` — the VecSnap API from TypeScript and JavaScript (https://vecsnap.com/docs/sdks/node).
 *
 *     import { VecSnap } from "@vecsnap/sdk";
 *     const vecsnap = new VecSnap();                       // reads VECSNAP_API_KEY
 *     const result = await vecsnap.vectorize({ file: await readFile("logo.png"), filename: "logo.png" });
 *     await writeFile("logo.svg", await vecsnap.download(result));
 *
 * A connected app of VecSnap's own (the Figma plugin) signs in as a person and holds a PASS, not a key:
 * `new VecSnap({ pass, refreshPass })`. A pass lasts an hour; when the API refuses it (401 `invalid_pass`), `refreshPass`
 * is asked once for a fresh one (the app's own refresh at `/oauth/token`) and the call is made again with it.
 *
 * Every operation a key may call is GENERATED from the API's own document (`./generated/`, never edited by hand —
 * `npm --prefix web run gen:clients`) and reachable as `vecsnap.api.<operationId>`. This file adds what generation cannot:
 * `vectorize` sends a file as a form and WAITS through a 202 (a conversion that outlasts the call), every refusal is a
 * `VecSnapError` with its code, and `verifyWebhook` checks an event your server received. No runtime dependency: `fetch`
 * and Web Crypto, so it runs in Node 18+, Deno, Bun and edge runtimes.
 */
import { createClient, type Client } from "./generated/client/index.ts";
import * as operations from "./generated/sdk.gen.ts";
import type { Conversion, VectorizeData, Vectorized } from "./generated/types.gen.ts";
import { VecSnapError } from "./errors.ts";

export { VecSnapError } from "./errors.ts";
export { signWebhook, verifyWebhook, WebhookVerificationError, WEBHOOK_TOLERANCE_SECONDS } from "./webhooks.ts";
export type * from "./generated/types.gen.ts";

/** Where the API answers. */
export const DEFAULT_BASE_URL = "https://api.vecsnap.com/v1";

/** The statuses a conversion ends in: it changes no more. */
export const ENDED: ReadonlySet<Conversion["status"]> = new Set<Conversion["status"]>(["completed", "failed", "expired", "canceled"]);

export interface VecSnapOptions {
  /** `vs_test_…` (free: a sample result) or `vs_live_…`. Default: the `VECSNAP_API_KEY` environment variable. */
  apiKey?: string;
  /** A connected app's pass (`vsp_…`), in place of a key: only VecSnap's own apps hold one, and it reaches what the app made. */
  pass?: string;
  /**
   * Asked when the API refuses the pass (401 `invalid_pass`: past its hour, or ended): a fresh pass, or null when the
   * connection is over (its refresh pass refused), and the call answers that refusal. A REJECTION is the refresh's own
   * failure (offline, a server's bad moment): the call fails with it and the pass is kept, so a dropped request never reads
   * as a connection ended. Asked once for any number of calls refused together; the refused call is then made again with the
   * fresh pass, once.
   */
  refreshPass?: () => Promise<string | null>;
  /** Default: the `VECSNAP_BASE_URL` environment variable, else `https://api.vecsnap.com/v1` (a proxy, a test server). */
  baseUrl?: string;
  /** Your own `fetch` (a test's, a proxy's). Default: the platform's. */
  fetch?: typeof fetch;
}

export interface VectorizeInput {
  /** The image itself (PNG, JPG, WebP, AVIF, GIF, BMP or TIFF), up to 4 MB — or `url`, or `inputKey`. */
  file?: Blob | Uint8Array | ArrayBuffer;
  /** A public https link to the image: we fetch it (up to 10 MB). */
  url?: string;
  /** An upload you already made (`createUpload`), for files up to 10 MB. */
  inputKey?: string;
  /** Its name: kept as the label and the download's name. Default: the file's or the URL's own. */
  filename?: string;
  /** `"default"`, or `"centerline"`: single lines, one path down each stroke (a pen, a plotter, a cutter). The API's own
   * list, from its document: a preset it adds is here at the next release. */
  preset?: VectorizeData["body"]["preset"];
  /** Choices beside the preset: `maxColors` (2 to 24), and `lineEnds` with `centerline`. The API's own, as `preset`. */
  options?: VectorizeData["body"]["options"];
  /** Retry safely: the same key is the same conversion, never charged twice. Default: one made for this call. */
  idempotencyKey?: string;
}

export interface WaitOptions {
  /** Seconds the API holds each call open (0–60). Default 30. */
  wait?: number;
  /** How long `vectorize` waits in all, through a 202, before it gives up (`VecSnapError` `timeout`). Default 10 minutes. */
  timeoutMs?: number;
  signal?: AbortSignal;
}

export class VecSnap {
  /** Every operation a key may call, generated from the API's document, bound to this client: `vecsnap.api.getCredits()`. */
  readonly api: BoundOperations;
  readonly #client: Client;
  readonly #fetch: typeof fetch;
  readonly #baseUrl: string;
  /** The key, or the pass as last refreshed: every call reads it when it is made. */
  #token: string;
  readonly #refreshPass: (() => Promise<string | null>) | null;
  /** The one refresh in flight: calls refused together share it. */
  #refreshing: Promise<string | null> | null = null;

  constructor(options: VecSnapOptions = {}) {
    const env = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env;
    const token = options.pass ?? options.apiKey ?? env?.VECSNAP_API_KEY;
    if (!token) throw new VecSnapError("missing_api_key", "no API key: pass { apiKey } or set VECSNAP_API_KEY (vecsnap.com/app/developers)", 0);
    this.#token = token;
    this.#refreshPass = options.pass !== undefined ? (options.refreshPass ?? null) : null;
    this.#baseUrl = (options.baseUrl ?? env?.VECSNAP_BASE_URL ?? DEFAULT_BASE_URL).replace(/\/+$/, "");
    this.#fetch = options.fetch ?? globalThis.fetch.bind(globalThis);
    this.#client = createClient({ baseUrl: this.#baseUrl, fetch: (input, init) => this.#send(input, init), auth: () => this.#token });
    this.api = bind(this.#client);
  }

  /** A call to the API: a pass the API refuses is refreshed once, and the call made again with the fresh one. */
  async #send(input: RequestInfo | URL, init?: RequestInit): Promise<Response> {
    // A request's body is read once: a copy is kept for the second try, made before the first (the bodies sent here are small JSON;
    // a file goes as a form, `init.body`, which is sent again as it is).
    const again = this.#refreshPass && input instanceof Request ? input.clone() : null;
    const sentWith = input instanceof Request ? input.headers.get("authorization") : new Headers(init?.headers).get("authorization");
    const response = await this.#fetch(input, init);
    if (!this.#refreshPass || response.status !== 401) return response;
    const code = await response
      .clone()
      .json()
      .then((body: { error?: { code?: unknown } } | null) => body?.error?.code, () => null);
    if (code !== "invalid_pass") return response;
    // Refused with a pass another call has already replaced: sent again with the new one, never a second refresh (a refresh token
    // may be good for one use).
    const fresh = sentWith !== `Bearer ${this.#token}` ? this.#token : await this.#refreshed();
    if (fresh === null) return response;
    const authorization = `Bearer ${fresh}`;
    if (again) {
      again.headers.set("authorization", authorization);
      return this.#fetch(again);
    }
    return this.#fetch(input, { ...init, headers: { ...Object.fromEntries(new Headers(init?.headers).entries()), authorization } });
  }

  #refreshed(): Promise<string | null> {
    this.#refreshing ??= this.#refreshPass!()
      .then((fresh) => {
        if (fresh) this.#token = fresh;
        return fresh || null;
      })
      .finally(() => {
        this.#refreshing = null;
      });
    return this.#refreshing;
  }

  /**
   * Convert one image and wait for its SVG. The answer is the conversion and a link to each SVG file (`files`), valid
   * until `filesExpireAt`. A conversion that outlasts one call (the API answers 202) is waited for here — read again with
   * backoff, its files then asked for. A test key converts every image into the same sample, for free.
   * @throws {VecSnapError} the API's refusal (`insufficient_credits`, `unsupported_type`, …) or `timeout` — past the 202,
   *         with `conversionId` and `idempotencyKey`: call again with that key to pick the same conversion up.
   */
  async vectorize(input: VectorizeInput, options: WaitOptions = {}): Promise<Vectorized> {
    const given = [input.file, input.url, input.inputKey].filter((x) => x !== undefined).length;
    if (given !== 1) throw new VecSnapError("invalid_request", 'give exactly one of "file", "url" or "inputKey"', 0);
    const idempotencyKey = input.idempotencyKey ?? crypto.randomUUID();
    const deadline = Date.now() + (options.timeoutMs ?? 10 * 60_000);
    const first = await this.#vectorizeOnce(input, idempotencyKey, options.wait ?? 30, options.signal);
    if (first.done) return first.body;

    // A 202: the conversion exists and finishes on its own. Wait for it here — and if this call cannot, say which
    // conversion and which key, so the caller picks the SAME one up (never a second charge, review 13f #2).
    const id = first.body.id;
    try {
      let delay = 1_000;
      for (;;) {
        if (Date.now() + delay > deadline) throw new VecSnapError("timeout", `conversion ${id} had not ended within the time given`, 0);
        await sleep(delay, options.signal);
        delay = Math.min(delay * 1.6, 10_000);
        let conversion: Conversion;
        try {
          conversion = await this.conversion(id, options.signal);
        } catch (error) {
          // A 429 or the API's own trouble while waiting: wait longer, never give the conversion up for it.
          if (error instanceof VecSnapError && error.transient) {
            delay = Math.max(delay, (error.retryAfter ?? 0) * 1000);
            continue;
          }
          throw error;
        }
        // Its files from the conversion itself — never the request sent again, whose URL may be gone (review 13f #1).
        if (ENDED.has(conversion.status)) return await this.#withFiles(conversion, options.signal);
      }
    } catch (error) {
      if (error instanceof VecSnapError) {
        error.conversionId = id;
        error.idempotencyKey = idempotencyKey;
      }
      throw error;
    }
  }

  /** One conversion as it stands. @throws {VecSnapError} `not_found` */
  async conversion(id: string, signal?: AbortSignal): Promise<Conversion> {
    return unwrap(await operations.getConversion({ client: this.#client, path: { id }, signal }));
  }

  /** An ended conversion with a link to each of its files (an image not unlocked has none), as `vectorize` answers. */
  async #withFiles(conversion: Conversion, signal?: AbortSignal): Promise<Vectorized> {
    const files: Record<string, string> = {};
    let expiresIn = Infinity;
    if (conversion.status === "completed" && conversion.unlocked) {
      for (const format of conversion.result?.formats ?? []) {
        const link = await unwrap(await operations.downloadConversion({ client: this.#client, path: { id: conversion.id }, query: { format: format.id }, signal }));
        files[format.id] = link.url;
        expiresIn = Math.min(expiresIn, link.expiresIn);
      }
    }
    return { ...conversion, files, filesExpireAt: new Date(Date.now() + (Number.isFinite(expiresIn) ? expiresIn : 0) * 1000).toISOString() };
  }

  /** The bytes of a vectorized image's SVG (`web` by default; `design`, …: each of `files`). */
  async download(result: Pick<Vectorized, "files">, format: string = "web"): Promise<Uint8Array> {
    const link = result.files[format];
    if (!link) throw new VecSnapError("format_unavailable", `no "${format}" file: ${Object.keys(result.files).join(", ") || "none"} (an image not unlocked has none)`, 0);
    const response = await this.#fetch(link);
    if (!response.ok) throw new VecSnapError("download_failed", `the file answered ${response.status} (links last until filesExpireAt)`, response.status);
    return new Uint8Array(await response.arrayBuffer());
  }

  async #vectorizeOnce(input: VectorizeInput, idempotencyKey: string, wait: number, signal?: AbortSignal): Promise<{ done: true; body: Vectorized } | { done: false; body: Conversion }> {
    const headers: Record<string, string> = { authorization: `Bearer ${this.#token}`, "idempotency-key": idempotencyKey, accept: "application/json" };
    let body: BodyInit;
    if (input.file !== undefined) {
      const form = new FormData();
      const blob = input.file instanceof Blob ? input.file : new Blob([input.file as BlobPart]);
      form.set("file", blob, input.filename ?? "image");
      form.set("wait", String(wait));
      if (input.preset) form.set("preset", input.preset);
      if (input.options) form.set("options", JSON.stringify(input.options));
      if (input.filename) form.set("filename", input.filename);
      body = form;
    } else {
      headers["content-type"] = "application/json";
      body = JSON.stringify({ url: input.url, inputKey: input.inputKey, wait, preset: input.preset, options: input.options, filename: input.filename });
    }
    const response = await this.#send(`${this.#baseUrl}/vectorize`, { method: "POST", headers, body, signal });
    if (response.status === 200) return { done: true, body: (await response.json()) as Vectorized };
    if (response.status === 202) return { done: false, body: (await response.json()) as Conversion };
    throw await VecSnapError.from(response);
  }
}

type Operations = typeof operations;
/** The generated operations, each with this client already given. */
export type BoundOperations = {
  [K in keyof Operations as Operations[K] extends (...args: never[]) => unknown ? K : never]: Operations[K] extends (options: infer O) => infer R
    ? (options?: Omit<NonNullable<O>, "client">) => R
    : never;
};

function bind(client: Client): BoundOperations {
  const bound: Record<string, unknown> = {};
  for (const [name, operation] of Object.entries(operations)) {
    if (typeof operation === "function") bound[name] = (options: object = {}) => (operation as (o: object) => unknown)({ ...options, client });
  }
  return bound as BoundOperations;
}

/**
 * A generated call's answer, or its refusal thrown as a `VecSnapError` (the one reading of an error, `VecSnapError.fromBody`):
 * `const credits = await unwrap(vecsnap.api.getCredits())`.
 */
export async function unwrap<T>(result: { data?: T; error?: unknown; response?: Response }): Promise<T> {
  if (result.data !== undefined && result.response?.ok) return result.data;
  return Promise.reject(VecSnapError.fromBody(result.response?.status ?? 0, result.error ?? null, result.response?.headers ?? null));
}

/** A pause that an abort ends at once — its listener removed either way, so a long wait leaves none behind. */
function sleep(ms: number, signal?: AbortSignal): Promise<void> {
  if (signal?.aborted) return Promise.reject(signal.reason);
  return new Promise((done, fail) => {
    const aborted = () => {
      clearTimeout(timer);
      fail(signal!.reason);
    };
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", aborted);
      done();
    }, ms);
    signal?.addEventListener("abort", aborted, { once: true });
  });
}
