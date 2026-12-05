"""Regenerate C044 and replay the compact integer certificates without an optimizer."""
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
        raise SystemExit("C044 failed: " + reason)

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
        run(wd / "check.cjs", str(cap), "4", "30", "56000000")
        x = read("pilot.json", "9871fc5c6afe37106530c0b2165fa74980f2c5c991b77bf3fc4dfcf027ae1cb5")
        require(x["pair"] == [4, 30] and x["hit"] is False and
                len(x["profiles"]) == len(x["details"]) == 9044 and
                x["rightCount"] == 2092 and x["joinAttempts"] == 13769280 and
                x["work"] == 14205156 and x["legal"] == 18812 and x["signatures"] == 2637,
                "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        read("reach.json", "ae2745324c24a00272e5bd66a3496ce5a42adb8ceb8f1e057c32c401b2fbeb71")
        run(HERE / "partition.cjs")
        parts = ('proof.json.gz.part00',)
        data = gzip.decompress(b"".join((HERE / n).read_bytes() for n in parts))
        raw = json.loads(data)
        require(set(raw) == {"group", "single"}, "proof shape")
        for name, tool, orbits, count in [
                ("group", "compact-group-phase.cjs", 16, 848),
                ("single", "compact-phase.cjs", 691, 10536)]:
            require(len(raw[name]) == orbits and all(set(z) == {"key", "R", "W", "scale", "net", "method"}
                    and z["method"] == "dual" for z in raw[name]), "compact proof records")
            (wd / "proof.json").write_text(json.dumps(raw[name], separators=(",", ":")))
            run(HERE / tool, "exact", f"{name}-input.json", "proof.json", "checked.json")
            x = json.loads((wd / "checked.json").read_text())
            require(not x["weak"] and not x["todo"] and len(x["c"]) == orbits and
                    sum(y["count"] for y in x["c"]) == count and
                    all(y["exact"]["value"] > y["exact"]["threshold"] for y in x["c"]),
                    "exact integer certificates")
    print("C044 verified: no completion at any of 18812 placements")

if __name__ == "__main__":
    main()
