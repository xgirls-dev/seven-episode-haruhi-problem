"""Rebuild and verify C049, including its cross-mask relaxation proofs."""
import lzma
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
PHASE = HERE.parent / "C047-first-interior-0-34"
ENVELOPE = HERE.parent / "C048-first-interior-4-34" / "envelope.cjs"

def need(test, label):
    if not test:
        raise SystemExit("C049 failed: " + label)

def main():
    need(hashlib.sha256(ENVELOPE.read_bytes()).hexdigest() == "622ef49c31d3bd46610d0883c02d5ed4655a796ac499aac7f1ec46dba84039b6", "envelope checker")
    for name,digest in (('compact-phase.cjs', 'b3fb5bfb40a531fcc2d7052cbd627e8fa18552facf7ba225cfd6efe9a59799da'), ('compact-group-phase.cjs', 'd499bd5d495717e6c8c42d0044233c05e1cf6ff3bce8f39ce5c473358e4a8464')):
        need(hashlib.sha256((PHASE/name).read_bytes()).hexdigest() == digest, name)
    need(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
         "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c049-") as temp:
        wd = Path(temp)
        def run(script, *args):
            subprocess.run(["node", str(script), *args], cwd=wd, env=env, check=True,
                           stdout=subprocess.DEVNULL, timeout=630)
        def read(name, digest):
            data = (wd / name).read_bytes()
            need(hashlib.sha256(data).hexdigest() == digest, name)
            return json.loads(data)
        for n in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
            shutil.copyfile(CAPS / n, wd / n)
        shutil.copyfile(COLLECT, wd / "check.cjs")
        cap = CAPS / "residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd / "check.cjs", str(cap), "2", "34", "270000000")
        x=read("pilot.json","81b3ba7d847e03dc405cc504c771490a204924ac82c1971436377fd81b60d2ef")
        need(x["pair"] == [2, 34] and x["hit"] is False and
             len(x["profiles"]) == len(x["details"]) == 7040 and
             x["rightCount"] == 17048 and x["joinAttempts"] == 100537920 and
             x["work"] == 100995966 and x["legal"] == 970680 and x["signatures"] == 106345,
             "exterior census")
        run(HERE / "reach.cjs", "pilot.json")
        r=read("reach.json","1d2f6136deb6ea9ed6da6d411d406ecbb232174929f0ca490d8d5d1de97b3abf")
        need(r["pair"] == [2, 34] and r["raw"] == 106345 and r["orbits"] == 46216
             and len(r["closed"]) == 25003 and len(r["open"]) == 21213
             and sum(y["count"] for y in r["closed"]) == 391504
             and all(y["R"] == 58 and type(y["missing"]) is int and 0 <= y["missing"] < 720
                     for y in r["closed"]), "reach split")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02', 'proof.json.xz.part03', 'proof.json.xz.part04')
        data=lzma.decompress(b"".join((HERE/n).read_bytes() for n in parts))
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
            run(ENVELOPE if name=="envelope" else PHASE/tool,"exact",f"{name}-input.json",f"proof-{name}.json",f"checked-{name}.json")
            v=json.loads((wd/f"checked-{name}.json").read_text())
            count=sum(z["count"] for z in v["c"])
            need(not v["weak"] and not v["todo"] and len(v["c"])==len(lane)
                 and count==sum(z["count"] for z in lane)
                 and all(z["exact"]["value"]>z["exact"]["threshold"] for z in v["c"]), "exact "+name)
            return count
        with ThreadPoolExecutor(max_workers=3) as pool:
            accounted=sum(pool.map(check_lane,lanes))
        need(accounted==579176 and accounted+391504==x["legal"], "all placements accounted")
    print("C049 verified: no completion at any of 970680 placements")

if __name__ == "__main__":
    main()
