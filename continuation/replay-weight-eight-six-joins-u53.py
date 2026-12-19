#!/usr/bin/env python3
"""Replay U53 for the 5,901-play weight-eight, six-join branch.

This is a continuation tool, not a claim that a full run has finished.
Python 3.11+, a C++20 compiler, awk, and about 3.4 GB of bank scratch
disk are needed. Use --bank with a checksum-matched filtered bank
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
p.add_argument("--bank",type=Path,help="use an existing checksum-matched filtered U53 bank")
p.add_argument("--pattern",choices=("one-t5","two-t4"),help="select one join multiset")
mode=p.add_mutually_exclusive_group()
mode.add_argument("--slice",nargs=2,type=int,metavar=("LO","HI"))
mode.add_argument("--smoke",action="store_true")
a=p.parse_args()

here=Path(__file__).resolve().parent
shared=here.parent/"research"/"dot"
cores=here.parent/"certificates"/"C999-5901-weight-eight-six-joins-u52"
audit=here/"audit-weight-eight-six-joins-roots.py"

def need(valid,message):
    if not valid:raise SystemExit(message)

def pin(path,h):
    with path.open("rb") as f:
        need(file_digest(f,"sha256").hexdigest()==h,f"hash mismatch: {path.name}")

pin(cores/"w8d6-budget.cpp","879719b0e6837afc5a587b32d80f773e3581ed8817f33c948471a1e3aacdecf0")
pin(audit,"bd12b8b55afa7cb29804ff347172434052bb7de5005bf09d84d349e52953e844")
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
BANK_SHA="136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16"
CENSUS_SHA="6db62f3f8cd4c7a17aea51710ed5e3497b8aaaa8a68db0c985959d26807d6836"
patterns={"one-t5":(5,0,1),"two-t4":(4,2,0)}
env={k:v for k,v in os.environ.items() if k not in {
    "ROOT_SECONDS","ROOT_ONLY","NO_ORIENT","VERIFY_RELABEL","FIRST_LOG",
    "FIRST_TYPE","FIRST_LO","FIRST_HI","SECOND_LO","SECOND_HI"}}
with TemporaryDirectory(prefix="u53-") as tmp:
    d=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",str(shared)]
    for f,n in ((shared/"corridor-blocks.cpp","banks"),(cores/"w8d6-budget.cpp","exact")):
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
        raw=d/"raw.tsv"
        b=d/"filtered.tsv"
        subprocess.run([d/"banks","13",raw],check=True)
        with b.open("wb") as output:
            subprocess.run(["awk","$1<=53 && $2<=13 && $3<=1 && $4==0",raw],
                           stdout=output,check=True)
        raw.unlink()
    pin(b,BANK_SHA)
    cmd=[d/"exact",b,"53"]
    census=subprocess.check_output([*cmd,"census-bad"],env=env)
    need(sha256(census).hexdigest()==CENSUS_SHA,"pinned census differs")
    lines=census.decode().splitlines()
    independent=subprocess.check_output([sys.executable,audit,"53",b],
                                        env=env,text=True).splitlines()
    need(lines[:5]==["bridges 3 8","bridges 4 44","bridges 5 296",
                      "bank 20334270","root census 1196232 5885"],"root summary differs")
    roots=lines[5:]
    need(len(roots)==5885 and roots==independent[:-1] and lines[4]==independent[-1],
         "ordered root census differs")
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
                old=now
            expected=" ".join(map(str,["run",53,13,1,7,*counts,"visits",*old,"survivors",0]))
            out=result.stdout.splitlines()
            need(out and out[-1]==expected and not any(s.startswith("path ") for s in out),
                 "terminal path or final visit summary mismatch: "+m)
            print(m,lo,hi,expected,flush=True)
print("U53 census and controls passed." if a.smoke else
      f"U53 exact replay passed for roots [{lo},{hi}): {a.pattern or 'both patterns'}.")

