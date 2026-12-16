#!/usr/bin/env python3
"""Replay C985 using enlarged endpoints and a literal-walk cross-check."""
import argparse
import csv
from hashlib import sha256
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--smoke",action="store_true",help="Rebuild all banks and replay rows through U=44")
args=parser.parse_args()

here=Path(__file__).resolve().parent
root=here.parents[1]
shared=root/"research"/"dot"
def require(flag,label):
    if not flag:
        raise SystemExit(label)

def pin(file,h):
    require(sha256(file.read_bytes()).hexdigest()==h, f"hash mismatch: {file}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    h,name=line.split()
    pin(here/name,h)
pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
banks={
    42:(65,"6fae9f7927a854c8ca3fd30bb0d7536aaf5eecc9f053769f46d7391e630c688e"),
    43:(220,"19e54977f8e871a12d87c0ec28508fd207423d244a6337aa1e3eadd36e0fa9ba"),
    44:(851,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed"),
    45:(3046,"694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad"),
    46:(10144,"73397bc54fccfdbe87cfcd47caad5a8c66be089a7b49efed5cd748b8a1a31bb5"),
}
with (here/"counts.tsv").open() as f:
    recorded={(r["engine"],r["mode"],int(r["U"])):r["result"]
              for r in csv.DictReader(f,delimiter="\t")}
require(set(recorded)=={(v,m,u) for u in banks for m in ("two-t4","one-t5")
                       for v in ("endpoint","direct") if u>42 or v=="endpoint"},
        "incomplete rows")

with TemporaryDirectory(prefix="haruhi-c985-") as tmp:
    p=Path(tmp)
    common=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",str(shared)]
    for s,n in ((shared/"corridor-blocks.cpp","blocks"),(here/"endpoint.cpp","endpoint"),
                (here/"direct.cpp","direct")):
        subprocess.run([*common,str(s),"-o",str(p/n)],check=True)
    for u,(n,h) in banks.items():
        bank=p/f"{u}.tsv"
        subprocess.run([p/"blocks",str(u-40),bank],check=True)
        pin(bank,h)
        require(len(bank.read_text().splitlines())==n,"bank count differs")
        if u==43:
            profiles={tuple(map(int,row.split()[:3])) for row in bank.read_text().splitlines()}
            feasible={(0,0,0)}
            for _ in range(8):
                feasible={(d+dd,e+ee,q+qq) for d,e,q in feasible for dd,ee,qq in profiles
                          if d+dd<=43 and e+ee<=3 and q+qq<=5}
            require(not any((43,3,q) in feasible for q in range(6)),"U43 scalar check differs")
            positive=[]
            for v in ("endpoint","direct"):
                rep=subprocess.check_output([p/v,bank,str(u),"marked-control"],text=True).splitlines()
                require(rep[-1]=="run 2 3 1 1 0 0 0 visits 8 survivors 8","marked control count differs")
                positive.append([line for line in rep if line.startswith("path ")])
            require(positive[0]==positive[1] and sum("q" in line for line in positive[0])==2,
                    "marked control paths differ")
        for (v,m,uu),result in recorded.items():
            if uu!=u or (args.smoke and u>44):
                continue
            lines=subprocess.check_output([p/v,bank,str(u),m],text=True).splitlines()
            target=(24,120,720) if v=="endpoint" else (8,44,296)
            require(lines[:3]==[f"bridges {j} {k}" for j,k in zip((3,4,5),target)],
                    "bridge count differs")
            require(lines[-1]==result and result.endswith("survivors 0") and
                    not any(line.startswith("path ") for line in lines),
                    f"row mismatch: {v} {m} {u}")
            print(v,m,result,flush=True)
print("C985 smoke verified." if args.smoke else "C985 verified.")
