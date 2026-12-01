#!/usr/bin/env python3
"""Replay the exact finite block-regrouping scopes against the pinned catalogue."""
from pathlib import Path
from hashlib import sha256
import json
import math
import os
import subprocess
import sys
import tempfile
from collections import Counter
from itertools import product

CATALOGUE="05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718"
FIELDS=["groups","seams","after_position_lower_bound","internal_endpoint_pairs",
        "at_or_below_5905","ties","improvements"]

def canonical(w):
    def forward(x):return x.translate(str.maketrans(x[:7],"1234567"))
    return min(forward(w),forward(w[::-1]))

def check_word(w):
    assert len(w)==5905 and set(w)==set("1234567")
    assert len({w[i:i+7] for i in range(len(w)-6) if len(set(w[i:i+7]))==7})==5040

def summarize(out, width, mode):
    lines=out.splitlines()
    T=width*(width-1)*49
    assert [z for z in lines if z.startswith("ROUTES ")]==[f"ROUTES {width} {mode} 0 {T}"]
    assert [z for z in lines if z.startswith("ROUTE_CONTROL ")]==[f"ROUTE_CONTROL {width} {math.factorial(width)*7**width}"]
    rows=[z.split() for z in lines if z.startswith("SCAN ")]
    assert len(rows)==98
    tot=Counter()
    for i,r in enumerate(rows,1):
        assert len(r)==14 and r[:3]==["SCAN",str(width),mode]
        assert Path(r[3]).stem.endswith(f"{i:03}")
        nb,base,groups,seams,cheap,pairs,affordable,best,tied,strict=map(int,r[4:])
        assert nb>=720 and base==5905 and 0<=cheap<=seams and 0<=affordable<=pairs
        assert strict==0 and tied==affordable
        assert best==(5905 if affordable else -1)
        for k,v in zip(FIELDS,[groups,seams,cheap,pairs,affordable,tied,strict]):tot[k]+=v
    return dict(tot)

def main():
    if len(sys.argv) not in (4,6):
        raise SystemExit("usage: replay-flexible-insertion-lines.py CATALOGUE ENGINE CENSUS [MODE WIDTH]")
    p,engine,manifest=map(Path,sys.argv[1:4])
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==CATALOGUE
    words=raw.decode("ascii").splitlines()
    assert len(words)==len({canonical(w) for w in words})==98
    for w in words:check_word(w)
    known={canonical(w) for w in words}
    expected=json.loads(manifest.read_text())
    assert expected["catalogue_sha256"]==CATALOGUE
    scopes=([tuple(sys.argv[4:])] if len(sys.argv)==6 else product(("fragment","complete"),range(2,7)))
    env={k:v for k,v in os.environ.items() if not k.startswith("HARUHI_FLEX_")}
    env["HARUHI_FLEX_VERIFY_ROUTES"]="1"
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        paths=[]
        for i,w in enumerate(words,1):
            f=d/f"7-5905-{i:03}.txt";f.write_text(w+"\n");paths.append(str(f))
        for mode,width in scopes:
            width=int(width)
            name=f"{mode}-{width}";out=d/name
            r=subprocess.run([str(engine.resolve()),"400",str(width),"5905",mode,str(out),*paths],
                env=env,check=True,text=True,capture_output=True)
            got=summarize(r.stdout,width,mode)
            assert got==expected["scopes"][name],(name,got,expected["scopes"][name])
            if (out/"best.txt").exists():
                w=(out/"best.txt").read_text().strip();check_word(w);assert canonical(w) in known
            assert not list(out.glob("novel-*.txt")),name
            print(name,json.dumps(got,sort_keys=True),flush=True)
if __name__=="__main__":main()
