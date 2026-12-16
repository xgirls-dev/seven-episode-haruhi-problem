#!/usr/bin/env python3
"""Rebuild the bank and replay the deficit-52 exclusions."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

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
rows7=[
    "bank 5 52 7 8 14 58",
    "3 3 3 6 58 35430 620 0 0",
    "3 3 4 5 58 8257 1098 0 0",
    "3 4 4 4 58 470 36 0 0",
    "bank 5 52 6 1 5 14",
    "3 3 3 6 14 1731 4 0 0",
    "3 3 4 5 14 422 20 0 0",
    "3 4 4 4 14 19 0 0 0",
]
rows8=[
    "joins 3 8","joins 4 44","joins 5 296","joins 6 2312",
    "4 0 0 1 165 345272 268016 2770 0 0",
    "3 1 1 0 165 70251 265984 4918 0 0",
    "2 3 0 0 165 5038 11449 585 0 0",
]
with TemporaryDirectory(prefix="c993-") as tmp:
    p=Path(tmp)
    bank=p/"bank.tsv"
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    for src,name in [(shared/"corridor-blocks.cpp","bank"),(here/"check-w8-u52.cpp","check")]:
        subprocess.run([*cc,src,"-o",p/name],check=True)
    subprocess.run([p/"bank","7",bank],check=True)
    pin(bank,"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a")
    for cmd,ex in [([sys.executable,here/"check-u52.py",bank,"7"],rows7),([p/"check",bank],rows8)]:
        out=[line.strip() for line in subprocess.check_output(cmd,text=True).splitlines()]
        check(out==ex,f"search counts differ: {out}")
        for line in out:print(line)
print("C993 verified.")
