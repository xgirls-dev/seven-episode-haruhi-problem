"""Rebuild and verify the (6,38) exclusion without an optimizer."""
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
        raise SystemExit("C059 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    phase=HERE
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c059-") as td:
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
        run(wd/"check.cjs",str(bounds),"6","38","475000000")
        x=read("pilot.json","813082bbe06402686c4100cf357b1fc6f550196e0e309d37b7e6b5326dbfc7a9")
        require(x["pair"]==[6,38] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==255 and x["rightCount"]==7872 and
                x["joinAttempts"]==69027840 and x["work"]==69088684 and
                x["legal"]==1175808 and x["signatures"]==57374,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","9cb08b832dc0604ea614e245f1af8e5a3b408f8030757e5b3cbd5a06c7796266")
        require(r["pair"]==[6,38] and r["raw"]==57374 and r["orbits"]==16042 and
                len(r["closed"])==12459 and len(r["open"])==3583 and
                sum(y["count"] for y in r["closed"])==847552 and
                all(y["R"]==66 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00',)
        data=lzma.decompress(b"".join((HERE/n).read_bytes() for n in parts))
        raw=json.loads(data)
        require(set(raw)=={"group","envelope","single","envelopeMembers","adjacent"},"proof shape")
        spec={"groupKeys":[z["key"] for z in raw["group"]],"envelopeMembers":raw["envelopeMembers"]}
        (wd/"spec.json").write_text(json.dumps(spec,separators=(",",":")))
        run(HERE/"rebuild-block.cjs","reach.json","spec.json")
        lanes = [("group","compact-group-phase.cjs"),("envelope","envelope.cjs"),
                 ("single","compact-phase.cjs")]
        adj = raw["adjacent"]
        keys = {z["key"] for z in adj}
        tasks = []
        checked_adj = 0
        for name,tool in lanes:
            lane = read(name+"-input.json")
            if name == "single":
                new = [z for z in lane if z["key"] in keys]
                require(len(new)==len(adj)==len(keys), "adjacent provenance")
                lane = [z for z in lane if z["key"] not in keys]
                if adj:
                    (wd/"adjacent-input.json").write_text(json.dumps(new,separators=(",",":")))
                    (wd/"adjacent-proofs.json").write_text(json.dumps(adj,separators=(",",":")))
                    run(phase/"compact-phase.cjs","flow","adjacent-input.json")
                    run(HERE/"adjacent-row.cjs","check","flow.json","adjacent-proofs.json","adjacent-results.json")
                    checked = read("adjacent-results.json")
                    checked_adj = sum(z["count"] for z in checked)
                    require(len(checked)==len(adj) and all(z["margin"]>0 for z in checked) and
                            checked_adj==sum(z["count"] for z in new), "adjacent exact")
            proofs=raw[name]
            require(len(proofs)==len(lane) and all(set(z)=={"key","R","W","scale","net","method"} and
                z["method"]=="dual" for z in proofs), "proof format "+name)
            bykey={x["key"]:x for x in proofs}
            require(len(bykey)==len(lane) and set(bykey)=={x["key"] for x in lane}, "proof keys "+name)
            for start in range(0,len(lane),400):
                chunk=lane[start:start+400]
                task=f"{name}-{start:05d}"
                (wd/f"lane-{task}.json").write_text(json.dumps(chunk,separators=(",",":")))
                (wd/f"proof-{task}.json").write_text(json.dumps([bykey[x["key"]] for x in chunk],separators=(",",":")))
                tasks.append((task,tool,len(chunk),sum(x["count"] for x in chunk)))
        def check(step):
            name,tool,length,wanted=step
            run(phase/tool,"exact",f"lane-{name}.json",f"proof-{name}.json",f"checked-{name}.json")
            checked=read(f"checked-{name}.json")
            count=sum(z["count"] for z in checked["c"])
            require(not checked["weak"] and not checked["todo"] and len(checked["c"])==length and
                count==wanted and all(z["exact"]["value"]>z["exact"]["threshold"] for z in checked["c"]),
                "strict exact inequality "+name)
            return count
        cap = min(8, os.cpu_count() or 1)
        with ThreadPoolExecutor(max_workers=cap) as pool:
            accounted = checked_adj + sum(pool.map(check,tasks))
        require(accounted==328256 and accounted+847552==x["legal"],"all placements accounted")
    print("C059 verified: no completion at any of 1175808 placements")

if __name__=="__main__":
    main()


