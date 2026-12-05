"""Rebuild the (0,26) exterior census and two-sided reachability exclusion."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DOT = HERE.parents[1] / "research" / "dot"

def require(condition, why):
    if not condition:
        raise SystemExit("C034 failed: " + why)

def main():
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    with tempfile.TemporaryDirectory(prefix="haruhi-c034-") as d:
        work=Path(d)
        def run(path,*args):
            subprocess.run(["node",str(path),*args],cwd=work,env=env,check=True,
                           stdout=subprocess.DEVNULL,timeout=150)
        def pinned(name,digest):
            data=(work/name).read_bytes()
            require(hashlib.sha256(data).hexdigest()==digest,name+" output digest")
            return json.loads(data)
        run(DOT/"residual17-w102-315-interior-6-40-collect.cjs",
            str(DOT/"residual17-w102-nine-link-315-even-2-42-capD.txt"),
            "0","26","100000")
        g=pinned("pilot.json","49519f149fcec33880707a1e7ca3d4050ef6c912b54cb66451a79dae5e6a4e7a")
        require(g["pair"]==[0,26] and not g["hit"] and len(g["profiles"])==len(g["details"])==2032
                and g["rightCount"]==8 and g["joinAttempts"]==40320 and g["work"]==77206
                and g["legal"]==40 and g["signatures"]==10,"complete exterior census")
        run(HERE/"reach.cjs","pilot.json")
        r=pinned("reach.json","86541f7bcf630e7964bcbea60b73009b2161d751e81ba5668c2f2f5c959f1160")
        c=r["closed"]
        require(r["pair"]==[0,26] and r["raw"]==r["orbits"]==len(c)==10 and not r["open"]
                and len({t["key"] for t in c})==10 and all(t["count"]==4 and t["R"]==42
                and type(t["missing"]) is int and 0<=t["missing"]<720 for t in c),"complete reachability exclusion")
    print("C034: two-sided reachability excludes all 40 normalized exterior placements")

if __name__=="__main__":
    main()
