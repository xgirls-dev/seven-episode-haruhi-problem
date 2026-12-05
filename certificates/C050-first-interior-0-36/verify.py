"""Rebuild and verify the (0,36) exclusion without an optimizer."""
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
        raise SystemExit("C050 failed: " + what)

def main():
    require(hashlib.sha256(COLLECT.read_bytes()).hexdigest() ==
        "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd", "collector")
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c050-") as td:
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
        run(wd/"check.cjs",str(bounds),"0","36","325000000")
        x=read("pilot.json","46c0dd95dad20f73803320b6aeba49cdc0311b81da71def123635a6e65b9f65b")
        require(x["pair"]==[0,36] and x["hit"] is False and
                len(x["profiles"])==len(x["details"])==7040 and x["rightCount"]==28328 and
                x["joinAttempts"]==142773120 and x["work"]==143190441 and
                x["legal"]==1587376 and x["signatures"]==174564,"uncapped exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=read("reach.json","5d0c6adfed62c92e5dd9f086c0ccd1ca814083223e26b8ee938a88f157a9b2ca")
        require(r["pair"]==[0,36] and r["raw"]==174564 and r["orbits"]==78038 and
                len(r["closed"])==39428 and len(r["open"])==38610 and
                sum(y["count"] for y in r["closed"])==587980 and
                all(y["R"]==62 and type(y["missing"]) is int and 0<=y["missing"]<720
                    for y in r["closed"]), "two-sided reachability")
        parts=('proof.json.xz.part00', 'proof.json.xz.part01', 'proof.json.xz.part02', 'proof.json.xz.part03', 'proof.json.xz.part04', 'proof.json.xz.part05', 'proof.json.xz.part06', 'proof.json.xz.part07')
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
            run(HERE/tool,"exact",f"{name}-input.json",f"proof-{name}.json",f"checked-{name}.json")
            checked=read(f"checked-{name}.json")
            count=sum(z["count"] for z in checked["c"])
            require(not checked["weak"] and not checked["todo"] and len(checked["c"])==len(lane) and
                count==sum(z["count"] for z in lane) and
                all(z["exact"]["value"]>z["exact"]["threshold"] for z in checked["c"]),
                "strict exact inequality "+name)
            return count
        with ThreadPoolExecutor(max_workers=3) as pool:
            accounted=sum(pool.map(check,steps))
        require(accounted==999396 and accounted+587980==x["legal"],"all placements accounted")
    print("C050 verified: no completion at any of 1587376 placements")

if __name__=="__main__":
    main()
