/** The `vecsnap` command on a fake SDK and fake files: what it reads, writes, prints and exits with. */
import { test } from "node:test";
import assert from "node:assert/strict";

import { parse, run, svgNameFor, type Io, type Sdk } from "../src/run.ts";

function harness(sdk: Partial<Sdk>) {
  const written = new Map<string, string>();
  const out: string[] = [];
  const err: string[] = [];
  const io: Io = {
    readFile: async () => new Uint8Array([1, 2, 3]),
    writeFile: async (path, bytes) => void written.set(path, new TextDecoder().decode(bytes)),
    out: (line) => out.push(line),
    err: (line) => err.push(line),
  };
  const full: Sdk = {
    vectorize: async () => ({ id: "c1", status: "completed", files: { web: "w", design: "d" }, result: { anchorPoints: 118 } }),
    download: async (_result, format = "web") => new TextEncoder().encode(`<svg ${format}/>`),
    ...sdk,
  };
  return { written, out, err, io, sdk: () => full };
}

test("an image becomes an SVG beside it, its anchor points said", async () => {
  const h = harness({});
  assert.equal(await run(["art/logo.png"], h.sdk, h.io), 0);
  assert.equal(h.written.get("art/logo.svg"), "<svg web/>");
  assert.match(h.out[0]!, /art\/logo\.svg {2}118 anchor points/);
});

test("its options reach the SDK; a URL is sent as a URL", async () => {
  const seen: unknown[] = [];
  const h = harness({ vectorize: async (input) => (seen.push(input), { id: "c1", status: "completed", files: { web: "w", design: "d" } }) });
  assert.equal(await run(["https://example.com/a/mark.webp", "--max-colors", "4", "--format", "design", "-o", "m.svg"], h.sdk, h.io), 0);
  assert.deepEqual(seen[0], { url: "https://example.com/a/mark.webp", options: { maxColors: 4 } });
  assert.equal(h.written.get("m.svg"), "<svg design/>");
});

test("exit codes: a refusal 1 with its code, a wrong command 2, no result 3", async () => {
  const refused = harness({ vectorize: async () => Promise.reject(Object.assign(new Error("buy credits"), { code: "insufficient_credits", requestId: "req_1" })) });
  assert.equal(await run(["a.png"], refused.sdk, refused.io), 1);
  assert.match(refused.err[0]!, /insufficient_credits: buy credits \(request req_1\)/);
  const wrong = harness({});
  assert.equal(await run(["--max-colors", "40", "a.png"], wrong.sdk, wrong.io), 2);
  const failed = harness({ vectorize: async () => ({ id: "c1", status: "failed", files: {}, failure: { message: "We could not read that image." } }) });
  assert.equal(await run(["a.png"], failed.sdk, failed.io), 3);
  assert.match(failed.err[0]!, /could not read/);
});

test("the command line: names, errors, help", () => {
  assert.equal(svgNameFor("logo.final.png"), "logo.final.svg");
  assert.equal(svgNameFor("https://cdn.example.com/x/mark.png?v=2"), "mark.svg");
  assert.deepEqual(parse([]), { error: "which image?" });
  assert.deepEqual(parse(["a.png", "b.png"]), { error: "one image at a time" });
  assert.deepEqual(parse(["--nope"]), { error: "unknown option --nope" });
  assert.deepEqual(parse(["--help"]), { error: "" });
  assert.deepEqual(parse(["a.png", "--format", "desgin"]), { error: "--format is web or design" }, "a typo refused before a credit is spent");
  assert.deepEqual(parse(["a.png", "-o"]), { error: "-o needs a value" });
  assert.deepEqual(parse(["a.png", "-o", "--json"]), { error: "-o needs a value" });
});
