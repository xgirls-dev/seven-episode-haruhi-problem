#!/usr/bin/env python3
"""Rebuild the block bank and replay the weight-seven/eight cost test."""
from hashlib import sha256
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

here=Path(__file__).resolve().parent
shared=here.parents[1]/"research"/"dot"

def check(ok, msg):
    if not ok:
        raise SystemExit(msg)

def pin(path, digest):
    check(sha256(path.read_bytes()).hexdigest()==digest, f"hash mismatch: {path.name}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    sha, name=line.split()
    pin(here/name,sha)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
cap=10
with TemporaryDirectory(prefix="c991-") as tmp:
    bank=Path(tmp)/"bank.tsv"
    exe=Path(tmp)/"blocks"
    subprocess.run([os.environ.get("CXX","c++"),"-std=c++20","-O3",str(shared/"corridor-blocks.cpp"),"-o",exe],check=True)
    subprocess.run([exe,str(cap),bank],check=True)
    pin(bank,"2c3b13d73d4645cb7587afa4e7bf028c276cd1e5c3560d19ef009020939fd6c9")
    with bank.open() as f:
        profiles={tuple(map(int,line.split()[:3])) for line in f}
    check(subprocess.check_output([sys.executable,here/"check-w7-u60.py",bank],text=True)==
          "3 4 6 6 247 0 0\n3 5 5 6 41 0 0\n4 4 5 6 45 0 0\n",
          "weight-seven U60 search differs")
check(len(profiles)==654,"block profile census differs")

# Reachability is an overestimate: spelling overlap and closure are not imposed.
reach=[{(0,0,0)}]
for _ in range(11):
    reach.append({
        (d+x,e+y,q+z)
        for d,e,q in reach[-1] for x,y,z in profiles
        if d+x<=60 and e+y<=cap and q+z<=18
    })

def exact(n,u,e,q):
    return 0<=e<=cap and q>=0 and any((u,e,k) in reach[n] for k in range(q+1))

def at_most(n,u,e,q):
    return any(exact(n,u,h,q) for h in range(e+1))

def possible(w,D,u,e):
    n=D+1
    q=102-u-6*w
    if exact(n,u,e,q):
        return True
    for S in range(1,q//7+1):
        # L, A, P: nonordinary cycles opened at a long join, opened at
        # a short seam, or left as O/q-only. Others are ordinary rings.
        for L,A,P in product(range(S+1),repeat=3):
            if L>D or L+A+P>S:
                continue
            spare=e-6*L-A-6*P
            if spare<0:
                continue
            for d in (range(spare//2+1) if P else (0,)):
                if at_most(n+A,u-d,spare-2*d,q-7*S):
                    return True
    return False

out=["weight\tjoins\texcluded\tretained\tuntested"]
for w in (7,8):
    for D in range((w+3)//4,w+1):
        excluded,retained,untested=[],[],[]
        for u in range(42,103-6*w):
            e=u-30-5*(w-D)
            if e>cap:untested.append(u)
            elif e<0 or not possible(w,D,u,e):excluded.append(u)
            else:retained.append(u)
        out.append("\t".join([str(w),str(D),*(",".join(map(str,x)) for x in (excluded,retained,untested))]))
result="\n".join(out)+"\n"
check(result==(here/"cases.tsv").read_text(),"budget results differ")
print(result,end="")
print("C991 verified.")
