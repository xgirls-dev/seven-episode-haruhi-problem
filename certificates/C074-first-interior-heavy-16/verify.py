"""Replay both remaining first-interior exclusions at heavy hole count 16."""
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
CASES = (
    (14, 1076, 0, 0, 12505,
     "8156efaf9a4b0c822890a1979fa36d5a2e1b57e63e35687470a495a1a8b8bf6d"),
    (16, 1542, 32, 483840, 502151,
     "0b651b463dcde3729cfd44b2e65a4afd694718f23643282e5165c3d08c7b7599"),
)


def require(ok, reason):
    if not ok:
        raise SystemExit("C074 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, digest in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c074-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")
            subprocess.run(["node", "check.cjs", str(bounds), str(light), "16", "2000000"],
                           cwd=d, env=env, check=True, timeout=80, stdout=subprocess.DEVNULL)
            raw = (d / "pilot.json").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, "census digest")
            x = json.loads(raw)
            require(x["pair"] == [light, 16] and x["hit"] is False
                    and x["endpointY"] == "0123456", "complete normalized census")
            require(len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == sum(q["right"] for q in x["details"]) == right
                    and x["joinAttempts"] == joins and x["work"] == work
                    and all(q["placements"] == 0 for q in x["details"]), "exterior counts")
            require(x["legal"] == x["signatures"] == 0 and x["records"] == [],
                    "no disjoint exterior join")
    print("C074 verified: both remaining heavy-16 pairs are excluded at the exterior stage.")


if __name__ == "__main__":
    main()
