# vecsnap — turn an image into a clean SVG from the command line

```sh
export VECSNAP_API_KEY=vs_test_…   # vecsnap.com/app/developers — a test key is free
npx vecsnap logo.png               # → logo.svg
npx vecsnap logo.png -o mark.svg --max-colors 4 --format design
npx vecsnap https://example.com/logo.png --json
```

Exit codes: 0 done · 1 the API refused (its code printed) · 2 a wrong command · 3 the image ended without a result.
Docs: https://vecsnap.com/docs/sdks/cli

## Changes in 0.6.0

Built on `@vecsnap/sdk` 0.6.0 (the fonts an editable-text file needs). The commands are unchanged.

## Changes in 0.5.0

Built on `@vecsnap/sdk` 0.5.0 (a PDF's page, the pages of an upload). The commands are unchanged; the package names its
source, `github.com/vecsnap/image-to-svg`.

## Changes in 0.4.0

Built on `@vecsnap/sdk` 0.4.0 (a revision's crop, the anchors' neighbours, a share link taken down). The commands are
unchanged.

## Changes in 0.3.0

Built on `@vecsnap/sdk` 0.3.0, which speaks the API as it is today. The commands are unchanged.

## Changes in 0.2.0

Built on `@vecsnap/sdk` 0.2.0, which speaks the API as it is today. The commands are unchanged.
