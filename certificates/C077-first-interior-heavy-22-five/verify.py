"""Replay both remaining first-interior exclusions at heavy hole count 22."""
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
    (6, 4474, 0, 0, 113969,
     "d237c3f5b0e1de89a1ab9a273d0e83d84a345cc4fe42926e658a2cedb56ee17d"),
    (8, 6916, 0, 0, 142536,
     "c1cef76ac11612a50f269db9b57ea967e66aaec6ae5952213992689500224454"),
    (10, 9374, 32, 2257920, 2443740,
     "076600508ccc6589a0da7296d3744aa61926e6d9cfd6a66e73ba93d59ba1f83c"),
    (12, 8556, 64, 3225600, 3353535,
     "c87bf789c9830614176e3c239d8d93e1a61efefc9b713e2acb7fabf84ca7374e"),
    (16, 2966, 352, 5322240, 5365301,
     "b4b396985562380374580be362a5cec6d7e17d0ed7b24e4aa0c7c5db2cb4f30d"),
)





def require(ok, reason):
    if not ok:
        raise SystemExit("C077 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, digest in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c077-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")
            subprocess.run(["node", "check.cjs", str(bounds), str(light), "22", "20000000"],
                           cwd=d, env=env, check=True, timeout=80, stdout=subprocess.DEVNULL)
            raw = (d / "pilot.json").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, "census digest")
            x = json.loads(raw)
            require(x["pair"] == [light, 22] and x["hit"] is False
                    and x["endpointY"] == "0123456", "complete normalized census")
            require(len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == sum(q["right"] for q in x["details"]) == right
                    and x["joinAttempts"] == joins and x["work"] == work
                    and all(q["placements"] == 0 for q in x["details"]), "exterior counts")
            require(x["legal"] == x["signatures"] == 0 and x["records"] == [],
                    "no disjoint exterior join")
    print("C077 verified: five heavy-22 pairs are excluded at the exterior stage.")


if __name__ == "__main__":
    main()
