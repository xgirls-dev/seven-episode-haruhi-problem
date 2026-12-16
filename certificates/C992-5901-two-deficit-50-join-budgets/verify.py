#!/usr/bin/env python3
"""Rebuild the complete low-excess bank and verify both deficit-50 exclusions."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

here=Path(__file__).resolve().parent
shared=here.parents[1]/"research"/"dot"

def check(ok,msg):
    if not ok:
        raise SystemExit(msg)

def pin(path,digest):
    check(sha256(path.read_bytes()).hexdigest()==digest,f"hash mismatch: {path.name}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    sha,name=line.split()
    pin(here/name,sha)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")

expected={
    "check-w7-d4-u50.py":[
        "3 3 3 6 2 146 0 0 0",
        "3 3 4 5 2 31 0 0 0",
        "3 4 4 4 2 3 0 0 0",
    ],
    "check-w8-d5-u50.py":[
        "3 3 3 3 6 20 24506 2489 0 0 0",
        "3 3 3 4 5 20 4574 4687 14 0 0",
        "3 3 4 4 4 20 205 196 8 0 0",
    ],
}
with TemporaryDirectory(prefix="c992-") as tmp:
    p=Path(tmp)
    bank=p/"blocks.tsv"
    exe=p/"blocks"
    subprocess.run([os.environ.get("CXX","c++"),"-std=c++20","-O3",str(shared/"corridor-blocks.cpp"),"-o",exe],check=True)
    subprocess.run([exe,"5",bank],check=True)
    pin(bank,"694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad")
    for script,rows in expected.items():
        actual=subprocess.check_output([sys.executable,here/script,bank],text=True).splitlines()
        check(actual==rows,f"depth counts differ: {script}")
        for row in actual:print(row)
print("C992 verified.")
