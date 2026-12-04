# Image to SVG for Python, Node.js and the command line

VecSnap turns images into SVG files you can work with: real shapes, few anchor points, layers you can find. This repository holds its open-source SDKs and examples: one call turns a PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG or PDF into an SVG. Test keys are free.

## How do I convert a PNG to SVG in Python?

Install `vecsnap`, set `VECSNAP_API_KEY`, and call `vectorize`: it sends the image, waits for the result, and gives you its files. Python 3.9 and later.

```bash
pip install vecsnap
```

```python
from vecsnap import VecSnap

vecsnap = VecSnap()  # reads VECSNAP_API_KEY
result = vecsnap.vectorize(file=open("logo.png", "rb").read(), filename="logo.png")
open("logo.svg", "wb").write(vecsnap.download(result))
print(result["result"]["anchorPoints"], "anchor points")
```

## How do I convert an image to SVG in Node.js?

Install `@vecsnap/sdk` and make the same call. It runs on Node.js 20 and later, Deno, Bun and edge runtimes, with no dependencies.

```bash
npm install @vecsnap/sdk
```

```js
import { readFile, writeFile } from "node:fs/promises";
import { VecSnap } from "@vecsnap/sdk";

const vecsnap = new VecSnap(); // reads VECSNAP_API_KEY
const result = await vecsnap.vectorize({ file: await readFile("logo.png"), filename: "logo.png" });
await writeFile("logo.svg", await vecsnap.download(result));
console.log(`${result.result?.anchorPoints} anchor points`);
```

## How do I convert an image to SVG from the command line?

Run `npx vecsnap` with the image or its https link: it writes the SVG beside it. The exit code says what happened: 0 done, 1 refused, 2 a wrong command, 3 no result.

```bash
npx vecsnap logo.png                              # writes logo.svg
npx vecsnap logo.png -o mark.svg --max-colors 4
npx vecsnap https://example.com/logo.png --json
```

## How do I convert a whole folder of PNGs to SVG?

Convert each file in turn: one call per image, each its own SVG beside it. From the shell:

```bash
for f in *.png; do npx vecsnap "$f"; done
```

Or from code: [examples/python/convert_folder.py](examples/python/convert_folder.py) and [examples/node/convert-folder.mjs](examples/node/convert-folder.mjs).

## How is VecSnap different from potrace and VTracer?

potrace and VTracer are open-source tracers you install and tune yourself. VecSnap is an API: you send the image and get back an SVG of real shapes, few anchor points and layers you can find, with the figures to check it. [The open-source tracers, compared](https://vecsnap.com/compare/open-source-tracers) shows the same images through each.

## Can it draw single lines for a pen plotter, Cricut or laser?

Yes: the `centerline` preset draws one path down each stroke, for a pen, a plotter, foil or a blade. `lineEnds: "flat"` ends a line flat where the ink ends flat, for a laser or a cutter. See [examples/python/single_lines.py](examples/python/single_lines.py).

```python
result = vecsnap.vectorize(file=open("drawing.png", "rb").read(), filename="drawing.png", preset="centerline")
```

## How do I check a webhook?

Each SDK checks the signature of an event your server received in one call, and refuses one that is forged or stale. See [examples/node/webhook-server.mjs](examples/node/webhook-server.mjs).

Node.js:

```js
const event = await verifyWebhook(rawBody, request.headers, process.env.VECSNAP_WEBHOOK_SECRET);
```

Python:

```python
event = verify_webhook(raw_body, headers, os.environ["VECSNAP_WEBHOOK_SECRET"])
```

## What does it cost?

Test keys are free: every image becomes the same sample result, so you can build the whole integration first. A live key converts for real. One credit unlocks an image and every file of it. See [pricing](https://vecsnap.com/pricing) and [credits and unlocking](https://vecsnap.com/docs/credits-and-unlocking).

## Packages

| Package | Install | Docs |
| --- | --- | --- |
| `@vecsnap/sdk` (`typescript/`) | `npm install @vecsnap/sdk` | [Node.js](https://vecsnap.com/docs/sdks/node) |
| `vecsnap` for Python (`python/`) | `pip install vecsnap` | [Python](https://vecsnap.com/docs/sdks/python) |
| `vecsnap` command (`cli/`) | `npx vecsnap logo.png` | [Command line](https://vecsnap.com/docs/sdks/cli) |

`openapi.json` is the API's own document, the one these packages are generated from.

## Docs and support

- [The API docs](https://vecsnap.com/docs/api-overview), and [every page as Markdown for agents](https://vecsnap.com/llms.txt).
- [Make a key](https://vecsnap.com/docs/keys-and-test-mode): a test key is free.
- A question or a bug: open an issue here. The code is generated from our source, so a fix arrives with the next release.
- Your account or a payment: support@vecsnap.com.

MIT licensed.
