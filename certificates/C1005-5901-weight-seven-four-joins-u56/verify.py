#!/usr/bin/env python3
"""Rebuild and replay the scoped W7/D4/U56 exclusion."""
from collections import Counter
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research"/"dot"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
patch=here/"check-paths-u56.patch"
def need(ok,msg):
    if not ok: raise SystemExit(msg)
def pin(path,expected):
    with path.open("rb") as f:
        need(file_digest(f,"sha256").hexdigest()==expected,"hash mismatch: "+str(path))
for path,h in [
    (shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e"),
    (shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c"),
    (source,"da6d1878edbd6a00c36851ebf2dbc9eca689f80e99c46bdeaac9afbaffb8f552"),
    (patch,"f30f41f7c756890d1eafca4c2314b70b702069ece4ff8a39c7dce5774cd62394")]:
    pin(path,h)
prefix=["joins 3 8","joins 4 44","joins 5 296","joins 6 2312"]
control=["bank 1386","3 0 0 1 1386 893113 23680 0 0","2 1 1 0 1386 190735 46782 0 0","1 3 0 0 1386 17004 2320 0 0"]
target=["bank 6371","3 0 0 1 6371 5273898 262487 25 0","2 1 1 0 6371 1064666 391085 53 0","1 3 0 0 6371 95751 20528 9 0"]
with TemporaryDirectory(prefix="c1005-") as tmp:
    p=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",shared]
    changed=p/"check-paths-u56.cpp"
    with patch.open("rb") as f:
        subprocess.run(["patch","-o",changed,source],stdin=f,check=True)
    for src,name in [(shared/"corridor-blocks.cpp","banks"),(changed,"check")]:
        subprocess.run([*cc,src,"-o",p/name],check=True)
    bank=p/"bank11.tsv"
    subprocess.run([p/"banks","11",bank],check=True)
    pin(bank,"c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1")
    # Independently convolve the allowed profiles of the other four blocks.
    profiles=Counter()
    n=0
    with bank.open() as f:
        for line in f:
            n+=1
            d,e,q,r,c,word=line.split()
            d,e,q,r=map(int,(d,e,q,r))
            if d<=56 and e<=11 and q<=4 and r==0: profiles[d,e,q]+=1
    need(n==3641065,"bank count")
    sums={(0,0,0)}
    for _ in range(4):
        sums={(a+d,b+e,c+q) for a,b,c in sums for d,e,q in profiles
              if a+d<=56 and b+e<=11 and c+q<=4}
    kept=[(d,e,q) for d,e,q in profiles if any((56-d,11-e,k) in sums for k in range(5-q))]
    need(len(kept)==138 and sum(profiles[x] for x in kept)==6371,"independent eligible census")
    for u,expected in [(55,control),(56,target)]:
        rows=[x.strip() for x in subprocess.check_output([p/"check",bank,"7",str(u)],text=True).splitlines()]
        need(rows==prefix+expected,f"U{u} exact visit counts differ")
        print("U",u,*rows,sep="\n",flush=True)
print("C1005 verified: U56 excluded in W7/D4.")
