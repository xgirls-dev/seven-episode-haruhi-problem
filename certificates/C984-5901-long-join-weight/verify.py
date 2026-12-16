#!/usr/bin/env python3
"""Recompute C984 with two independent endpoint traversals."""
from collections import Counter
import csv
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
root = here.parents[1]
shared = root / "research" / "dot"
counts = root / "certificates" / "corridor-blocks" / "counts.tsv"
def check_file(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"hash mismatch: {path}")
def require(value, label):
    if not value:
        raise SystemExit(label)
for line in (here/"SHA256SUMS").read_text().splitlines():
    h, name = line.split()
    check_file(here/name,h)
check_file(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
check_file(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
check_file(counts,"c2405449675036068f07099c1b85f0892811411b198a6b82e1844b7a1138dce1")
with counts.open() as f:
    rows = list(csv.DictReader(f,delimiter="\t"))
maxima = [max(int(r["deficit"]) for r in rows if int(r["excess"])==e)
          for e in range(4)]
require(maxima==[4,10,14,16],"low-excess deficit maxima differ")
require(all(28+6*e<45+e for e in range(4)),"six-join bound differs")

expected = [
    "run 0 0 2 1 0 0 visits 1 2 survivors 2",
    "run 0 0 2 0 1 0 visits 1 46 survivors 46",
    "run 0 0 2 0 0 1 visits 1 510 survivors 510",
    "run 42 2 9 6 2 0 visits 30 650 3676 3987 1383 192 28 0 0 survivors 0",
    "run 42 2 9 7 0 1 visits 30 12032 12611 5234 664 42 0 0 0 survivors 0",
    "run 42 2 8 5 2 0 visits 10 65 182 226 8 0 0 0 survivors 0",
    "run 42 2 8 6 0 1 visits 10 1446 528 82 0 0 0 0 survivors 0",
]
with TemporaryDirectory(prefix="haruhi-c984-") as tmp:
    p=Path(tmp)
    common=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",str(shared)]
    for src,name in [(shared/"corridor-blocks.cpp","blocks"),(here/"endpoint.cpp","endpoint")]:
        subprocess.run([*common,str(src),"-o",str(p/name)],check=True)
    bank=p/"bank.tsv"
    out=subprocess.check_output([p/"blocks","2",bank],text=True)
    require(out.splitlines()[-1]=="2 2053 65 0 0 14","bank census differs")
    check_file(bank,"6fae9f7927a854c8ca3fd30bb0d7536aaf5eecc9f053769f46d7391e630c688e")
    hist=Counter()
    for row in bank.read_text().splitlines():
        d,e,*_=row.split()
        hist[d,e]+=1
    need={(r["deficit"],r["excess"]):int(r["simple-plain"]) for r in rows
          if int(r["excess"])<=2 and int(r["simple-plain"])>0}
    require(hist==need,"profile multiplicities differ")
    cpp=[]
    for mode in ("control","two-t4","one-t5","w9-two-t4","w9-one-t5"):
        lines=subprocess.check_output([p/"endpoint",bank,mode],text=True).splitlines()
        require(lines[:3]==["bridges 3 24","bridges 4 120","bridges 5 720"],"endpoint totals differ")
        require("tuples 32175 roots 30" in lines,"tuple count differs")
        cpp.extend(line for line in lines if line.startswith("run "))
    py=subprocess.check_output([sys.executable,here/"independent.py",bank],text=True).splitlines()
    require(cpp==py==expected,"traversal counts disagree")
for line in expected:
    print(line)
print("C984 verified.")
