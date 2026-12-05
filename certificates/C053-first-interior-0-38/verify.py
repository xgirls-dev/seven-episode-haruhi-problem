"""Rebuild and verify the (0,38) exclusion without an optimizer."""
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
        raise SystemExit("C053 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c053-") as td:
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
        run(wd/"check.cjs",str(bounds),"0","38","425000000")
        x=read("pilot.json","14e4bd1fc7cf334c8202a84be908cf406eeb69f89411314ec8178b9d4c4594d3")
        require(x["pair"]==[0,38] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==4488 and x["rightCount"]==37344 and
                x["joinAttempts"]==188213760 and x["work"]==188563129 and
                x["legal"]==2316016 and x["signatures"]==267390,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","dbd6299b9599f10c184d1976b4bf3981a15c309b30815f0018a75743d943025e")
        require(r["pair"]==[0,38] and r["raw"]==267390 and r["orbits"]==119758 and
                len(r["closed"])==78421 and len(r["open"])==41337 and
                sum(y["count"] for y in r["closed"])==1369904 and
                all(y["R"]==66 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02', 'proof.json.xz.part03', 'proof.json.xz.part04', 'proof.json.xz.part05', 'proof.json.xz.part06', 'proof.json.xz.part07', 'proof.json.xz.part08', 'proof.json.xz.part09', 'proof.json.xz.part10')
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
        require(accounted==946112 and accounted+1369904==x["legal"],"all placements accounted")
    print("C053 verified: no completion at any of 2316016 placements")

if __name__=="__main__":
    main()
