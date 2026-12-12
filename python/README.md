# vecsnap — the VecSnap API from Python

Turn an image into a clean SVG in one call.

```python
from vecsnap import VecSnap

vecsnap = VecSnap()  # reads VECSNAP_API_KEY: vs_test_… is free (a sample result), vs_live_… converts for real
result = vecsnap.vectorize(file=open("logo.png", "rb").read(), filename="logo.png")
open("logo.svg", "wb").write(vecsnap.download(result))
print(result["result"]["anchorPoints"])
```

A conversion that outlasts one call is waited for. Every refusal is a `VecSnapError` with its `code`
(vecsnap.com/docs/errors). Check a webhook your server received with `verify_webhook(raw_body, headers, secret)`.

`vecsnap._generated` is generated from the API's document — every operation a key may call — and never edited by hand.
Docs: https://vecsnap.com/docs/sdks/python

## Changes in 0.6.0

- A format says the `fonts` its `editable_text` file needs installed, each by its full name (`Montserrat SemiBold`),
  all free; empty for every other file, and for a conversion made before 2026-12-11.

## Changes in 0.5.0

- A PDF's page: creating a conversion takes `page` (counted from 1, default 1; a later page is a new image with its own
  unlock), and a conversion says the `page` it drew (`None` for an upload that is no PDF). `vecsnap._generated.api.uploads.list_upload_pages` says how
  many pages an uploaded PDF has, with a small picture of each in a window of up to 12. New refusals: `invalid_page`,
  `pages_unavailable`.
- The project names its source, `github.com/vecsnap/image-to-svg`, and where to file issues.

## Changes in 0.4.0

- A revision's edits may crop the drawing: `{"op": "crop", "box": [x0, y0, x1, y1]}`, the canvas made that box. Such
  an edit names no shape, so an edit's `shape` is now optional (`UNSET` when absent) and `box` is new; 0.3.0 raised on
  listing a cropped result's revisions.
- A shape's anchors say their neighbours: `next`, `prev`, and `mid` (where `add_point` puts a new anchor).
- A share link answers `taken_down` after our team turned it off following a report; sharing it again is refused
  `share_taken_down`.

## Changes in 0.3.0

- The operations the API gained since 0.2.0, generated: a result's share link (`get_conversion_share`,
  `create_conversion_share`, `update_conversion_share`, `delete_conversion_share`) and the drawing's size as drawn
  (`get_conversion_size`); `width` on a DXF, STL or 3MF download.

## Changes in 0.2.0

- The operations the API gained since 0.1.0, generated: `get_conversion_anchors`, `get_conversion_cleaned`,
  `get_conversion_machines`, `get_conversion_original_facts`, `get_conversion_tile_batch`, `get_identity`,
  `lift_conversion_shape`, `list_credit_history`, `try_conversion_edits`; single lines, line ends, a crop and PDF uploads.
- Fixed: the generated `download_conversion` no longer sends `size="2048"` unless asked (the API refuses a size for
  any file but a PNG). `VecSnap.download` was never affected.
