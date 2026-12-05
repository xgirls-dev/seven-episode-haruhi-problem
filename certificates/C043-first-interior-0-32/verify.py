"""Regenerate C043 and replay the compact integer certificates without an optimizer."""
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
COLLECT = HERE / "check-cached.cjs"

def require(condition, reason):
    if not condition:
        raise SystemExit("C043 failed: " + reason)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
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
        run(wd / "check.cjs", str(cap), "0", "32", "42000000")
        x = read("pilot.json", "297da69c058efaee8c8798ca365c00e162349a1523dad240d9baa4394d07edb5")
        require(x["pair"] == [0, 32] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == 9554 and
                x["rightCount"] == 6124 and x["joinAttempts"] == 30864960 and
                x["work"] == 31204283 and x["legal"] == 58792 and x["signatures"] == 7908,
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        read("reach.json", "141068f33146aed153f39e5a7423aba9f5334a5535410ebd1022c058b064c821")
        run(HERE / "partition.cjs")
        parts = ('proof.json.gz.part00', 'proof.json.gz.part01', 'proof.json.gz.part02')
        data = gzip.decompress(b"".join((HERE / n).read_bytes() for n in parts))
        raw = json.loads(data)
        require(set(raw) == {"group", "single"}, "proof shape")
        for name, tool, orbits, count in [
                ("group", "compact-group-phase.cjs", 505, 20792),
                ("single", "compact-phase.cjs", 1859, 22278)]:
            require(len(raw[name]) == orbits and all(set(z) == {"key", "R", "W", "scale", "net", "method"}
                    and z["method"] == "dual" for z in raw[name]), "compact proof records")
            (wd / "proof.json").write_text(json.dumps(raw[name], separators=(",", ":")))
            run(HERE / tool, "exact", f"{name}-input.json", "proof.json", "checked.json")
            x = json.loads((wd / "checked.json").read_text())
            require(not x["weak"] and not x["todo"] and len(x["c"]) == orbits and
                    sum(y["count"] for y in x["c"]) == count and
                    all(y["exact"]["value"] > y["exact"]["threshold"] for y in x["c"]),
                    "exact integer certificates")
    print("C043 verified: no completion at any of 58792 placements")

if __name__ == "__main__":
    main()
