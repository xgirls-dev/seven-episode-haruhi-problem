#!/usr/bin/env python3
"""Replay U54 for the 5,901-play weight-eight, six-join branch.

Recompute the scoped exclusion using a fresh census and exact whole-root
replays, comparing each root against the completed U54 ledger. Python 3.11+,
a C++20 compiler, patch, and substantial disk and RAM are needed. Use --bank with a checksum-matched filtered bank
to avoid regenerating it. Avoid concurrent large bank replays.
"""
import argparse
from hashlib import file_digest, sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--bank",type=Path,help="use an existing checksum-matched filtered U54 bank")
p.add_argument("--pattern",choices=("one-t5","two-t4"),help="select one join multiset")
mode=p.add_mutually_exclusive_group()
mode.add_argument("--slice",nargs=2,type=int,metavar=("LO","HI"))
mode.add_argument("--smoke",action="store_true")
a=p.parse_args()

here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research"/"dot"
cores=repo/"certificates"/"C999-5901-weight-eight-six-joins-u52"
continuation=repo/"continuation"
audit=continuation/"audit-weight-eight-six-joins-roots.py"
ledger=continuation/"weight-eight-six-joins-u54-replayed-roots.tsv"
frontier=continuation/"weight-eight-six-joins-u54-frontier.tsv"

def need(valid,message):
    if not valid:raise SystemExit(message)

def pin(path,h):
    with path.open("rb") as f:
        need(file_digest(f,"sha256").hexdigest()==h,f"hash mismatch: {path.name}")

pin(cores/"w8d6-budget.cpp","879719b0e6837afc5a587b32d80f773e3581ed8817f33c948471a1e3aacdecf0")
pin(audit,"bd12b8b55afa7cb29804ff347172434052bb7de5005bf09d84d349e52953e844")
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(continuation/"corridor-blocks-filtered.cpp","0a58c6371463ce51937d443bb31a49d866a7e44ce4b180d43aa853ac06ebab14")
pin(continuation/"w8d6-bank-memory.patch","fba648995dff4ef9eba280ead99b048025c5ba770eb3ef71101b3f51ad361aae")
pin(ledger,"41fcc9bf99c6e90320cf0428aa18b894f5970977b4b8fea49aa964fc7a79f277")
pin(frontier,"231c8b903df6547e996d7ec95360aef2d4a5a96d4c1d0420d7fce8c673c11f0a")
BANK_SHA="4147ce84d38ff9e0745a7399bde1969117f195b3be1eeeb66a6f73ed8dbdf03e"
CENSUS_SHA="7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189"
patterns={"one-t5":(5,0,1),"two-t4":(4,2,0)}
env={k:v for k,v in os.environ.items() if k not in {
    "ROOT_SECONDS","ROOT_ONLY","NO_ORIENT","VERIFY_RELABEL","FIRST_LOG",
    "FIRST_TYPE","FIRST_LO","FIRST_HI","SECOND_LO","SECOND_HI",
    "FIRST_SERIES","FIRST_SERIES_SECONDS","SECOND_SERIES","THIRD_LO","THIRD_HI","THIRD_SERIES"}}
