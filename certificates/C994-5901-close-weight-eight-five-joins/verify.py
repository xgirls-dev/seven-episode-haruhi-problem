#!/usr/bin/env python3
"""Replay the weight-seven/four-join and weight-eight/five-join exclusions."""
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

here=Path(__file__).resolve().parent
shared=here.parents[1]/"research"/"dot"

def check(ok,msg):
    if not ok: raise SystemExit(msg)

def pin(path,digest):
    check(sha256(path.read_bytes()).hexdigest()==digest,f"hash mismatch: {path.name}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    sha,name=line.split()
    pin(here/name,sha)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")

rows={
    (7,53):["bank 70","3 0 0 1 70 13453 32 0 0","2 1 1 0 70 3066 322 0 0","1 3 0 0 70 289 10 0 0"],
    (7,54):["bank 680","3 0 0 1 680 471019 18220 0 0","2 1 1 0 680 99911 31492 0 0","1 3 0 0 680 7751 1464 0 0"],
    (7,55):["bank 1386","3 0 0 1 1386 893113 23680 0 0","2 1 1 0 1386 190735 46782 0 0","1 3 0 0 1386 17004 2320 0 0"],
    (8,53):["bank 309","4 0 0 1 309 555954 180005 755 0 0","3 1 1 0 309 115837 228951 2073 0 0","2 3 0 0 309 9346 11146 402 0 0"],
    (8,54):["bank 1100","4 0 0 1 1100 2868553 4341129 94470 0 0","3 1 1 0 1100 553301 4334021 148496 20 0","2 3 0 0 1100 48830 218136 18480 0 0"],
}

def incidence(bank):
    profiles=set()
    cycles=set()
    repeated=set()
    maxima=[-1]*9
    with bank.open() as f:
        for line in f:
            d,e,q,r,c,_=line.split()
            d,e,q,r,c=map(int,(d,e,q,r,c))
            if q or e>8:continue
            maxima[e]=max(maxima[e],d)
            if r:
                repeated.add((d,e))
                continue
            profiles.add((d,e))
            if c:cycles.add((d,e))
    check(repeated and max(d for d,e in repeated)==9 and all(e==8 for d,e in repeated),"repeat bound differs")
    check(all(v<=4+6*e for e,v in enumerate(maxima)),"deficit bound differs")

    @lru_cache(None)
    def feasible(n,d,e):
        if d<0 or e<0:return False
        if n==0:return d==0 and e==0
        return any(feasible(n-1,d-a,e-b) for a,b in profiles)
    check(not any(feasible(5,53-d,p) for d,e in cycles for p in range(8-e)),"short-seam cycle resource survivor")

with TemporaryDirectory(prefix="c994-") as tmp:
    p=Path(tmp)
    bank=p/"bank.tsv"
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    for src,name in [(shared/"corridor-blocks.cpp","bank"),(here/"check-paths.cpp","check")]:
        subprocess.run([*cc,src,"-o",p/name],check=True)
    subprocess.run([p/"bank","10",bank],check=True)
    pin(bank,"2c3b13d73d4645cb7587afa4e7bf028c276cd1e5c3560d19ef009020939fd6c9")
    incidence(bank)
    for (w,u),ex in rows.items():
        out=[line.strip() for line in subprocess.check_output([p/"check",bank,str(w),str(u)],text=True).splitlines()]
        check(out==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312",*ex],f"search counts differ: {out}")
        print(w,u,*ex,sep=chr(10),flush=True)
print("C994 verified.")
