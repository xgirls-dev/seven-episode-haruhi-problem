"""Replay both remaining first-interior exclusions at heavy hole count 18."""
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
    (10, 3250, 0, 0, 45192,
     "1e5ace062129f4308dc098c7c03338c9ee23269b7425474190f1d54e68ea8d62"),
    (12, 3910, 0, 0, 46145,
     "435d2b4aef6918c4f4153727239ee27988f0761b5188f1c01c27b1b824dbc98d"),
    (14, 4176, 32, 1290240, 1343493,
     "8b571771cd1490c0110e46e7af6a7771680f53f6bb98d278e103a7010dae8d47"),
    (16, 2508, 64, 967680, 998240,
     "1b4fc2d202b0cce5975bcde16e13350038bdda3aeeb190582150b8d81e0c6f4c"),
)



def require(ok, reason):
    if not ok:
        raise SystemExit("C075 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, digest in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c075-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")
            subprocess.run(["node", "check.cjs", str(bounds), str(light), "18", "2000000"],
                           cwd=d, env=env, check=True, timeout=80, stdout=subprocess.DEVNULL)
            raw = (d / "pilot.json").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, "census digest")
            x = json.loads(raw)
            require(x["pair"] == [light, 18] and x["hit"] is False
                    and x["endpointY"] == "0123456", "complete normalized census")
            require(len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == sum(q["right"] for q in x["details"]) == right
                    and x["joinAttempts"] == joins and x["work"] == work
                    and all(q["placements"] == 0 for q in x["details"]), "exterior counts")
            require(x["legal"] == x["signatures"] == 0 and x["records"] == [],
                    "no disjoint exterior join")
    print("C075 verified: all four remaining heavy-18 pairs are excluded at the exterior stage.")


if __name__ == "__main__":
    main()
