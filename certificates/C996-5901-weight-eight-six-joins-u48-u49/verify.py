#!/usr/bin/env python3
"""Replay exact root counts for the weight-eight six-join family."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--deficit",type=int,choices=(48, 49))
mode=p.add_mutually_exclusive_group()
mode.add_argument("--slice",nargs=2,type=int,metavar=("LO","HI"))
mode.add_argument("--smoke",action="store_true")
a=p.parse_args()
if a.slice and a.deficit is None:p.error("--slice requires --deficit")
here=Path(__file__).resolve().parent
shared=here.parents[1]/"research"/"dot"

def need(valid,message):
    if not valid:raise SystemExit(message)

def pin(path,h):
    need(sha256(path.read_bytes()).hexdigest()==h,f"hash mismatch: {path.name}")

for row in (here/"SHA256SUMS").read_text().splitlines():
    h,n=row.split()
    pin(here/n,h)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
hashes={
 47:"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a",
 48:"eff58db0b4dda54fb2caf5602e6c944df8ca37290be4ae5482c2636ba9183c1e",
 49:"b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e",
}
EXPECTED_DEFICITS=(48, 49)
expected={
 48:["bank 115683","root census 4792 302"],
 49:["bank 374756","root census 14857 545"],
}
controls={
 "one-t5":"run 47 7 7 7 5 0 1 visits 945 424160 1297334 747050 19084 0 0 survivors 0",
 "two-t4":"run 47 7 7 7 4 2 0 visits 945 40282 392360 400250 17290 0 0 survivors 0",
}
env={k:v for k,v in os.environ.items() if k not in
 {"ROOT_SECONDS","ROOT_ONLY","NO_ORIENT","VERIFY_RELABEL","FIRST_LOG","FIRST_TYPE","FIRST_LO","FIRST_HI"}}
with TemporaryDirectory(prefix="c996-") as tmp:
    d=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    for f,n in ((shared/"corridor-blocks.cpp","banks"),(here/"w8d6-budget.cpp","exact")):
        subprocess.run([*cc,f,"-o",d/n],check=True)
    def bank_for(u):
        b=d/f"{u}.tsv"
        subprocess.run([d/"banks",str(u-40),b],check=True)
        pin(b,hashes[u])
        return b
    control=bank_for(47)
    for m,ex in controls.items():
        got=subprocess.run([d/"exact",control,"47",m+"-bad"],env=dict(env,NO_ORIENT="1"),
                           text=True,check=True,capture_output=True)
        need(got.stdout.splitlines()[-1]==ex,"literal C995 control differs")
    for u in ((a.deficit,) if a.deficit else EXPECTED_DEFICITS):
        b=bank_for(u)
        cmd=[d/"exact",b,str(u)]
        out=subprocess.check_output([*cmd,"census-bad"],env=env,text=True).splitlines()
        independent=subprocess.check_output([sys.executable,here/"audit-w8d6-roots.py",str(u),b],text=True).splitlines()
        need(out[:5]==["bridges 3 8","bridges 4 44","bridges 5 296",*expected[u]],"root summary differs")
        need(out[5:]==independent[:-1] and out[4]==independent[-1],"ordered root census differs")
        roots=out[5:]
        lo,hi=a.slice or (0,len(roots))
        need(0<=lo<hi<=len(roots),"invalid root slice")
        for m in controls:
            table=[]
            for i,line in enumerate((here/f"u{u}-{m}.tsv").read_text().splitlines()):
                j,*counts=map(int,line.split())
                need(i==j and len(counts)==7 and counts[0]==1 and counts[-1]==0 and min(counts)>=0,"bad ledger row")
                table.append(counts)
            need(len(table)==len(roots),"ledger length differs")
            if a.smoke:continue
            result=subprocess.run([*cmd,m+"-bad",str(lo),str(hi)],env=env,
                                  text=True,check=True,capture_output=True)
            printed=result.stdout.splitlines()
            need(printed[-1].endswith("survivors 0") and not any(s.startswith("path ") for s in printed),
                 "unexpected terminal path")
            log=result.stderr.splitlines()
            need(len(log)==2*(hi-lo),"incomplete root trace")
            old=[0]*7
            for i in range(lo,hi):
                bi=roots[i].split()[2]
                start,finish=log[2*(i-lo):2*(i-lo)+2]
                w=finish.split()
                need(start==f"root-start {i} {bi}" and w[:4]==["root-done",str(i),bi,"0"],"root traversal differs")
                now=list(map(int,w[4:]))
                need(len(now)==7 and [v-p for p,v in zip(old,now)]==table[i],"visit counter differs")
                old=now
            print(u,m,lo,hi,printed[-1],flush=True)
print("C996 verification passed.")
