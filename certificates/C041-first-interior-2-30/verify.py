"""Regenerate C041 and replay the compact integer certificates without an optimizer."""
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
        raise SystemExit("C041 failed: " + reason)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
            "5be473d0cb6791c9b5608dde9b0634c2003d8627f91f13d16e671e280a6ff38b", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c041-") as temp:
        wd = Path(temp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=310)
        def read(name, digest):
            data = (wd / name).read_bytes()
            require(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(INPUTS / name, wd / name)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = INPUTS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "2", "30", "42000000")
        x = read("pilot.json", "4a81b6bcf95f949db0a96c1ae9d7a20350f86f007c539df177269f7f7cde68b4")
        require(x["pair"] == [2, 30] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == 9554 and
                x["rightCount"] == 4084 and x["joinAttempts"] == 21389760 and
                x["work"] == 21777808 and x["legal"] == 37452 and x["signatures"] == 4711,
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        read("reach.json", "3ac3dca29f03a2311865fa833eb008666905ad7dbda5fac47e7003ae42adcd96")
        run(HERE / "partition.cjs")
        parts = ('proof.json.gz.part00', 'proof.json.gz.part01')
        data = gzip.decompress(b"".join((HERE / n).read_bytes() for n in parts))
        raw = json.loads(data)
        require(set(raw) == {"group", "single"}, "proof shape")
        for name, tool, orbits, count in [
                ("group", "compact-group-phase.cjs", 106, 6720),
                ("single", "compact-phase.cjs", 1489, 20548)]:
            require(len(raw[name]) == orbits and all(set(z) == {"key", "R", "W", "scale", "net", "method"}
                    and z["method"] == "dual" for z in raw[name]), "compact proof records")
            (wd / "proof.json").write_text(json.dumps(raw[name], separators=(",", ":")))
            run(HERE / tool, "exact", f"{name}-input.json", "proof.json", "checked.json")
            x = json.loads((wd / "checked.json").read_text())
            require(not x["weak"] and not x["todo"] and len(x["c"]) == orbits and
                    sum(y["count"] for y in x["c"]) == count and
                    all(y["exact"]["value"] > y["exact"]["threshold"] for y in x["c"]),
                    "exact integer certificates")
    print("C041 verified: no completion at any of 37452 placements")

if __name__ == "__main__":
    main()
