"""Regenerate the (2,26) exterior census and verify both exclusion steps."""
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
        raise SystemExit("C036 failed: " + why)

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
        run(wd / "check.cjs", str(cap), "2", "26", "1000000")
        x = read("pilot.json", "f9f7a0056fcca67fe5ae4297e2144b49354219c3ca847d1e5864a30653b26dd7")
        need(x["pair"] == [2, 26] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 4480 and x["rightCount"] == 72 and
             x["joinAttempts"] == 362880 and x["work"] == 489461 and
             x["legal"] == 256 and x["signatures"] == 40, "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r = read("reach.json", "8b74bafbaab240cb0ffc19e32f08fe321fca3ed99f493db1597e89a27ca40e17")
        need(r["orbits"] == 40 and len(r["closed"]) == 37 and
             sum(y["count"] for y in r["closed"]) == 244 and len(r["open"]) == 3 and
             all(y["count"] == 4 for y in r["open"]), "reach split")
        (wd / "input.json").write_text(json.dumps(r["open"], separators=(",", ":")))
        run(HERE / "phase.cjs", "exact", "input.json", str(HERE / "proof.json"), "checked.json")
        p = json.loads((wd / "checked.json").read_text())
        need(not p["weak"] and not p["todo"] and len(p["c"]) == 3 and
             sum(y["count"] for y in p["c"]) == 12 and
             [y["exact"]["value"] - y["exact"]["threshold"] for y in p["c"]] ==
             [8337473, 5219665, 5369422], "integer checks")
    print("C036 verified: no completion at any of 256 placements")

if __name__ == "__main__":
    main()
