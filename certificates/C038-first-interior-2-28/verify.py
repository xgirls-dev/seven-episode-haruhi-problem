"""Regenerate the (2,28) exterior census and verify both exclusion steps."""
import gzip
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
        raise SystemExit("C038 failed: " + why)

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
        run(wd / "check.cjs", str(cap), "2", "28", "6000000")
        x = read("pilot.json", "f9e7c5918bbeb54d1bf8125e80185e9620b42898b92957e5273c7d3ac960c5b0")
        need(x["pair"] == [2, 28] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 6946 and x["rightCount"] == 488 and
             x["joinAttempts"] == 2459520 and x["work"] == 2704191 and
             x["legal"] == 2212 and x["signatures"] == 354, "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r = read("reach.json", "97bd27a36f6d725efb321303dac5194b0dcef9d06b0a94548f02571b8b8df9c3")
        need(r["orbits"] == 322 and len(r["closed"]) == 202 and
             sum(y["count"] for y in r["closed"]) == 1340 and len(r["open"]) == 120 and
             sum(y["count"] for y in r["open"]) == 872, "reach split")
        (wd / "input.json").write_text(json.dumps(r["open"], separators=(",", ":")))
        with gzip.open(HERE / "proof.json.gz", "rb") as proof:
            (wd / "proof.json").write_bytes(proof.read())
        run(HERE / "phase.cjs", "exact", "input.json", "proof.json", "checked.json")
        p = json.loads((wd / "checked.json").read_text())
        need(not p["weak"] and not p["todo"] and len(p["c"]) == 120 and
             sum(y["count"] for y in p["c"]) == 872 and
             min(y["exact"]["value"] - y["exact"]["threshold"] for y in p["c"]) ==
             19877, "integer checks")
    print("C038 verified: no completion at any of 2212 placements")

if __name__ == "__main__":
    main()
