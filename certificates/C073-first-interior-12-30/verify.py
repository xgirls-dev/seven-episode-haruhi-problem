"""Rebuild and verify the (12,30) exclusion without an optimizer."""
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
        raise SystemExit("C073 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c073-") as td:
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
        run(wd/"check.cjs",str(bounds),"12","30","185000000")
        x=read("pilot.json","7083f1a9deebfbbbc02db1f9baa33e0cf759c2f9ae47963f0f692ad7e961317e")
        require(x["pair"]==[12,30] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==914 and x["rightCount"]==960 and
                x["joinAttempts"]==45480960 and x["work"]==45511119 and
                x["legal"]==320 and x["signatures"]==20,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","6c4fe759ff894725fcc3e6155bf61bfc7ec74437e11c2ce2a64012835f07698a")
        require(r["pair"]==[12,30] and r["raw"]==20 and r["orbits"]==10 and
                len(r["closed"])==6 and len(r["open"])==4 and
                sum(y["count"] for y in r["closed"])==192 and
                all(y["R"]==50 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00',)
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
        require(accounted==128 and accounted+192==x["legal"],"all placements accounted")
    print("C073 verified: no completion at any of 320 placements")

if __name__=="__main__":
    main()
