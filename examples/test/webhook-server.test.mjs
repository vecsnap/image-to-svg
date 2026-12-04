/**
 * `examples/node/webhook-server.mjs`, run as written: a signed event is taken once (204), its repeat is not acted on again,
 * and a forged, a stale or a bare request is refused (400). The examples that call the API run against a real one where
 * the API is built; this one needs none.
 */
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { signWebhook } from "../../typescript/src/index.ts";
import { runnableCopy } from "./runnable.mjs";

const SECRET = `whsec_${Buffer.from("an example secret, 32 bytes long!").toString("base64")}`;

async function post(port, body, headers) {
  const response = await fetch(`http://127.0.0.1:${port}/`, { method: "POST", body, headers });
  return response.status;
}

/** The port the server prints once it listens — or a failure naming what it printed, if it ends first. */
function listening(server) {
  let out = "";
  let err = "";
  server.stderr.on("data", (chunk) => (err += chunk));
  return new Promise((resolve, reject) => {
    server.stdout.on("data", (chunk) => {
      out += chunk;
      const port = /listening on (\d+)/.exec(out)?.[1];
      if (port) resolve({ port: Number(port), output: () => out });
    });
    server.on("exit", (code) => reject(new Error(`the example exited ${code} before it listened:\n${out}${err}`)));
  });
}

/** Stop the server and wait until everything it printed is read. A request's answer can reach this test before the
 * line the server logged just ahead of it (two channels: the socket and the pipe), and `exit` can fire with lines still
 * in the pipe: only `close` says the pipe is drained. The publish run of 2026-12-04 read "refused: missing_headers"
 * missing so, on a runner. */
async function stopped(server) {
  const closed = once(server, "close");
  server.kill();
  await closed;
}

test("the webhook server takes a signed event once, and refuses a forged, stale or bare one", { timeout: 60_000 }, async () => {
  const dir = mkdtempSync(join(tmpdir(), "vecsnap-example-"));
  const server = spawn(process.execPath, [runnableCopy("node/webhook-server.mjs", dir)], { env: { ...process.env, PORT: "0", VECSNAP_WEBHOOK_SECRET: SECRET } });
  try {
    const { port, output } = await listening(server);
    const now = Math.floor(Date.now() / 1000);
    const body = JSON.stringify({ object: "event", id: "evt_1", type: "conversion.completed", timestamp: new Date().toISOString(), livemode: false, data: { id: "c1" } });
    const signed = async (id, at) => ({ "webhook-id": id, "webhook-timestamp": String(at), "webhook-signature": await signWebhook(body, SECRET, id, at) });

    assert.equal(await post(port, body, await signed("evt_1", now)), 204);
    assert.equal(await post(port, body, await signed("evt_1", now)), 204, "a repeat is answered, never acted on twice");
    assert.equal(await post(port, body.replace("c1", "c2"), await signed("evt_1", now)), 400, "a body changed after signing");
    assert.equal(await post(port, body, await signed("evt_1", now - 3600)), 400, "an hour old");
    assert.equal(await post(port, body, {}), 400, "no signature at all");

    await stopped(server);
    const out = output();
    assert.equal(out.match(/conversion\.completed: c1/g)?.length, 1, out);
    assert.match(out, /refused: bad_signature/);
    assert.match(out, /refused: stale/);
    assert.match(out, /refused: missing_headers/);
  } finally {
    server.kill();
    rmSync(dir, { recursive: true, force: true });
  }
});
