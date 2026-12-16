#!/usr/bin/env python3
"""Replay the four deficit exclusions at weight eight and six joins."""
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

here=Path(__file__).resolve().parent
shared=here.parents[1]/"research"/"dot"

def check(ok,msg):
    if not ok:raise SystemExit(msg)

def pin(path,digest):
    check(sha256(path.read_bytes()).hexdigest()==digest,f"hash mismatch: {path.name}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    sha,name=line.split()
    pin(here/name,sha)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")

rows={
 (44,0):["bank 50","5 0 1 0 50 17266 22795 8155 142 0 0","4 2 0 0 50 996 4770 3468 163 0 0"],
 (44,1):["bank 10","5 0 1 0 10 1141 372 56 0 0 0","4 2 0 0 10 41 81 74 0 0 0"],
 (45,0):["bank 43","5 0 1 0 43 8033 3991 722 10 0 0","4 2 0 0 43 563 1390 792 22 0 0"],
 (46,0):["bank 482","5 0 1 0 482 187201 640379 570435 30413 0 0","4 2 0 0 482 15959 176413 273083 18965 0 0"],
 (46,1):["bank 100","5 0 1 0 100 47866 108974 51976 1030 0 0","4 2 0 0 100 3456 25737 22644 755 0 0"],
 (47,0):["bank 945","5 0 1 0 945 424160 1297334 747050 19084 0 0","4 2 0 0 945 40282 392360 400250 17290 0 0"],
 (47,1):["bank 178","5 0 1 0 178 63529 93707 20287 128 0 0","4 2 0 0 178 5230 24976 13555 320 0 0"],
}

def incidence(bank):
    profiles=set()
    closed=[]
    maxima=[-1]*8
    with bank.open() as f:
        for line in f:
            d,e,q,r,c,w=line.split()
            d,e,q,r,c=map(int,(d,e,q,r,c))
            check(r==0,"internally repeating block")
            profiles.add((d,e,q))
            maxima[e]=max(maxima[e],d)
            if c:closed.append((d,e,q,c,w))
    check(maxima==[4,10,14,16,16,20,22,26],"deficit maxima differ")

    @lru_cache(None)
    def feasible(n,d,e,q):
        if min(d,e,q)<0:return False
        if n==0:return d==e==0
        return any(feasible(n-1,d-a,e-b,q-c) for a,b,c in profiles)
    for U in range(44,48):
        survivors=[(d,e,q,c,w) for d,e,q,c,w in closed
                   if feasible(7,U-d,U-41-e,47-U-q)]
        expected=[] if U==45 else [(0,0,0,1,"5A5A5A5A5")]
        check(survivors==expected,f"short-seam cycle profiles differ at {U}: {survivors}")

with TemporaryDirectory(prefix="c995-") as tmp:
    p=Path(tmp)
    bank=p/"bank.tsv"
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    for src,name in [(shared/"corridor-blocks.cpp","bank"),(here/"check-paths.cpp","check")]:
        subprocess.run([*cc,src,"-o",p/name],check=True)
    subprocess.run([p/"bank","7",bank],check=True)
    pin(bank,"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a")
    incidence(bank)
    for (u,S),ex in rows.items():
        out=[line.strip() for line in subprocess.check_output([p/"check",bank,str(u),str(S)],text=True).splitlines()]
        check(out==["joins 3 8","joins 4 44","joins 5 296",*ex],f"search counts differ: {out}")
        print(u,S)
        for line in out:print(line)
print("C995 verified.")
