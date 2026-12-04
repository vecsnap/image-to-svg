"""Convert every PNG, JPG and WebP in a folder to SVG, each file beside its image.

    pip install vecsnap
    export VECSNAP_API_KEY=vs_test_...    # a test key is free: every image becomes the same sample result
    python convert_folder.py ./logos

One call per image: ``vectorize`` sends it, waits for the result, and ``download`` takes its SVG. An image that is
refused or ends without a result is said, and the next one is converted all the same.
"""
import sys
from pathlib import Path

from vecsnap import VecSnap, VecSnapError

folder = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
vecsnap = VecSnap()  # reads VECSNAP_API_KEY

images = sorted(p for p in folder.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
converted = 0
for image in images:
    try:
        result = vecsnap.vectorize(file=image.read_bytes(), filename=image.name)
        if result["status"] != "completed":
            message = (result.get("failure") or {}).get("message")
            print(f"{image.name}: {result['status']}" + (f" ({message})" if message else ""))
            continue
        svg = image.with_suffix(".svg")
        svg.write_bytes(vecsnap.download(result))
    except VecSnapError as error:
        print(f"{image.name}: refused, {error.code} ({error})")
        continue
    print(f"{image.name} → {svg} ({result['result']['anchorPoints']} anchor points)")
    converted += 1
print(f"{converted} images converted" + (f", {len(images) - converted} not" if converted < len(images) else ""))
