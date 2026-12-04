/**
 * An example, made runnable from this repository: a copy whose `@vecsnap/sdk` is the SDK's SOURCE here (the published
 * package is built from it), so the examples are tested on the code they show, before it is published. Every other line
 * runs as written. Used by this folder's tests and by the tests that run the examples against a real API.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { basename, dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

export const EXAMPLES = join(dirname(fileURLToPath(import.meta.url)), "..");
const SDK_SOURCE = pathToFileURL(join(EXAMPLES, "..", "typescript", "src", "index.ts")).href;
/** Where the Python examples find `vecsnap` (its source here), for `PYTHONPATH`. */
export const PYTHON_SOURCE = join(EXAMPLES, "..", "python");

/** Copy `examples/<path>` into `dir`; a Node example's SDK import pointed at the source. Returns the copy's path. */
export function runnableCopy(path, dir) {
  const text = readFileSync(join(EXAMPLES, path), "utf8");
  const copy = join(dir, basename(path));
  if (path.endsWith(".mjs") && !text.includes('from "@vecsnap/sdk"')) throw new Error(`${path} does not import @vecsnap/sdk as the examples do`);
  writeFileSync(copy, path.endsWith(".mjs") ? text.replace('from "@vecsnap/sdk"', `from ${JSON.stringify(SDK_SOURCE)}`) : text);
  return copy;
}
