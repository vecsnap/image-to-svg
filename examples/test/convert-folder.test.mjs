/**
 * The folder examples (`examples/node/convert-folder.mjs`, `examples/python/convert_folder.py`), run as written against a
 * stand-in API: an image that converts is written; one that ends without a result, is refused, or has no file to take
 * (an image not unlocked) is said — and the images after it are converted all the same. (The real API's run, where the
 * API is built, gives every image a test key's sample: it cannot end one badly on purpose.)
 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createServer } from "node:http";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { once } from "node:events";

import { PYTHON_SOURCE, runnableCopy } from "./runnable.mjs";

/** The API's answers, by the image's name: a result, a conversion that failed, a refusal, a result with no file. */
function standIn() {
  const server = createServer(async (request, response) => {
    const chunks = [];
    for await (const chunk of request) chunks.push(chunk);
    const body = Buffer.concat(chunks).toString("latin1");
    const { port } = server.address();
    const json = (status, value) => response.writeHead(status, { "content-type": "application/json" }).end(JSON.stringify(value));
    const conversion = (status) => ({ object: "conversion", id: "c1", status, livemode: false, unlocked: status === "completed" });
    if (request.method === "GET" && request.url === "/files/a.svg") return response.writeHead(200, { "content-type": "image/svg+xml" }).end("<svg/>");
    if (request.method !== "POST" || request.url !== "/vectorize") return json(404, { error: { code: "not_found", message: request.url } });
    if (body.includes('filename="a.png"')) return json(200, { ...conversion("completed"), files: { web: `http://127.0.0.1:${port}/files/a.svg` }, result: { anchorPoints: 12 } });
    if (body.includes('filename="b.png"')) return json(200, { ...conversion("failed"), files: {}, failure: { message: "nothing to draw" } });
    if (body.includes('filename="d.png"')) return json(200, { ...conversion("completed"), unlocked: false, files: {}, result: { anchorPoints: 9 } });
    return json(413, { error: { code: "file_too_large", message: "the file is over the limit" } });
  });
  return server;
}

/** Run one example on a folder of four images against the stand-in; its exit code and what it printed. */
async function runOn(example, command, args, env = {}) {
  const dir = mkdtempSync(join(tmpdir(), "vecsnap-example-"));
  const server = standIn().listen(0, "127.0.0.1");
  await once(server, "listening");
  try {
    const images = join(dir, "images");
    mkdirSync(images);
    for (const name of ["a.png", "b.png", "c.png", "d.png"]) writeFileSync(join(images, name), "png");
    const child = spawn(command, [...args, runnableCopy(example, dir), images], {
      env: { ...process.env, ...env, VECSNAP_API_KEY: "vs_test_example", VECSNAP_BASE_URL: `http://127.0.0.1:${server.address().port}` },
    });
    let out = "";
    let err = "";
    child.stdout.on("data", (chunk) => (out += chunk));
    child.stderr.on("data", (chunk) => (err += chunk));
    const [code] = await once(child, "close"); // `close`, not `exit`: its output read to the end (webhook-server.test.mjs)
    // Read now: the folder is removed below, before the caller looks.
    const written = Object.fromEntries(["a.svg", "b.svg", "c.svg", "d.svg"].map((name) => [name, existsSync(join(images, name)) ? readFileSync(join(images, name), "utf8") : null]));
    return { code, out, err, svg: (name) => written[name] };
  } finally {
    server.close();
    rmSync(dir, { recursive: true, force: true });
  }
}

function heldToTheSameOutcome({ code, out, err, svg }) {
  assert.equal(code, 0, `${out}${err}`);
  assert.match(out, /a\.png → .*a\.svg \(12 anchor points\)/);
  assert.match(out, /b\.png: failed \(nothing to draw\)/);
  assert.match(out, /c\.png: refused, file_too_large/);
  assert.match(out, /d\.png: refused, format_unavailable/, "an image with no file to take is said, the run goes on");
  assert.match(out, /1 images converted, 3 not/);
  assert.equal(svg("a.svg"), "<svg/>");
  for (const name of ["b.svg", "c.svg", "d.svg"]) assert.equal(svg(name), null, name);
}

test("the Node.js folder example converts what it can and says what it could not, never stopping at the first", { timeout: 60_000 }, async () => {
  const run = await runOn("node/convert-folder.mjs", process.execPath, []);
  heldToTheSameOutcome(run);
});

test("the Python folder example does the same", { timeout: 120_000 }, async () => {
  const run = await runOn("python/convert_folder.py", "uv", ["run", "--no-project", "--with", "httpx", "--with", "attrs", "--with", "python-dateutil", "python"], { PYTHONPATH: PYTHON_SOURCE });
  heldToTheSameOutcome(run);
  assert.doesNotMatch(run.out, /\(\)/, "no empty parentheses for a failure without words");
});
