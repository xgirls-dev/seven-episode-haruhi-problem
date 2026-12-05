"""Rebuild and verify the (4,38) exclusion without an optimizer."""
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
        raise SystemExit("C054 failed: " + what)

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
    with tempfile.TemporaryDirectory(prefix="haruhi-c054-") as td:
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
        run(wd/"check.cjs",str(bounds),"4","38","475000000")
        x=read("pilot.json","aaca306dfba4be6b6436144bee9c016e178695cdc4dffcb6d4ce4615ed61b9f1")
        require(x["pair"]==[4,38] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==914 and x["rightCount"]==20192 and
                x["joinAttempts"]==146926080 and x["work"]==147078119 and
                x["legal"]==2176384 and x["signatures"]==159036,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","d199ca09ad6d4db7e24c20b3ecfa606fe5407f6fd1c7663c6e550e74a5bab031")
        require(r["pair"]==[4,38] and r["raw"]==159036 and r["orbits"]==57738 and
                len(r["closed"])==47275 and len(r["open"])==10463 and
                sum(y["count"] for y in r["closed"])==1778560 and
                all(y["R"]==66 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02')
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
        require(accounted==397824 and accounted+1778560==x["legal"],"all placements accounted")
    print("C054 verified: no completion at any of 2176384 placements")

if __name__=="__main__":
    main()
