#!/usr/bin/env python3
"""Audit and replay the U43, W9 eight-join case."""
import argparse
from hashlib import sha256
import json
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
prior=root/"certificates"/"C987-5901-weight-nine-eight-joins"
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
pin(prior/"d8-normal.cpp","b191f3d197c3a01ab61ea243f52a2d7e780fbc4c83c4e1543a017703405f7146")
pin(prior/"audit-roots.py","93d437611ab4da56840d85326c44089915f90af42a548c32653c08f457d78477")
rows=json.loads((here/"results.json").read_text())
at=0
for row in rows:
    require(row["lo"]==at<row["hi"]<=851,"range gap or overlap")
    at=row["hi"]
require(at==851,"range census incomplete")
env={k:v for k,v in os.environ.items() if k not in
     {"NO_ORIENT","D8","VERIFY_RELABEL","FIRST_LOG","FIRST_TYPE","FIRST_LO","FIRST_HI"}}
with TemporaryDirectory(prefix="haruhi-c988-") as path:
    work=Path(path)
    opts=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",str(shared)]
    for f,name in ((shared/"corridor-blocks.cpp","blocks"),(prior/"d8-normal.cpp","exact")):
        subprocess.run([*opts,str(f),"-o",str(work/name)],check=True)
    control=work/"control.tsv"
    subprocess.run([work/"blocks","4",control],check=True)
    pin(control,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed")
    c=subprocess.run([work/"exact",control,"44","two-t4-bad"],env=dict(env,NO_ORIENT="1",VERIFY_RELABEL="1"),
                     capture_output=True,check=True)
    require(c.stdout.decode().splitlines()[-1]==
            "run 44 4 4 8 5 2 0 visits 100 3412 26427 46852 21673 1232 0 0 survivors 0",
            "literal control differs from C985")
    bank=work/"bank.tsv"
    subprocess.run([work/"blocks","8",bank],check=True)
    pin(bank,"eff58db0b4dda54fb2caf5602e6c944df8ca37290be4ae5482c2636ba9183c1e")
    tool=[work/"exact",bank,"43"]
    active=dict(env,D8="1")
    actual=subprocess.check_output(tool+["census-bad"],env=active,text=True).splitlines()
    expected=subprocess.check_output([sys.executable,prior/"audit-roots.py","43",bank],text=True).splitlines()
    require(actual[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 115683","root census 51564 851"],
            "case census differs")
    roots=actual[5:]
    require(roots==expected[:-1] and actual[4]==expected[-1],"independent root census differs")
    if not args.smoke:
        for shard in rows:
            lo,hi=shard["lo"],shard["hi"]
            r=subprocess.run(tool+["one-t4-bad",str(lo),str(hi)],env=active,capture_output=True,check=True)
            lines=r.stdout.decode().splitlines()
            require(lines[-1]==shard["result"] and lines[-1].endswith("survivors 0") and not
                    any(line.startswith("path ") for line in lines),"unmatched terminal result")
            require(sha256(r.stderr).hexdigest()==shard["log_sha256"],"root log differs")
            log=r.stderr.decode().splitlines()
            require(len(log)==2*(hi-lo),"root log length differs")
            for i in range(lo,hi):
                _,j,k,*_=roots[i].split()
                a,b=log[2*(i-lo):2*(i-lo)+2]
                require(j==str(i) and a==f"root-start {i} {k}" and b.startswith(f"root-done {i} {k} 0 "),
                        "root traversal differs")
            print(lo,hi,lines[-1],flush=True)
print("C988 smoke verified." if args.smoke else "C988 verified.")
