"""Regenerate C046 and replay the compact integer certificates without an optimizer."""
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
        raise SystemExit("C046 failed: " + reason)

def main():
    for name, digest in (("compact-phase.cjs", "07984d2873b02264b6d4b673ec87a05dfc93f104a357450f90916280231de9c3"),
                         ("compact-group-phase.cjs", "85f9635f007b73c370113121ca7061990fa34d64804bd893fa98920166f8d262")):
        require(hashlib.sha256((TOOLS / name).read_bytes()).hexdigest() == digest, name)
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c046-") as temp:
        wd = Path(temp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=380)
        def read(name, digest):
            data = (wd / name).read_bytes()
            require(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(INPUTS / name, wd / name)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = INPUTS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "2", "32", "140000000")
        x = read("pilot.json", "9010ad21d91860a1f2b46a0f2596270a20027cf9c1c3c47f8e5798d6ff8f36e3")
        require(x["pair"] == [2, 32] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == 9044 and
                x["rightCount"] == 8148 and x["joinAttempts"] == 42678720 and
                x["work"] == 43135148 and x["legal"] == 149316 and x["signatures"] == 20797,
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        read("reach.json", "6e51b1fce3a89cee0c46c68da2e415dffa23d5229adb2040c6c46bf92679ba6a")
        run(HERE / "partition.cjs")
        parts = ('proof.json.gz.part00', 'proof.json.gz.part01', 'proof.json.gz.part02', 'proof.json.gz.part03', 'proof.json.gz.part04')
        data = gzip.decompress(b"".join((HERE / n).read_bytes() for n in parts))
        raw = json.loads(data)
        require(set(raw) == {"group", "single"}, "proof shape")
        for name, tool, orbits, count in [
                ("group", "compact-group-phase.cjs", 568, 37032),
                ("single", "compact-phase.cjs", 3917, 58440)]:
            require(len(raw[name]) == orbits and all(set(z) == {"key", "R", "W", "scale", "net", "method"}
                    and z["method"] == "dual" for z in raw[name]), "compact proof records")
            (wd / "proof.json").write_text(json.dumps(raw[name], separators=(",", ":")))
            run(TOOLS / tool, "exact", f"{name}-input.json", "proof.json", "checked.json")
            x = json.loads((wd / "checked.json").read_text())
            require(not x["weak"] and not x["todo"] and len(x["c"]) == orbits and
                    sum(y["count"] for y in x["c"]) == count and
                    all(y["exact"]["value"] > y["exact"]["threshold"] for y in x["c"]),
                    "exact integer certificates")
    print("C046 verified: no completion at any of 149316 placements")

if __name__ == "__main__":
    main()
