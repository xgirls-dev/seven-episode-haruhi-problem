"""Regenerate the (0,28) exterior census and verify both exclusion steps."""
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
        raise SystemExit("C037 failed: " + why)

def main():
    need(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
         "5be473d0cb6791c9b5608dde9b0634c2003d8627f91f13d16e671e280a6ff38b", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory() as tmp:
        wd = Path(tmp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=180)
        def read(name, digest):
            data = (wd / name).read_bytes()
            need(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(INPUTS / name, wd / name)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = INPUTS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "0", "28", "1000000")
        x = read("pilot.json", "fcf66f27c52ec5082c4d84e0a155fca80c840d6bf46ed69006a099060eb9c39e")
        need(x["pair"] == [0, 28] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 4480 and x["rightCount"] == 104 and
             x["joinAttempts"] == 524160 and x["work"] == 633071 and
             x["legal"] == 416 and x["signatures"] == 73, "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r = read("reach.json", "f3016dafec06dd60cbd86412fee5d1d229072ef236552aed9925275fed2ff5b1")
        need(r["orbits"] == 66 and len(r["closed"]) == 50 and
             sum(y["count"] for y in r["closed"]) == 288 and len(r["open"]) == 16 and
             sum(y["count"] for y in r["open"]) == 128, "reach split")
        (wd / "input.json").write_text(json.dumps(r["open"], separators=(",", ":")))
        with gzip.open(HERE / "proof.json.gz", "rb") as proof:
            (wd / "proof.json").write_bytes(proof.read())
        run(HERE / "phase.cjs", "exact", "input.json", "proof.json", "checked.json")
        p = json.loads((wd / "checked.json").read_text())
        need(not p["weak"] and not p["todo"] and len(p["c"]) == 16 and
             sum(y["count"] for y in p["c"]) == 128 and
             min(y["exact"]["value"] - y["exact"]["threshold"] for y in p["c"]) ==
             19892, "integer checks")
    print("C037 verified: no completion at any of 416 placements")

if __name__ == "__main__":
    main()
