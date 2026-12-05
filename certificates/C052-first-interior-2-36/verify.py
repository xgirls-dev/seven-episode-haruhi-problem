"""Rebuild and verify the (2,36) exclusion without an optimizer."""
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
        raise SystemExit("C052 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE.parent/"C050-first-interior-0-36"
    pins={
        "compact-phase.cjs":"dfaf1aa764b852dc5cbb41f98e227ec9f0e364973a1e337b7b7c48eeb4dff8c5",
        "compact-group-phase.cjs":"907b2784b4d0123449a3ce853e56313fd3b7533dfef099707006edcd55011ea1",
        "envelope.cjs":"756411d65fac2891496ea4b882d4b7d4b6a5eb1ed32d5e5ffe0768396d65b5c2"
    }
    for name,digest in pins.items():
        require(hashlib.sha256((phase/name).read_bytes()).hexdigest()==digest, name+" digest")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c052-") as td:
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
        run(wd/"check.cjs",str(bounds),"2","36","425000000")
        x=read("pilot.json","dce6ad26e43ae336b7eec09c4e740a3dcfcd320cc4e209746a2fbdfb21c9961b")
        require(x["pair"]==[2,36] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==4488 and x["rightCount"]==26504 and
                x["joinAttempts"]==142450560 and x["work"]==142834980 and
                x["legal"]==1180592 and x["signatures"]==153435,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","e2bd610e09a553d487ddacc33e9527a7ddab3b81667eb80978bf7607f3a3555b")
        require(r["pair"]==[2,36] and r["raw"]==153435 and r["orbits"]==70276 and
                len(r["closed"])==49607 and len(r["open"])==20669 and
                sum(y["count"] for y in r["closed"])==746312 and
                all(y["R"]==62 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02', 'proof.json.xz.part03', 'proof.json.xz.part04', 'proof.json.xz.part05')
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
        require(accounted==434280 and accounted+746312==x["legal"],"all placements accounted")
    print("C052 verified: no completion at any of 1180592 placements")

if __name__=="__main__":
    main()
