"""Rebuild and verify the (6,34) exclusion without an optimizer."""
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
        raise SystemExit("C066 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c066-") as td:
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
        run(wd/"check.cjs",str(bounds),"6","34","185000000")
        x=read("pilot.json","f933cdf946eb607bb9c1145d5d86601e1ed1158712f4106979267c965e4858b2")
        require(x["pair"]==[6,34] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==2307 and x["rightCount"]==15056 and
                x["joinAttempts"]==128298240 and x["work"]==128577185 and
                x["legal"]==571776 and x["signatures"]==49354,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","8cb491d2e8158a99644e4686aaf29cdbb8a23158dec0e16201e64c1b7f0bec55")
        require(r["pair"]==[6,34] and r["raw"]==49354 and r["orbits"]==19048 and
                len(r["closed"])==13912 and len(r["open"])==5136 and
                sum(y["count"] for y in r["closed"])==382496 and
                all(y["R"]==58 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01')
        data=lzma.decompress(b"".join((HERE/n).read_bytes() for n in parts))
        raw=json.loads(data)
        require(set(raw)=={"group","envelope","single","envelopeMembers","adjacent"},"proof shape")
        spec={"groupKeys":[z["key"] for z in raw["group"]],"envelopeMembers":raw["envelopeMembers"]}
        (wd/"spec.json").write_text(json.dumps(spec,separators=(",",":")))
        run(HERE/"rebuild-block.cjs","reach.json","spec.json")
        steps=[("group","compact-group-phase.cjs"),("envelope","envelope.cjs"),("single","compact-phase.cjs")]
        def check(step):
            name,tool=step
            lane=read(name+"-input.json")
            extra=0
            if name=="single":
                adj=raw["adjacent"]
                keys={z["key"] for z in adj}
                new=[z for z in lane if z["key"] in keys]
                require(len(new)==len(adj)==len(keys), "adjacent provenance")
                lane=[z for z in lane if z["key"] not in keys]
                if adj:
                    (wd/"adjacent-input.json").write_text(json.dumps(new,separators=(",",":")))
                    (wd/"adjacent-proofs.json").write_text(json.dumps(adj,separators=(",",":")))
                    run(phase/"compact-phase.cjs","flow","adjacent-input.json")
                    run(HERE/"adjacent-row.cjs","check","flow.json","adjacent-proofs.json","adjacent-results.json")
                    checked=read("adjacent-results.json")
                    extra=sum(z["count"] for z in checked)
                    require(len(checked)==len(adj) and all(z["margin"]>0 for z in checked) and
                            extra==sum(z["count"] for z in new),"adjacent exact")
            (wd/f"lane-{name}.json").write_text(json.dumps(lane,separators=(",",":")))
            proofs=raw[name]
            require(len(proofs)==len(lane) and all(set(z)=={"key","R","W","scale","net","method"} and
                z["method"]=="dual" for z in proofs),"proof format "+name)
            (wd/f"proof-{name}.json").write_text(json.dumps(proofs,separators=(",",":")))
            run(phase/tool,"exact",f"lane-{name}.json",f"proof-{name}.json",f"checked-{name}.json")
            checked=read(f"checked-{name}.json")
            count=sum(z["count"] for z in checked["c"])
            require(not checked["weak"] and not checked["todo"] and len(checked["c"])==len(lane) and
                count==sum(z["count"] for z in lane) and
                all(z["exact"]["value"]>z["exact"]["threshold"] for z in checked["c"]),
                "strict exact inequality "+name)
            return count+extra
        with ThreadPoolExecutor(max_workers=3) as pool:
            accounted=sum(pool.map(check,steps))
        require(accounted==189280 and accounted+382496==x["legal"],"all placements accounted")
    print("C066 verified: no completion at any of 571776 placements")

if __name__=="__main__":
    main()
