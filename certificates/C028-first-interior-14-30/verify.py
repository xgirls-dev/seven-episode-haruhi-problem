"""Recompute the (14,30) exterior contradiction without an optimizer."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DOT = HERE.parents[1] / "research" / "dot"

def require(condition, message):
    if not condition:
        raise SystemExit(f"C028 failed: {message}")

def main():
    env = os.environ.copy()
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c028-") as tmp:
        subprocess.run(["node", str(DOT / "residual17-w102-315-interior-6-40-collect.cjs"),
                        str(DOT / "residual17-w102-nine-link-315-even-2-42-capD.txt"),
                        "14", "30", "20000000"], cwd=tmp, env=env, check=True,
                       capture_output=True, timeout=180)
        data = (Path(tmp) / "pilot.json").read_bytes()
        x = json.loads(data)
        require(hashlib.sha256(data).hexdigest() ==
                "0d16ed6fcf405aaf4dbf8e6518a70e3943d27b940f62f35d92e12e3621786144",
                "collector output digest")
        require(x["pair"] == [14, 30] and x["hit"] is False, "scope or cutoff")
        require(len(x["profiles"]) == len(x["details"]) == 255, "incomplete profiles")
        require([d["profile"] for d in x["details"]] == list(range(255)), "profile coverage")
        require(x["rightCount"] == sum(d["right"] for d in x["details"]) == 448,
                "right exterior census")
        require(x["joinAttempts"] == 18_063_360 and x["work"] == 18_072_006, "join census")
        require(x["signatures"] == x["legal"] == 0 and x["records"] == [] and
                all(d["placements"] == 0 for d in x["details"]), "a disjoint join exists")
    print("C028: no disjoint exterior pair in all 255 profiles and 18,063,360 joins")

if __name__ == "__main__":
    main()
