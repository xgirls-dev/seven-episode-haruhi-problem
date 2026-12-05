"""Rebuild the exterior census and replay the exact exclusion."""
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
INPUTS = HERE.parents[1] / "research" / "dot"
COLLECT = HERE.parent / "C035-first-interior-4-24" / "check.cjs"

def require(condition, reason):
    if not condition:
        raise SystemExit("C040 failed: " + reason)

def check():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
            "5be473d0cb6791c9b5608dde9b0634c2003d8627f91f13d16e671e280a6ff38b", "collector")
    d = json.loads((HERE / "expected.json").read_text())
    require(d["pair"] == [0, 30], "scope")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory() as temp:
        wd = Path(temp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=260)
        def read(name, digest):
            data = (wd / name).read_bytes()
            require(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(INPUTS / name, wd / name)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = INPUTS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "0", "30", "6000000")
        x = read("pilot.json", d["pilotDigest"])
        require(x["pair"] == d["pair"] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == d["profiles"] and
                all(x[k] == d[k] for k in ("rightCount", "joinAttempts", "work", "legal", "signatures")),
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r = read("reach.json", d["reachDigest"])
        require(r["pair"] == d["pair"] and r["raw"] == d["signatures"] and r["orbits"] == d["orbits"]
                and len(r["closed"]) == d["reachOrbits"] and
                sum(y["count"] for y in r["closed"]) == d["reachPlacements"] and
                all(y["R"] == 50 and type(y["missing"]) is int and 0 <= y["missing"] < 720
                    for y in r["closed"]), "reachability exclusion")
        require(len(r["open"]) == d["phaseOrbits"] and
                sum(y["count"] for y in r["open"]) == d["phasePlacements"] and
                d["phasePlacements"] + d["reachPlacements"] == d["legal"] and
                d["phaseOrbits"] + d["reachOrbits"] == d["orbits"], "complete partition")
        if r["open"]:
            (wd / "input.json").write_text(json.dumps(r["open"], separators=(",", ":")))
            parts = ('proof.json.gz.part00', 'proof.json.gz.part01', 'proof.json.gz.part02', 'proof.json.gz.part03')
            packed = b"".join((HERE / name).read_bytes() for name in parts)
            with gzip.GzipFile(fileobj=io.BytesIO(packed)) as proof:
                (wd / "proof.json").write_bytes(proof.read())
            run(HERE / "phase.cjs", "exact", "input.json", "proof.json", "checked.json")
            p = json.loads((wd / "checked.json").read_text())
            require(not p["weak"] and not p["todo"] and len(p["c"]) == d["phaseOrbits"] and
                    sum(y["count"] for y in p["c"]) == d["phasePlacements"] and
                    min(y["exact"]["value"] - y["exact"]["threshold"] for y in p["c"]) ==
                    d["minExcess"] > 0, "integer checks")
    print(f"C040 verified: no completion at any of {d['legal']} placements")

if __name__ == "__main__":
    check()
