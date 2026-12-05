"""Regenerate and verify the complete right-only traversal for (4,24)."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

here = Path(__file__).resolve().parent
inputs = here.parent.parent / "research" / "dot"
expected = "56f7bdc00a97fa836623b167cdb6abbce571045bb591bdfa660e79d616208600"
with tempfile.TemporaryDirectory() as tmp:
    wd = Path(tmp)
    for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
        shutil.copyfile(inputs / name, wd / name)
    shutil.copyfile(inputs / "residual17-w102-nine-link-315-even-2-42-capD.txt", wd / "cap.txt")
    shutil.copyfile(here / "check.cjs", wd / "check.cjs")
    subprocess.run(["node", "check.cjs", "cap.txt", "4", "24", "200000"], cwd=wd,
                   env={**os.environ, "RIGHT_ONLY": "1"}, check=True, stdout=subprocess.DEVNULL)
    data = (wd / "pilot.json").read_bytes()
    obj = json.loads(data)
    if (hashlib.sha256(data).hexdigest() != expected or obj["pair"] != [4, 24]
            or obj["hit"] is not False or obj["work"] != 110675
            or obj["rightCount"] != 0 or len(obj["profiles"]) != 4480
            or len(obj["details"]) != 4480 or any(row["right"] for row in obj["details"])):
        raise SystemExit("Unexpected right-only proof result")
print("C035 verified: zero legal right exteriors across all 4480 profiles")
