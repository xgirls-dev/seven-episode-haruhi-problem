"""Recompute the complete (4,26) census and two-sided exclusion."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
INPUTS = HERE.parents[1] / "research" / "dot"
COLLECT = HERE.parent / "C035-first-interior-4-24" / "check.cjs"

def need(test, why):
    if not test:
        raise SystemExit("C039 failed: " + why)

def main():
    need(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
         "5be473d0cb6791c9b5608dde9b0634c2003d8627f91f13d16e671e280a6ff38b", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory() as tmp:
        wd = Path(tmp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=240)
        def read(name, digest):
            data = (wd / name).read_bytes()
            need(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(INPUTS / name, wd / name)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = INPUTS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "4", "26", "600000")
        x = read("pilot.json", "e7529c8b761c12ea0fbf5cb68258f3b1ab57e8411070e2b0a4950735cd04d23b")
        need(x["pair"] == [4, 26] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 6946 and x["rightCount"] == 48 and
             x["joinAttempts"] == 241920 and x["work"] == 464153 and
             x["legal"] == 4 and x["signatures"] == 2, "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r = read("reach.json", "f5f66fba31f13e0ba8fd28912db4c223b364bbfe68d8859fa5fd025bb161d8bc")
        need(r["pair"] == [4, 26] and r["raw"] == r["orbits"] == len(r["closed"]) == 2
             and not r["open"] and len({y["key"] for y in r["closed"]}) == 2
             and all(y["R"] == 42 and y["count"] == 2 and
                     type(y["missing"]) is int and 0 <= y["missing"] < 720
                     for y in r["closed"]), "complete reach exclusion")
    print("C039 verified: no completion at any of four placements")

if __name__ == "__main__":
    main()
