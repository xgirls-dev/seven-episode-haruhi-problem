#!/usr/bin/env python3
"""Audit fourth-bridge partitions of one fixed second-bank entry at U46."""
import argparse
from pathlib import Path
from hashlib import sha256
p=argparse.ArgumentParser()
for name in ('root','key','target','second','third'): p.add_argument(name,type=int)
for name in ('census','series','stdout','stderr'): p.add_argument(name,type=Path)
a=p.parse_args()
def need(ok,msg):
    if not ok: raise SystemExit(msg)
raw=a.census.read_bytes()
need(sha256(raw).hexdigest()=="67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c","wrong census")
census=raw.decode().splitlines()
row=census[5+a.root].split()
need(row[:2]==["root",str(a.root)],"root mismatch")
offset=row[2]
spec=[tuple(map(int,x.split())) for x in a.series.read_text().splitlines()]
need(spec and len(set(spec))==len(spec) and all((j==3 and 0<=k<8) or (j==4 and 0<=k<44) for j,k in spec),"bad third key")
outs=a.stdout.read_text().splitlines();logs=a.stderr.read_text().splitlines()
need(outs[:5]==census[:5] and not any(l.startswith("path ") for l in outs),"wrong census or terminal path")
expected=[f"fourth-slice-{ev} {a.second} {a.third} {j} {k}" for j,k in spec for ev in ("start","done")]
markers=[[l for l in s if l.startswith("fourth-slice-")] for s in (outs,logs)]
need(all(m==expected[:len(m)] for m in markers) and abs(len(markers[0])-len(markers[1]))<=1,"marker mismatch")
count=min(map(len,markers))//2
for j,k in spec[:count]:
    start=f"fourth-slice-start {a.second} {a.third} {j} {k}"
    stop=f"fourth-slice-done {a.second} {a.third} {j} {k}"
    out=outs[outs.index(start)+1:outs.index(stop)]
    log=logs[logs.index(start)+1:logs.index(stop)]
    bridge=f"3 {a.key} {a.target}"
    need(len(log)==5 and log[:3]==[f"root-start {a.root} {offset}","bridge-start "+bridge,f"second-index {a.second}"],"wrong fixed prefix")
    done=log[3].split()
    need(done[:5]==["bridge-done","3",str(a.key),str(a.target),"0"] and len(done)==14,"bad bridge summary")
    v=list(map(int,done[5:]));vec=" ".join(done[5:])
    need(v[:2]==[1,1] and min(v)>=0 and v[-1]==0,"bad terminal or prefix counts")
    need(log[4]==f"root-done {a.root} {offset} 0 "+vec and out==[f"run 46 11 2 9 7 1 0 visits {vec} survivors 0"],"bad exact summary")
    print(a.root,offset,3,a.key,a.target,a.second,3,a.third,j,k,*v,sep="\t")
