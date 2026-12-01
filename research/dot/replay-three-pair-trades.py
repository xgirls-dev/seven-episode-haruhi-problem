#!/usr/bin/env python3
"""Replay exact complete and fragmented three-pair insertion-line trades."""
import json
import os
from collections import Counter
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile

PIN="05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718"
def canon(w):
    def f(s):return s.translate(str.maketrans(s[:7],"1234567"))
    return min(f(w),f(w[::-1]))
def owns(w):
    return len({w[i:i+7] for i in range(len(w)-6) if len(set(w[i:i+7]))==7})
def summarize(s,mode):
    out=Counter()
    rows=[r.split() for r in s.splitlines() if r.startswith("SCAN ")]
    assert len(rows)==98
    for i,r in enumerate(rows,1):
        assert len(r)==9 and r[:2]==["SCAN",mode] and Path(r[2]).stem.endswith(f"{i:03}")
        n,cost,groups,best,ties,strict=map(int,r[3:])
        assert n>=720 and cost==5905 and groups>0 and best>=5905 and strict==0
        out.update({"groups":groups,"ties":ties,"improvements":strict})
        out[f"best_{best}"]+=1
    return dict(out)
def main():
    if len(sys.argv) not in [4,5]:
        raise SystemExit("usage: replay-three-pair-trades.py CATALOGUE ENGINE CENSUS [MODE]")
    corpus,engine,certificate=map(Path,sys.argv[1:4])
    b=corpus.read_bytes()
    assert sha256(b).hexdigest()==PIN
    words=b.decode("ascii").splitlines()
    known={canon(w) for w in words}
    assert len(words)==len(known)==98 and all(len(w)==5905 and owns(w)==5040 for w in words)
    m=json.loads(certificate.read_text())
    assert m["catalogue_sha256"]==PIN
    env={k:v for k,v in os.environ.items() if not k.startswith("HARUHI_THREE_PAIR_")}
    with tempfile.TemporaryDirectory() as tmp:
        tbl=Path(tmp)
        paths=[]
        for i,w in enumerate(words,1):
            p=tbl/f"7-5905-{i:03}.txt";p.write_text(w+"\n");paths.append(str(p))
        for mode in (sys.argv[4:] or ["fragment","complete"]):
            assert mode in m["scopes"]
            prefix=[str(engine.resolve()),"0","6","5905",mode]
            mini=subprocess.run(prefix+[str(tbl/("mini-"+mode)),paths[0]],check=True,text=True,
                 capture_output=True,env={**env,"HARUHI_THREE_PAIR_CONTROL":"1"})
            assert [s for s in mini.stdout.splitlines() if s.startswith("CONTROL ") ]==m["control"][mode]
            out=tbl/("run-"+mode)
            p=subprocess.run(prefix+[str(out)]+paths,check=True,text=True,capture_output=True,env=env)
            got=summarize(p.stdout,mode)
            assert got==m["scopes"][mode],(got,m["scopes"][mode])
            if (out/"best.txt").exists():
                w=(out/"best.txt").read_text().strip()
                assert len(w)==5905 and owns(w)==5040 and canon(w) in known
            print(mode,json.dumps(got,sort_keys=True),flush=True)
if __name__=="__main__":main()
