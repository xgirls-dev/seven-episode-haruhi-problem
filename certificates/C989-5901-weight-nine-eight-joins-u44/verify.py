#!/usr/bin/env python3
"""Recompute the weight-nine, eight-join deficit-44 exclusion."""
import argparse
from hashlib import sha256
import os
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

args=argparse.ArgumentParser(description=__doc__)
mode=args.add_mutually_exclusive_group()
mode.add_argument("--smoke",action="store_true")
mode.add_argument("--slice",type=int,nargs=2,metavar=("LO","HI"))
opts=args.parse_args()
here=Path(__file__).resolve().parent
root=here.parents[1]
shared=root/"research"/"dot"
prior=root/"certificates"/"C987-5901-weight-nine-eight-joins"
def require(valid,message):
    if not valid:
        raise SystemExit(message)
def pin(file,digest):
    require(sha256(file.read_bytes()).hexdigest()==digest,f"hash mismatch: {file}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    h,name=line.split()
    pin(here/name,h)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(prior/"audit-roots.py","93d437611ab4da56840d85326c44089915f90af42a548c32653c08f457d78477")
counts=[]
for i,line in enumerate((here/"per-root.tsv").read_text().splitlines()):
    j,*n=map(int,line.split())
    require(i==j and len(n)==9 and n[0]==1 and n[-1]==0 and min(n)>=0,"invalid ledger row")
    counts.append(n)
require(len(counts)==1325,"ledger root count differs")
lo,hi=opts.slice or [0,1325]
require(0<=lo<hi<=1325,"invalid root slice")
env={k:v for k,v in os.environ.items() if k not in
     {"D8","NO_ORIENT","VERIFY_RELABEL","FIRST_LOG","FIRST_TYPE","FIRST_LO","FIRST_HI","ROOT_SECONDS"}}
with TemporaryDirectory(prefix="haruhi-c989-") as tmp:
    p=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",str(shared)]
    for f,n in ((shared/"corridor-blocks.cpp","blocks"),(here/"d8-hybrid.cpp","exact")):
        subprocess.run([*cc,str(f),"-o",str(p/n)],check=True)
    control=p/"control.tsv"
    subprocess.run([p/"blocks","4",control],check=True)
    pin(control,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed")
    c=subprocess.run([p/"exact",control,"44","two-t4-bad"],env=dict(env,NO_ORIENT="1",VERIFY_RELABEL="1"),
                     capture_output=True,check=True)
    require(c.stdout.decode().splitlines()[-1]==
            "run 44 4 4 8 5 2 0 visits 100 3412 26427 46852 21673 1232 0 0 survivors 0",
            "literal control differs from C985")
    bank=p/"bank.tsv"
    subprocess.run([p/"blocks","9",bank],check=True)
    pin(bank,"b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e")
    tool=[p/"exact",bank,"44"]
    active=dict(env,D8="1")
    actual=subprocess.check_output(tool+["census-bad"],env=active,text=True).splitlines()
    expected=subprocess.check_output([sys.executable,prior/"audit-roots.py","44",bank],text=True).splitlines()
    require(actual[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 374748","root census 175524 1325"],
            "target census differs")
    roots=actual[5:]
    require(roots==expected[:-1] and actual[4]==expected[-1],"independent root census differs")
    rootfile=p/"roots.tsv"
    rootfile.write_text("\n".join(roots)+"\n")
    orbit=json.loads(subprocess.check_output([sys.executable,here/"audit-orbit.py","1270",rootfile,"--json"],text=True))
    require(orbit["3"]["groups"]==[[0,1],[2,4],[3,5],[6,7]] and orbit["3"]["collisions"]==[6,7]
            and len(orbit["4"]["groups"])==22 and all(len(g)==2 for g in orbit["4"]["groups"]),
            "independent first-join orbit census differs")
    if not opts.smoke:
        r=subprocess.run(tool+["one-t4-bad",str(lo),str(hi)],env=active,capture_output=True,check=True)
        lines=r.stdout.decode().splitlines()
        require(lines[-1].endswith("survivors 0") and not any(line.startswith("path ") for line in lines),
                "unexpected terminal result")
        log=r.stderr.decode().splitlines()
        require(len(log)==2*(hi-lo),"root log length differs")
        prev=[0]*9
        for i in range(lo,hi):
            _,j,k,*_=roots[i].split()
            a,b=log[2*(i-lo):2*(i-lo)+2]
            v=b.split()
            require(j==str(i) and a==f"root-start {i} {k}" and v[:4]==["root-done",str(i),k,"0"],
                    "root traversal differs")
            n=list(map(int,v[4:]))
            require([x-y for x,y in zip(n,prev)]==counts[i],"root counter differs")
            prev=n
        print(lo,hi,lines[-1],flush=True)
print("C989 smoke verified." if opts.smoke else ("C989 verified." if (lo,hi)==(0,1325) else "C989 replay slice verified."))
