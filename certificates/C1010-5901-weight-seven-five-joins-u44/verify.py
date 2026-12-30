#!/usr/bin/env python3
"""Replay the W7/D5/U44 exclusion with literal class-mask walks."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import os, subprocess
here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research/dot"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
patch=here/"w7d5-literal44.patch"
def need(ok,msg):
    if not ok: raise SystemExit(msg)
def pin(path,h):
    need(sha256(path.read_bytes()).hexdigest()==h,"hash mismatch: "+str(path))
for path,h in [(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e"),(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c"),(source,"da6d1878edbd6a00c36851ebf2dbc9eca689f80e99c46bdeaac9afbaffb8f552"),(patch,"4a3683dd55eca16d72bd7c8c37f450ed0d6b593ce6e84caf8b32c8e82bae999a")]: pin(path,h)
with TemporaryDirectory(prefix="c1010-") as tmp:
    d=Path(tmp); bank=d/"bank.tsv"; exact=d/"exact.cpp"
    with patch.open("rb") as f:
        subprocess.run(["patch","-o",exact,source],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    subprocess.run([*cc,shared/"corridor-blocks.cpp","-o",d/"bank"],check=True)
    subprocess.run([d/"bank","4",bank],check=True)
    pin(bank,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed")
    rows=[(list(map(int,l.split()[:5])),l.split()[5]) for l in bank.read_text().splitlines()]
    need(len(rows)==851,"bank count")
    need(all(0<=e<=4 and r==0 and d<=4+6*e for (d,e,q,r,c),w in rows),"block bound")
    need([(d,e,q,r,c) for (d,e,q,r,c),w in rows if c]==[(0,0,0,0,1)],"closed short-seam profiles")
    subprocess.run([*cc,exact,"-o",d/"check"],check=True)
    out=[l.strip() for l in subprocess.check_output([d/"check",bank,"7","44"],text=True).splitlines()]
    need(out==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312","bank 20","4 0 1 0 20 3835 1140 13 0 0","3 2 0 0 20 162 243 23 0 0"],"search counts")
    print(*out,sep="\n")
print("C1010 exact replay passed.")
