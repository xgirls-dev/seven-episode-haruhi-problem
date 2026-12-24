#!/usr/bin/env python3
"""Recompute the scoped weight-nine, eight-join U46 exclusion."""
import argparse
from hashlib import file_digest, sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

p=argparse.ArgumentParser(description=__doc__)
m=p.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true",help="verify controls, independent census, and ledger; no DFS replay")
m.add_argument("--slice",type=int,nargs=2,metavar=("LO","HI"))
p.add_argument("--bank",type=Path,help="use an existing checksum-matched cap-eleven bank")
a=p.parse_args()
root=Path(__file__).resolve().parents[2]
shared=root/"research/dot"
runner=root/"certificates/C990-5901-weight-nine-eight-joins-u45/d8-hybrid.cpp"
audit=root/"certificates/C987-5901-weight-nine-eight-joins/audit-roots.py"
ledger=root/"continuation/weight-nine-eight-joins-u46-replayed-roots.tsv"
def need(ok,msg):
    if not ok: raise SystemExit(msg)
def pin(path,h):
    with path.open("rb") as f:
        need(file_digest(f,"sha256").hexdigest()==h,"hash mismatch: "+str(path))
for path,h in [
    (shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e"),
    (shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c"),
    (runner,"c541a7a4cec925f747ac24bc0ef0d34a731f420f01abf5cf96183d3e09928058"),
    (audit,"93d437611ab4da56840d85326c44089915f90af42a548c32653c08f457d78477"),
    (ledger,"7a95c2665ac43ca622befea8ef97a3fab7a700b514287dcbeb9d4cd75909f616"),
]:
    pin(path,h)
env={k:v for k,v in os.environ.items() if k not in {
    "D8","NO_ORIENT","VERIFY_RELABEL","ROOT_SECONDS","ROOT_ONLY",
    "FIRST_TYPE","FIRST_LO","FIRST_HI","FIRST_LOG","FIRST_SERIES",
    "FIRST_SERIES_SECONDS","SECOND_LO","SECOND_HI","SECOND_SERIES",
    "REPORT_SECOND","SECOND_INDEX","THIRD_TYPE","THIRD_KEY","THIRD_SERIES",
    "FOURTH_SERIES"}}
with TemporaryDirectory(prefix="c1002-") as tmp:
    d=Path(tmp)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",str(shared)]
    for path,name in [(shared/"corridor-blocks.cpp","blocks"),(runner,"exact")]:
        subprocess.run([*cc,path,"-o",d/name],check=True)
    control=d/"control.tsv"
    subprocess.run([d/"blocks","4",control],check=True)
    pin(control,"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed")
    got=subprocess.check_output([d/"exact",control,"44","two-t4-bad"],
        env=dict(env,NO_ORIENT="1",VERIFY_RELABEL="1"),text=True).splitlines()
    need(got[-1]=="run 44 4 4 8 5 2 0 visits 100 3412 26427 46852 21673 1232 0 0 survivors 0","C985 control differs")
    bank=a.bank or d/"bank.tsv"
    if not a.bank: subprocess.run([d/"blocks","11",bank],check=True)
    pin(bank,"c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1")
    cmd=[d/"exact",bank,"46"]
    active=dict(env,D8="1")
    raw=subprocess.check_output([*cmd,"census-bad"],env=active)
    need(sha256(raw).hexdigest()=="67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c","pinned census differs")
    lines=raw.decode().splitlines()
    expected=subprocess.check_output([sys.executable,audit,"46",bank],env=env,text=True).splitlines()
    need(lines[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 3389801","root census 1596516 4673"],"census summary differs")
    roots=lines[5:]
    need(len(roots)==4673 and roots==expected[:-1] and lines[4]==expected[-1],"independent census differs")
    rows=ledger.read_text().splitlines()
    need(rows[0]=="start_ordinal\tbank_offset\t"+"\t".join(f"depth_{i}" for i in range(1,10)),"ledger header")
    counts=[]
    for i,line in enumerate(rows[1:]):
        j,off,*v=list(map(int,line.split()))
        need(i==j and i<len(roots) and off==int(roots[i].split()[2]) and len(v)==9 and v[0]==1 and v[-1]==0 and min(v)>=0,"invalid ledger")
        counts.append(v)
    need(len(counts)==4673,"incomplete ledger")
    need([sum(v[i] for v in counts) for i in range(9)]==[4673,71764485,593828784,1877605094,3355288279,3401696736,557639989,881437,0],"ledger totals differ")
    print("U46 complete ledger reconciled with both censuses; ledger audit only.",flush=True)
    lo,hi=a.slice or (0,len(roots))
    need(0<=lo<hi<=len(roots),"invalid root slice")
    if not a.smoke:
        r=subprocess.run([*cmd,"one-t4-bad",str(lo),str(hi)],env=active,text=True,capture_output=True,check=True)
        trace=r.stderr.splitlines()
        need(len(trace)==2*(hi-lo),"incomplete root trace")
        old=[0]*9
        for i in range(lo,hi):
            off=roots[i].split()[2]
            start,finish=trace[2*(i-lo):2*(i-lo)+2]
            w=finish.split()
            need(start==f"root-start {i} {off}" and w[:4]==["root-done",str(i),off,"0"],"unexpected root or terminal")
            now=list(map(int,w[4:]))
            need(len(now)==9 and [x-y for x,y in zip(now,old)]==counts[i],"visit vector differs")
            old=now
        out=r.stdout.splitlines()
        footer=" ".join(map(str,["run",46,11,2,9,7,1,0,"visits",*old,"survivors",0]))
        need(out and out[-1]==footer and not any(s.startswith("path ") for s in out),"unexpected terminal or summary")
        print(f"U46 exact replay passed for roots [{lo},{hi}): "+footer,flush=True)
print("C1002 smoke passed." if a.smoke else "C1002 direct replay passed.")
