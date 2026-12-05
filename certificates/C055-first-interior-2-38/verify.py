"""Rebuild and verify the (2,38) exclusion without an optimizer."""
import hashlib
import json
import lzma
import os
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parents[1] / "research" / "dot"
COLLECT = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"

def require(ok, what):
    if not ok:
        raise SystemExit("C055 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE.parent/"C053-first-interior-0-38"
    for f,digest in {
        "compact-phase.cjs":"79939883e91d65b010aef0fef9a476c892cbdd4125d5539d0afb5ecc9b074b8e",
        "compact-group-phase.cjs":"503c3ad7fc20a2ee092dbb2465b0f1a81974f30177226ce03e6f19a49f0c77a0",
        "envelope.cjs":"06a398764291bb776fb64c925f74d3b74270efa0a5c325835d82b78861a5bf0c"
    }.items():
        require(hashlib.sha256((phase/f).read_bytes()).hexdigest()==digest, f+" digest")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c055-") as td:
        wd=Path(td)
        def run(script,*args):
            subprocess.run(["node",str(script),*args],cwd=wd,env=env,check=True,
                stdout=subprocess.DEVNULL,timeout=1200)
        def read(fn,digest=None):
            data=(wd/fn).read_bytes()
            if digest:
                require(hashlib.sha256(data).hexdigest()==digest, fn+" digest")
            return json.loads(data)
        for n in ("defect17-sequence-cap-overlay.json","defect17-shortfall-budget6.json"):
            shutil.copyfile(LEGACY/n,wd/n)
        shutil.copyfile(COLLECT,wd/"check.cjs")
        bounds=LEGACY/"residual17-w102-nine-link-315-even-2-42-capD.txt"
        run(wd/"check.cjs",str(bounds),"2","38","475000000")
        x=read("pilot.json","2ced18aff6c674e3f10d0596f8df241c578eb6a8efaae6f4add120024cefa985")
        require(x["pair"]==[2,38] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==2307 and x["rightCount"]==33664 and
                x["joinAttempts"]==189826560 and x["work"]==190098349 and
                x["legal"]==3014016 and x["signatures"]==273342,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","1ebbb6794a5e8f813056a4ef3ad7669325537e44ef25e41b93e4f2be88964b17")
        require(r["pair"]==[2,38] and r["raw"]==273342 and r["orbits"]==113564 and
                len(r["closed"])==80800 and len(r["open"])==32764 and
                sum(y["count"] for y in r["closed"])==1989504 and
                all(y["R"]==66 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02', 'proof.json.xz.part03', 'proof.json.xz.part04', 'proof.json.xz.part05', 'proof.json.xz.part06', 'proof.json.xz.part07', 'proof.json.xz.part08')
        data=lzma.decompress(b"".join((HERE/n).read_bytes() for n in parts))
        raw=json.loads(data)
        require(set(raw)=={"group","envelope","single","envelopeMembers"},"proof shape")
        spec={"groupKeys":[z["key"] for z in raw["group"]],"envelopeMembers":raw["envelopeMembers"]}
        (wd/"spec.json").write_text(json.dumps(spec,separators=(",",":")))
        run(HERE/"rebuild-block.cjs","reach.json","spec.json")
        steps=[("group","compact-group-phase.cjs"),("envelope","envelope.cjs"),("single","compact-phase.cjs")]
        def check(step):
            name,tool=step
            lane=read(name+"-input.json")
            proofs=raw[name]
            require(len(proofs)==len(lane) and all(set(z)=={"key","R","W","scale","net","method"} and
                z["method"]=="dual" for z in proofs),"proof format "+name)
            (wd/f"proof-{name}.json").write_text(json.dumps(proofs,separators=(",",":")))
            run(phase/tool,"exact",f"{name}-input.json",f"proof-{name}.json",f"checked-{name}.json")
            checked=read(f"checked-{name}.json")
            count=sum(z["count"] for z in checked["c"])
            require(not checked["weak"] and not checked["todo"] and len(checked["c"])==len(lane) and
                count==sum(z["count"] for z in lane) and
                all(z["exact"]["value"]>z["exact"]["threshold"] for z in checked["c"]),
                "strict exact inequality "+name)
            return count
        with ThreadPoolExecutor(max_workers=3) as pool:
            accounted=sum(pool.map(check,steps))
        require(accounted==1024512 and accounted+1989504==x["legal"],"all placements accounted")
    print("C055 verified: no completion at any of 3014016 placements")

if __name__=="__main__":
    main()
