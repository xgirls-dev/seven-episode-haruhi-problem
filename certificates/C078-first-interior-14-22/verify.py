"""Replay the exterior exclusion for first-interior (14,22)."""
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
        raise SystemExit(f"C078 failed: {reason}")


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c078-") as tmp:
        d = Path(tmp)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(LEGACY / name, d / name)
        shutil.copyfile(COLLECTOR, d / "check.cjs")
        bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        subprocess.run(["node", "check.cjs", str(bounds), "14", "22", "30000000"],
                       cwd=d, env=env, check=True, timeout=120, stdout=subprocess.DEVNULL)
        raw = (d / "pilot.json").read_bytes()
        require(hashlib.sha256(raw).hexdigest() ==
                "e88bd9f48d4dd20af2c8d5f76de4b0062924877cf09e6c5367b85dbfbf56dabd",
                "census digest")
        result = json.loads(raw)
        require(result["pair"] == [14, 22] and result["hit"] is False, "uncapped full census")
        require(len(result["profiles"]) == len(result["details"]) == 6198 and
                sum(x["right"] for x in result["details"]) == 580 and
                all(x["placements"] == 0 for x in result["details"]),
                "all arithmetic profiles and right exteriors")
        require(result["work"] == 23485390 and result["endpointY"] == "0123456" and
                result["rightCount"] == 580 and result["joinAttempts"] == 23385600 and
                result["legal"] == result["signatures"] == 0 and
                result["records"] == [], "no disjoint exterior join")
    print("C078 verified: no disjoint join in 23385600 exterior trials.")


if __name__ == "__main__":
    main()
