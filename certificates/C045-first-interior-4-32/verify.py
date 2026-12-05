"""Regenerate C045 and replay the compact integer certificates without an optimizer."""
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
TOOLS = HERE.parent / "C043-first-interior-0-32"
COLLECT = TOOLS / "check-cached.cjs"

def require(condition, reason):
    if not condition:
        raise SystemExit("C045 failed: " + reason)

def main():
    for name, digest in (("compact-phase.cjs", "07984d2873b02264b6d4b673ec87a05dfc93f104a357450f90916280231de9c3"),
                         ("compact-group-phase.cjs", "85f9635f007b73c370113121ca7061990fa34d64804bd893fa98920166f8d262")):
        require(hashlib.sha256((TOOLS / name).read_bytes()).hexdigest() == digest, name)
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c045-") as temp:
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
        run(wd / "check.cjs", str(cap), "4", "32", "80000000")
        x = read("pilot.json", "49bb8e919e6b0bbf7c921b09f6d67a4368ff3d8a8f9aa4bc5ac681809aec9e78")
        require(x["pair"] == [4, 32] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == 7040 and
                x["rightCount"] == 6752 and x["joinAttempts"] == 63262080 and
                x["work"] == 63707447 and x["legal"] == 201944 and x["signatures"] == 21886,
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        read("reach.json", "ff2e148ab2188c53862d5edfa92f10b24422d1505029c182cf7797e9783efca1")
        run(HERE / "partition.cjs")
        parts = ('proof.json.gz.part00', 'proof.json.gz.part01', 'proof.json.gz.part02')
        data = gzip.decompress(b"".join((HERE / n).read_bytes() for n in parts))
        raw = json.loads(data)
        require(set(raw) == {"group", "single"}, "proof shape")
        for name, tool, orbits, count in [
                ("group", "compact-group-phase.cjs", 521, 66008),
                ("single", "compact-phase.cjs", 2192, 58260)]:
            require(len(raw[name]) == orbits and all(set(z) == {"key", "R", "W", "scale", "net", "method"}
                    and z["method"] == "dual" for z in raw[name]), "compact proof records")
            (wd / "proof.json").write_text(json.dumps(raw[name], separators=(",", ":")))
            run(TOOLS / tool, "exact", f"{name}-input.json", "proof.json", "checked.json")
            x = json.loads((wd / "checked.json").read_text())
            require(not x["weak"] and not x["todo"] and len(x["c"]) == orbits and
                    sum(y["count"] for y in x["c"]) == count and
                    all(y["exact"]["value"] > y["exact"]["threshold"] for y in x["c"]),
                    "exact integer certificates")
    print("C045 verified: no completion at any of 201944 placements")

if __name__ == "__main__":
    main()
