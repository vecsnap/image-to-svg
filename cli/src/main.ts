#!/usr/bin/env node
/** The `vecsnap` command: `run.ts` with the real SDK, the real files and the terminal. */
import { readFile, writeFile } from "node:fs/promises";

import { VecSnap } from "@vecsnap/sdk";
import { run } from "./run.ts";

process.exitCode = await run(process.argv.slice(2), () => new VecSnap(), {
  readFile: async (path) => new Uint8Array(await readFile(path)),
  writeFile: (path, bytes) => writeFile(path, bytes),
  out: (line) => console.log(line),
  err: (line) => console.error(line),
});
