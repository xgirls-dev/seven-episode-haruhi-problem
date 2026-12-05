"""Rebuild and verify C047, including its cross-mask relaxation proofs."""
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
CAPS = HERE.parents[1] / "research" / "dot"
COLLECT = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"

def need(test, label):
    if not test:
        raise SystemExit("C047 failed: " + label)

def main():
    need(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
         "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c047-") as temp:
        wd = Path(temp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=500)
        def read(name, digest):
            data = (wd / name).read_bytes()
            need(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for n in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(CAPS / n, wd / n)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = CAPS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "0", "34", "250000000")
        x=read("pilot.json","f7f6516c8e40091e4352e0f93e885cde8ed8af35cc0a97e41cd931bb5bebfd01")
        need(x["pair"] == [0, 34] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 9044 and
             x["rightCount"] == 12796 and x["joinAttempts"] == 64491840 and
             x["work"] == 64897418 and x["legal"] == 262528 and x["signatures"] == 37424,
             "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r=read("reach.json","3471699a7a331c16f8f89ae79ed2d9cb140a3e83c90dfa138947deb7a572916a")
        need(r["pair"] == [0, 34] and r["raw"] == 37424 and r["orbits"] == 21116
             and len(r["closed"]) == 10177 and len(r["open"]) == 10939
             and sum(y["count"] for y in r["closed"]) == 108142
             and all(y["R"] == 58 and type(y["missing"]) is int and 0 <= y["missing"] < 720
                     for y in r["closed"]), "reach split")
        parts=('proof.json.gz.part00', 'proof.json.gz.part01', 'proof.json.gz.part02', 'proof.json.gz.part03', 'proof.json.gz.part04', 'proof.json.gz.part05', 'proof.json.gz.part06')
        data=gzip.decompress(b"".join((HERE/n).read_bytes() for n in parts))
        raw=json.loads(data)
        need(set(raw)=={"group","single","envelope","members"}, "proof shape")
        (wd/"members.json").write_text(json.dumps(raw["members"],separators=(",",":")))
        run(HERE/"envelope-rebuild.cjs","reach.json","members.json")
        lanes=[("group","compact-group-phase.cjs"),("envelope","envelope.cjs"),("single","compact-phase.cjs")]
        def check_lane(pair):
            name,tool=pair
            lane=json.loads((wd/f"{name}-input.json").read_text())
            need(len(raw[name])==len(lane) and all(set(z)=={"key","R","W","scale","net","method"}
                 and z["method"]=="dual" for z in raw[name]), "compact records "+name)
            (wd/f"proof-{name}.json").write_text(json.dumps(raw[name],separators=(",",":")))
            run(HERE/tool,"exact",f"{name}-input.json",f"proof-{name}.json",f"checked-{name}.json")
            v=json.loads((wd/f"checked-{name}.json").read_text())
            count=sum(z["count"] for z in v["c"])
            need(not v["weak"] and not v["todo"] and len(v["c"])==len(lane)
                 and count==sum(z["count"] for z in lane)
                 and all(z["exact"]["value"]>z["exact"]["threshold"] for z in v["c"]), "exact "+name)
            return count
        with ThreadPoolExecutor(max_workers=3) as pool:
            accounted=sum(pool.map(check_lane,lanes))
        need(accounted==154386 and accounted+108142==x["legal"], "all placements accounted")
    print("C047 verified: no completion at any of 262528 placements")

if __name__ == "__main__":
    main()
