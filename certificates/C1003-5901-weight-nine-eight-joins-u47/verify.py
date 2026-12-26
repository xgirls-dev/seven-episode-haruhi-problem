#!/usr/bin/env python3
"""Recompute the scoped weight-nine, eight-join U47 exclusion."""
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
p.add_argument("--bank",type=Path,help="use an existing checksum-matched cap-twelve bank")
a=p.parse_args()
root=Path(__file__).resolve().parents[2]
shared=root/"research/dot"
runner=root/"certificates/C990-5901-weight-nine-eight-joins-u45/d8-hybrid.cpp"
audit=root/"certificates/C987-5901-weight-nine-eight-joins/audit-roots.py"
ledger=root/"continuation/weight-nine-eight-joins-u47-replayed-roots.tsv"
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
    (ledger,"299dff39a7ba804d8b2d9982b7d52b9bab956ce47810a732e6f2d8c3da65dec0"),
]:
    pin(path,h)
env={k:v for k,v in os.environ.items() if k not in {
    "D8","NO_ORIENT","VERIFY_RELABEL","ROOT_SECONDS","ROOT_ONLY",
    "FIRST_TYPE","FIRST_LO","FIRST_HI","FIRST_LOG","FIRST_SERIES",
    "FIRST_SERIES_SECONDS","SECOND_LO","SECOND_HI","SECOND_SERIES",
    "REPORT_SECOND","SECOND_INDEX","THIRD_TYPE","THIRD_KEY","THIRD_SERIES",
    "FOURTH_SERIES"}}
with TemporaryDirectory(prefix="c1003-") as tmp:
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
    if not a.bank: subprocess.run([d/"blocks","12",bank],check=True)
    pin(bank,"50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5")
    cmd=[d/"exact",bank,"47"]
    active=dict(env,D8="1")
    raw=subprocess.check_output([*cmd,"census-bad"],env=active)
    need(sha256(raw).hexdigest()=="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1","pinned census differs")
    lines=raw.decode().splitlines()
    expected=subprocess.check_output([sys.executable,audit,"47",bank],env=env,text=True).splitlines()
    need(lines[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 7309927","root census 3473251 9444"],"census summary differs")
    roots=lines[5:]
    need(len(roots)==9444 and roots==expected[:-1] and lines[4]==expected[-1],"independent census differs")
    rows=ledger.read_text().splitlines()
    need(rows[0]=="start_ordinal\tbank_offset\t"+"\t".join(f"depth_{i}" for i in range(1,10)),"ledger header")
    counts=[]
    for i,line in enumerate(rows[1:]):
        j,off,*v=list(map(int,line.split()))
        need(i==j and i<len(roots) and off==int(roots[i].split()[2]) and len(v)==9 and v[0]==1 and v[-1]==0 and min(v)>=0,"invalid ledger")
        counts.append(v)
    need(len(counts)==9444,"incomplete ledger")
    need([sum(v[i] for v in counts) for i in range(9)]==[9444,182784545,1579339589,5418410769,10331024709,10767612052,1693038186,2492459,0],"ledger totals differ")
    print("U47 complete ledger reconciled with both censuses; ledger audit only.",flush=True)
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
        footer=" ".join(map(str,["run",47,12,1,9,7,1,0,"visits",*old,"survivors",0]))
        need(out and out[-1]==footer and not any(s.startswith("path ") for s in out),"unexpected terminal or summary")
        print(f"U47 exact replay passed for roots [{lo},{hi}): "+footer,flush=True)
print("C1003 smoke passed." if a.smoke else "C1003 direct replay passed.")
