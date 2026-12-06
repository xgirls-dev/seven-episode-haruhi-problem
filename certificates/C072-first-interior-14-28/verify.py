"""Replay the exterior exclusion for first-interior (14,28)."""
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
        raise SystemExit(f"C072 failed: {reason}")


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c072-") as tmp:
        d = Path(tmp)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(LEGACY / name, d / name)
        shutil.copyfile(COLLECTOR, d / "check.cjs")
        bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        subprocess.run(["node", "check.cjs", str(bounds), "14", "28", "40000000"],
                       cwd=d, env=env, check=True, timeout=120, stdout=subprocess.DEVNULL)
        raw = (d / "pilot.json").read_bytes()
        require(hashlib.sha256(raw).hexdigest() ==
                "52612ac0556b629b5b3f503325c4ff45da380aa0a909ba00b0a097eb1840f232",
                "census digest")
        result = json.loads(raw)
        require(result["pair"] == [14, 28] and result["hit"] is False, "uncapped full census")
        require(len(result["profiles"]) == len(result["details"]) == 914 and
                sum(x["right"] for x in result["details"]) == 896 and
                all(x["placements"] == 0 for x in result["details"]),
                "all arithmetic profiles and right exteriors")
        require(result["work"] == 36151888 and result["endpointY"] == "0123456" and
                result["rightCount"] == 896 and result["joinAttempts"] == 36126720 and
                result["legal"] == result["signatures"] == 0 and
                result["records"] == [], "no disjoint exterior join")
    print("C072 verified: no disjoint join in 36126720 exterior trials.")


if __name__ == "__main__":
    main()
