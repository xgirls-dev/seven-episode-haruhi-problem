#!/usr/bin/env python3
"""Verify the U=42, W=9, eight-join exclusion."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("--smoke",action="store_true")
args=ap.parse_args()
here=Path(__file__).resolve().parent
root=here.parents[1]
shared=root/"research"/"dot"
def require(x,message):
    if not x:
        raise SystemExit(message)
def pin(f,h):
    require(sha256(f.read_bytes()).hexdigest()==h,f"hash mismatch: {f}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    h,f=line.split()
    pin(here/f,h)
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
env={k:v for k,v in os.environ.items() if k not in
     {"NO_ORIENT","D8","VERIFY_RELABEL","FIRST_LOG","FIRST_TYPE","FIRST_LO","FIRST_HI"}}
with TemporaryDirectory(prefix="haruhi-c987-") as path:
    p=Path(path)
    opts=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",str(shared)]
    for f,name in ((shared/"corridor-blocks.cpp","blocks"),(here/"d8-normal.cpp","exact")):
        subprocess.run([*opts,str(f),"-o",str(p/name)],check=True)
    control=p/"control.tsv"
    subprocess.run([p/"blocks","4",control],check=True)
    pin(control,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed")
    c=subprocess.run([p/"exact",control,"44","two-t4-bad"],env=dict(env,NO_ORIENT="1",VERIFY_RELABEL="1"),
                     capture_output=True,check=True)
    require(c.stdout.decode().splitlines()[-1]==
            "run 44 4 4 8 5 2 0 visits 100 3412 26427 46852 21673 1232 0 0 survivors 0",
            "literal control differs from C985")
    bank=p/"bank.tsv"
    subprocess.run([p/"blocks","7",bank],check=True)
    pin(bank,"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a")
    tool=[p/"exact",bank,"42"]
    active=dict(env,D8="1")
    actual=subprocess.check_output(tool+["census-bad"],env=active,text=True).splitlines()
    expected=subprocess.check_output([sys.executable,here/"audit-roots.py","42",bank],text=True).splitlines()
    require(actual[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 34350","root census 16188 360"],
            "case census differs")
    require(actual[5:]==expected[:-1] and actual[4]==expected[-1],"independent root census differs")
    if not args.smoke:
        r=subprocess.run(tool+["one-t4-bad","0","360"],env=active,capture_output=True,check=True)
        lines=r.stdout.decode().splitlines()
        require(lines[-1]=="run 42 7 6 9 7 1 0 visits 360 696890 4993224 13128082 19516551 18066469 3372034 2654 0 survivors 0" and
                not any(line.startswith("path ") for line in lines),"unmatched terminal result")
        require(sha256(r.stderr).hexdigest()=="a6b4a2c75bdfaf5b5a1b0dc634ec184dbe5616059799e8988354b08940bd8ad5","root log differs")
        print(lines[-1])
print("C987 smoke verified." if args.smoke else "C987 verified.")
