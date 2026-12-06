"""Replay both remaining first-interior exclusions at heavy hole count 20."""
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
    (8, 4326, 0, 0, 70458,
     "256d7fd34b086921895c9166742aa45e2cc9ee24df346360d5c2a21e203560cb"),
    (10, 6314, 0, 0, 105497,
     "e8bbfb286ae2dc134d129d65a92f41d513574bb87325b903da931e9d27743b93"),
    (12, 7772, 32, 1612800, 1715046,
     "429ff6b45df2c27946bd2ec07617c20c2e1711e029bf0822b7c773c5ca2ca207"),
    (14, 6214, 64, 2580480, 2668274,
     "bc1377abedca1e913275725688593cbde7ab6441f7b638442b8e899119f92098"),
    (16, 3250, 580, 8769600, 8812651,
     "8b071a0804315e966e05f8c0702f61313cfe57bee8a11d878bdb58cbdfd8fb71"),
)




def require(ok, reason):
    if not ok:
        raise SystemExit("C076 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, digest in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c076-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")
            subprocess.run(["node", "check.cjs", str(bounds), str(light), "20", "20000000"],
                           cwd=d, env=env, check=True, timeout=80, stdout=subprocess.DEVNULL)
            raw = (d / "pilot.json").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, "census digest")
            x = json.loads(raw)
            require(x["pair"] == [light, 20] and x["hit"] is False
                    and x["endpointY"] == "0123456", "complete normalized census")
            require(len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == sum(q["right"] for q in x["details"]) == right
                    and x["joinAttempts"] == joins and x["work"] == work
                    and all(q["placements"] == 0 for q in x["details"]), "exterior counts")
            require(x["legal"] == x["signatures"] == 0 and x["records"] == [],
                    "no disjoint exterior join")
    print("C076 verified: all five remaining heavy-20 pairs are excluded at the exterior stage.")


if __name__ == "__main__":
    main()
