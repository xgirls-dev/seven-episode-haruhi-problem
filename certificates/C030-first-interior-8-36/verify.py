"""Recompute the (8,36) geometry and stream every exact middle-chain exclusion."""
from collections import Counter
import gzip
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
        raise SystemExit("C030 failed: " + why)

def main():
    env = os.environ.copy()
    env.pop("RIGHT_ONLY", None)
    with gzip.open(HERE/"proof.json.gz","rb") as f:
        proof=json.load(f)
    with tempfile.TemporaryDirectory(prefix="haruhi-C030-") as directory:
        work=Path(directory)
        def run(path,*args):
            subprocess.run(["node",str(path),*args],cwd=work,env=env,check=True,
                           stdout=subprocess.DEVNULL,timeout=180)
        def pinned(name,digest):
            data=(work/name).read_bytes()
            require(hashlib.sha256(data).hexdigest()==digest,name+" output digest")
            return json.loads(data)
        def put(name,x):
            (work/name).write_text(json.dumps(x,separators=(",",":")))
        run(DOT/"residual17-w102-315-interior-6-40-collect.cjs",
            str(DOT/"residual17-w102-nine-link-315-even-2-42-capD.txt"),
            "8","36","45000000")
        g=pinned("pilot.json","764e10faade678e5b093325ba1df4e1630bdc96536046717ca80d20f57ec3f0b")
        require(g["pair"]==[8,36] and g["hit"] is False and len(g["profiles"])==len(g["details"])==255 and
                g["rightCount"]==2304 and g["joinAttempts"]==40965120 and g["legal"]==331264,
                "geometry census")
        run(HERE/"reach.cjs","pilot.json")
        q=pinned("reach.json","1974d96ea70fdc4f8e92716c40822bb4ff793088256c49c7a6381c0712ab0927")
        c,o=q["closed"],q["open"]
        require((len(c),len(o),len({t["key"] for t in c+o}))==(2235,1131,3366)
                and all(t["R"]==62 for t in c+o)
                and Counter(t["count"] for t in c)=={64:1066,128:1169}
                and Counter(t["count"] for t in o)=={64:490,128:641},"orbit partition")
        weights={t["key"]:t for t in proof}
        require(len(proof)==len(weights)==1131 and weights.keys()=={t["key"] for t in o},
                "missing or duplicate phase proofs")
        require(all(t.keys()=={"key","R","W","scale","s","t","method"} and t["R"]==62 and
                    t["method"]=="dual" for t in proof),"compact proof schema")
        seen=set()
        margins=[]
        for i in range(0,len(o),16):
            states=o[i:i+16]
            keys={t["key"] for t in states}
            put("input.json",states)
            put("compact.json",[weights[t["key"]] for t in states])
            run(HERE/"phase.cjs","flow","input.json")
            run(DOT/"residual17-w102-315-interior-6-40-restore.cjs",
                "flow.json","compact.json","restored.json")
            run(HERE/"phase.cjs","replay","input.json","restored.json","checked.json")
            result=json.loads((work/"checked.json").read_bytes())
            require(not result["weak"] and not result["todo"] and len(result["c"])==len(keys) and
                    {t["key"] for t in result["c"]}==keys and not seen&keys,"incomplete exact replay")
            for t in result["c"]:
                e=t["exact"]
                require(e["threshold"]==t["scale"]*62 and e["value"]>e["threshold"],"strict positive exact bound")
                margins.append(e["value"]-e["threshold"])
            seen.update(keys)
        require(seen==weights.keys(),"incomplete final coverage")
        total=sum(t["count"] for t in c+o)
        require(total==331264,"final multiplicity")
        print(f"C030: all {total:,} exterior placements excluded; min exact margin {min(margins)}")

if __name__=="__main__":
    main()
