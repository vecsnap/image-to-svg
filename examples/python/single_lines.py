"""Single lines: one path down each stroke of a line drawing, for a pen plotter, a Cricut pen, foil or a laser.

    pip install vecsnap
    export VECSNAP_API_KEY=vs_test_...
    python single_lines.py drawing.png          # round line ends, as a pen draws them
    python single_lines.py drawing.png --flat   # flat ends where the ink ends flat: a laser, a blade

The ``centerline`` preset draws the lines; ``lineEnds`` is its one option.
"""
import sys
from pathlib import Path

from vecsnap import VecSnap

drawing = Path(sys.argv[1])
options = {"lineEnds": "flat"} if "--flat" in sys.argv[2:] else {}
vecsnap = VecSnap()  # reads VECSNAP_API_KEY

result = vecsnap.vectorize(file=drawing.read_bytes(), filename=drawing.name, preset="centerline", options=options)
svg = drawing.with_suffix(".svg")
svg.write_bytes(vecsnap.download(result))
print(f"{drawing.name} → {svg} ({result['result']['anchorPoints']} anchor points)")
print(f"preset {result['preset']}, options {result['options']}")  # what the API received
