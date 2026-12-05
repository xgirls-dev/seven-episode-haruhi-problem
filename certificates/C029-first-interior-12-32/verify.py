"""Rebuild all exterior placements and check the exact integer phase exclusions."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DOT = HERE.parents[1] / "research" / "dot"

def require(condition, message):
    if not condition:
        raise SystemExit(f"C029 failed: {message}")

def pinned(work, file, digest):
    b=(work/file).read_bytes()
    require(hashlib.sha256(b).hexdigest()==digest, f"{file} digest")
    return json.loads(b)

def main():
    env = os.environ.copy()
    env.pop("RIGHT_ONLY", None)
    with gzip.open(HERE/"proof.json.gz","rb") as f:
        proof=json.load(f)
    with tempfile.TemporaryDirectory(prefix="haruhi-c029-") as tmp:
        work=Path(tmp)
        def run(path,*args):
            subprocess.run(["node",str(path),*args],cwd=work,env=env,check=True,
                           stdout=subprocess.DEVNULL,timeout=180)
        def put(name,x):
            (work/name).write_text(json.dumps(x,separators=(",",":")))
        run(DOT/"residual17-w102-315-interior-6-40-collect.cjs",
            str(DOT/"residual17-w102-nine-link-315-even-2-42-capD.txt"),
            "12","32","25000000")
        p=pinned(work,"pilot.json","b66e3364059b68b48fc946effab7d370b85393a3663b7c309d205e75553ad657")
        require(p["hit"] is False and len(p["profiles"])==len(p["details"])==255 and
                p["rightCount"]==512 and p["joinAttempts"]==22901760 and p["legal"]==5760,"exterior census")
        run(HERE/"reach.cjs","pilot.json")
        q=pinned(work,"reach.json","af1406a5b33639a5664e76d62e1ca5fb6816715496e5f4c579b45e55e00f12f1")
        c,o=q["closed"],q["open"]
        require((len(c),len(o))==(22,68) and all(t["count"]==64 and t["R"]==54 for t in c+o)
                and len({t["key"] for t in c+o})==90,"orbit partition")
        require(len(proof)==len(o) and {t["key"] for t in proof}=={t["key"] for t in o},
                "incomplete phase proof")
        require(all(set(t)=={"key","R","W","scale","s","t","method"} and t["R"]==54 and
                    t["method"]=="dual" for t in proof),"proof shape")
        put("input.json",o)
        put("compact.json",proof)
        run(HERE/"phase.cjs","flow","input.json")
        run(DOT/"residual17-w102-315-interior-6-40-restore.cjs",
            "flow.json","compact.json","restored.json")
        run(HERE/"phase.cjs","replay","input.json","restored.json","checked.json")
        r=json.loads((work/"checked.json").read_bytes())
        require(not r["weak"] and not r["todo"] and len(r["c"])==68 and
                {t["key"] for t in r["c"]}=={t["key"] for t in o},"incomplete exact replay")
        margin=min(t["exact"]["value"]-t["exact"]["threshold"] for t in r["c"])
        require(margin>0,"nonpositive exact margin")
        print(f"C029: all {64*(len(c)+len(o)):,} exterior placements excluded; min exact margin {margin}")

if __name__=="__main__":
    main()