with TemporaryDirectory(prefix="u54-") as tmp:
    d=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",str(shared)]
    src=d/"exact.cpp"
    subprocess.run(["patch","-o",str(src),str(cores/"w8d6-budget.cpp"),str(continuation/"w8d6-bank-memory.patch")],check=True)
    for f,n in ((shared/"corridor-blocks.cpp","banks"),(continuation/"corridor-blocks-filtered.cpp","filtered"),(src,"exact")):
        subprocess.run([*cc,f,"-o",d/n],check=True)
    control=d/"control.tsv"
    subprocess.run([d/"banks","7",control],check=True)
    pin(control,"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a")
    for m,expected in {
        "one-t5":"run 47 7 7 7 5 0 1 visits 945 424160 1297334 747050 19084 0 0 survivors 0",
        "two-t4":"run 47 7 7 7 4 2 0 visits 945 40282 392360 400250 17290 0 0 survivors 0",
    }.items():
        got=subprocess.run([d/"exact",control,"47",m+"-bad"],
            env=dict(env,NO_ORIENT="1"),text=True,capture_output=True,check=True).stdout.splitlines()
        need(got[-1]==expected,"C995 control differs: "+m)
    b=a.bank
    if b is None:
        b=d/"filtered.tsv"
        subprocess.run([d/"filtered","14",b,"0","54"],check=True)
    pin(b,BANK_SHA)
    cmd=[d/"exact",b,"54"]
    census=subprocess.check_output([*cmd,"census-bad"],env=env)
    need(sha256(census).hexdigest()==CENSUS_SHA,"pinned census differs")
    lines=census.decode().splitlines()
    independent=subprocess.check_output([sys.executable,audit,"54",b],
                                        env=env,text=True).splitlines()
    need(lines[:5]==["bridges 3 8","bridges 4 44","bridges 5 296",
                      "bank 20671735","root census 1619569 6511"],"root summary differs")
    roots=lines[5:]
    need(len(roots)==6511 and roots==independent[:-1] and lines[4]==independent[-1],
         "ordered root census differs")
    table={}
    rows=ledger.read_text().splitlines()
    need(rows[0]=="pattern\tstart_ordinal\tbank_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6\tdepth_7","wrong ledger header")
    for row in rows[1:]:
        m,i,off,*v=row.split("\t")
        i=int(i); v=list(map(int,v))
        need(m in patterns and 0<=i<len(roots) and off==roots[i].split()[2] and (m,i) not in table and len(v)==7 and v[0]==1 and v[-1]==0 and min(v)>=0,"bad ledger row")
        table[m,i]=v
    need(len(table)==2*len(roots),"incomplete ledger")
    expected_sums={
        "two-t4":[6511,61605324,1776932131,5749101132,708835352,1669187,0],
        "one-t5":[6511,466087600,4327590259,8709926455,856526042,1984586,0],
    }
    for m,expected in expected_sums.items():
        need([sum(table[m,i][j] for i in range(len(roots))) for j in range(7)]==expected,"ledger sum mismatch: "+m)
    print("Full U54 ledger reconciled with both ordered censuses; this is a ledger audit.",flush=True)
    need(frontier.read_text().splitlines()==["pattern\tstart_ordinal\tfirst_word_bank_offset\tfirst_block_spelling"],"nonempty frontier")
    lo,hi=a.slice or (0,len(roots))
    need(0<=lo<hi<=len(roots),"invalid root slice")
    if not a.smoke:
        for m,counts in patterns.items():
            if a.pattern and m!=a.pattern:continue
            result=subprocess.run([*cmd,m+"-bad",str(lo),str(hi)],env=env,
                                  text=True,check=True,capture_output=True)
            trace=result.stderr.splitlines()
            need(len(trace)==2*(hi-lo),"incomplete root trace")
            old=[0]*7
            for i in range(lo,hi):
                bi=roots[i].split()[2]
                start,finish=trace[2*(i-lo):2*(i-lo)+2]
                w=finish.split()
                need(start==f"root-start {i} {bi}" and w[:4]==["root-done",str(i),bi,"0"],
                     f"unexpected root or terminal at {m} {i}")
                now=list(map(int,w[4:]))
                need(len(now)==7 and now[0]==i-lo+1 and now[-1]==0
                     and all(x>=y for x,y in zip(now,old)),f"invalid visit count at {m} {i}")
                need([x-y for x,y in zip(now,old)]==table[m,i],f"visit vector mismatch at {m} {i}")
                old=now
            expected=" ".join(map(str,["run",54,14,0,7,*counts,"visits",*old,"survivors",0]))
            out=result.stdout.splitlines()
            need(out and out[-1]==expected and not any(s.startswith("path ") for s in out),
                 "terminal path or final visit summary mismatch: "+m)
            print(m,lo,hi,expected,flush=True)
print("U54 census and controls passed." if a.smoke else
      f"U54 exact replay passed for roots [{lo},{hi}): {a.pattern or 'both patterns'}.")
