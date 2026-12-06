"""Replay the exterior exclusion for first-interior (10,38)."""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLECTOR = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"
LEGACY = HERE.parents[1] / "research" / "dot"


def require(condition, reason):
    if not condition:
        raise SystemExit(f"C061 failed: {reason}")


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c061-") as tmp:
        d = Path(tmp)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(LEGACY / name, d / name)
        shutil.copyfile(COLLECTOR, d / "check.cjs")
        bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        subprocess.run(["node", "check.cjs", str(bounds), "10", "38", "475000000"],
                       cwd=d, env=env, check=True, timeout=120, stdout=subprocess.DEVNULL)
        raw = (d / "pilot.json").read_bytes()
        require(hashlib.sha256(raw).hexdigest() ==
                "9601403d9e95249920a14ab934ee08546a4efd3cfd7731b0b13d2923486e1ef3",
                "census digest")
        result = json.loads(raw)
        require(result["pair"] == [10, 38] and result["hit"] is False, "uncapped full census")
        require(result["profiles"] == [[5, [0, 38, 0, 0, 0, 10, 0, 0, 0, 0]],
                                       [6, [0, 38, 0, 0, 0, 0, 10, 0, 0, 0]]],
                "two arithmetic profiles")
        require(result["details"] == [{"profile": 0, "work": 400, "right": 0, "placements": 0},
                                       {"profile": 1, "work": 16, "right": 0, "placements": 0}],
                "no right exterior for either profile")
        require(result["work"] == 416 and result["endpointY"] == "0123456" and
                all(result[k] == 0 for k in ("joinAttempts", "legal", "rightCount", "signatures"))
                and result["records"] == [], "empty exterior census")
    print("C061 verified: neither arithmetic profile admits a right exterior.")


if __name__ == "__main__":
    main()
