# @vecsnap/sdk — the VecSnap API from TypeScript and JavaScript

Turn an image into a clean SVG in one call. Node 20+, Deno, Bun and edge runtimes; no dependencies.

```ts
import { readFile, writeFile } from "node:fs/promises";
import { VecSnap } from "@vecsnap/sdk";

const vecsnap = new VecSnap(); // reads VECSNAP_API_KEY: vs_test_… is free (a sample result), vs_live_… converts for real
const result = await vecsnap.vectorize({ file: await readFile("logo.png"), filename: "logo.png" });
await writeFile("logo.svg", await vecsnap.download(result));
console.log(result.result?.anchorPoints);
```

A conversion that outlasts one call is waited for. Every refusal is a `VecSnapError` with its `code`
(vecsnap.com/docs/errors). Check a webhook your server received:

```ts
import { verifyWebhook } from "@vecsnap/sdk";
const event = await verifyWebhook(rawBody, request.headers, process.env.VECSNAP_WEBHOOK_SECRET!);
```

Every other operation a key may call: `vecsnap.api.<operationId>(…)` — generated from the API's document.
Docs: https://vecsnap.com/docs/sdks/node

## Changes in 0.6.0

- A format says the `fonts` its `editableText` file needs installed, each by its full name (`Montserrat SemiBold`),
  all free; empty for every other file, and for a conversion made before 2026-12-11.

## Changes in 0.5.0

- A PDF's page: `createConversion` takes `page` (counted from 1, default 1; a later page is a new image with its own
  unlock), and a conversion says the `page` it drew (null for an upload that is no PDF). `api.listUploadPages` says how
  many pages an uploaded PDF has, with a small picture of each in a window of up to 12. New refusals: `invalid_page`,
  `pages_unavailable`.
- The package names its source: `github.com/vecsnap/image-to-svg`, where its issues are filed too.

## Changes in 0.4.0

- A revision's edits may crop the drawing: `{ op: "crop", box: [x0, y0, x1, y1] }`, the canvas made that box. Such an
  edit names no shape, so an edit's `shape` is now optional (check it before you read it) and `box` is new.
- A shape's anchors say their neighbours: `next`, `prev`, and `mid` (where `add_point` puts a new anchor).
- A share link answers `takenDown` after our team turned it off following a report; sharing it again is refused
  `share_taken_down`.

## Changes in 0.3.0

- The operations the API gained since 0.2.0, generated: a result's share link (`getConversionShare`,
  `createConversionShare`, `updateConversionShare`, `deleteConversionShare`) and the drawing's size as drawn
  (`getConversionSize`).
- New option: `width` on a DXF, STL or 3MF download (the drawing made at that width, its height following).

## Changes in 0.2.0

- The operations the API gained since 0.1.0, generated: `getConversionAnchors`, `getConversionCleaned`,
  `getConversionMachines`, `getConversionOriginalFacts`, `getConversionTileBatch`, `getIdentity`, `liftConversionShape`,
  `listCreditHistory`, `tryConversionEdits`.
- New options: single lines (`preset: "centerline"`) with `options.lineEnds`, a crop, PDF uploads, `retrace` on a
  machine's download, `variant` on more of a result's reads.
- `ENDED` (a conversion's final states) and `unwrap` are exported.
