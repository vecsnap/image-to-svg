// Convert every PNG, JPG and WebP in a folder to SVG, each file beside its image.
//
//   npm install @vecsnap/sdk
//   export VECSNAP_API_KEY=vs_test_...    # a test key is free: every image becomes the same sample result
//   node convert-folder.mjs ./logos
//
// One call per image: `vectorize` sends it, waits for the result, and `download` takes its SVG. An image that is refused
// or ends without a result is said, and the next one is converted all the same.
import { readdir, readFile, writeFile } from "node:fs/promises";
import { extname, join } from "node:path";
import { VecSnap, VecSnapError } from "@vecsnap/sdk";

const folder = process.argv[2] ?? ".";
const vecsnap = new VecSnap(); // reads VECSNAP_API_KEY

const images = (await readdir(folder)).filter((name) => [".png", ".jpg", ".jpeg", ".webp"].includes(extname(name).toLowerCase()));
let converted = 0;
for (const name of images) {
  try {
    const result = await vecsnap.vectorize({ file: await readFile(join(folder, name)), filename: name });
    if (result.status !== "completed") {
      console.log(`${name}: ${result.status}${result.failure?.message ? ` (${result.failure.message})` : ""}`);
      continue;
    }
    const svg = join(folder, `${name.slice(0, -extname(name).length)}.svg`);
    await writeFile(svg, await vecsnap.download(result));
    console.log(`${name} → ${svg} (${result.result?.anchorPoints} anchor points)`);
    converted += 1;
  } catch (error) {
    if (!(error instanceof VecSnapError)) throw error;
    console.log(`${name}: refused, ${error.code} (${error.message})`);
  }
}
console.log(`${converted} images converted${converted < images.length ? `, ${images.length - converted} not` : ""}`);
