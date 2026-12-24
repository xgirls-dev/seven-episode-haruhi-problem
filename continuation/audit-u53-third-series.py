#!/usr/bin/env python3
"""Audit (not run) an exact third-block series at U53 normalized root."""
import argparse
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("pattern",choices=("two-t4","one-t5"))
p.add_argument("root",type=int)
p.add_argument("j",type=int,choices=(3,4,5))
p.add_argument("key",type=int)
p.add_argument("second",type=int)
p.add_argument("census",type=Path)
p.add_argument("series",type=Path)
p.add_argument("stdout",type=Path)
p.add_argument("stderr",type=Path)
a=p.parse_args()
def need(ok,message):
    if not ok: raise SystemExit(message)
raw=a.census.read_bytes()
need(sha256(raw).hexdigest()=="6db62f3f8cd4c7a17aea51710ed5e3497b8aaaa8a68db0c985959d26807d6836","wrong ordered census")
census=raw.decode().splitlines()
need(0<=a.root<5885,"root outside pinned census")
row=census[5+a.root].split()
need(row[:2]==["root",str(a.root)] and row[5] in ("0","1"),"wrong root")
offset=row[2]
ps=list(permutations(range(7)))
def rotate(w):
    i=w.index(0)
    return w[i:]+w[:i]
end=tuple(range(7))
occupied={rotate(end)}
for op in row[-1]:
    if op in ("A","B"):
        end=end[2:6]+((end[1],end[0],end[6]) if op=="A" else (end[1],end[6],end[0]))
        occupied.add(rotate(end))
    elif op=="q":
        end=end[1:]+end[:1]
    else:
        need(op in "012345","invalid normalized spelling")
        for _ in range(int(op)):
            end=end[1:6]+(end[0],end[6])
            occupied.add(rotate(end))
need(len(occupied)==30+11*int(row[3])-6*int(row[4])+5*int(row[5]),"wrong class count")
j=a.j
targets=[]
for t in ps:
    if t[:6-j]!=end[j:6]:
        continue
    w=end[:6]+t[6-j:6]
    if all(len(set(w[i:i+6]))<6 for i in range(1,j)):
        targets.append(t)
need(len(targets)=={3:8,4:44,5:296}[j] and 0<=a.key<len(targets),"invalid bridge selector")
need((a.pattern=="two-t4" and j in (3,4)) or (a.pattern=="one-t5" and j in (3,5)),"wrong bridge type")
t=targets[a.key]
target=ps.index(t)
spec=[tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(0<=a.second<20334270 and spec and all(0<=u<v<=20334270 for u,v in spec) and
     all(v<=w for (_,v),(w,_) in zip(spec,spec[1:])),"invalid second-block series")
outs=a.stdout.read_text().splitlines()
logs=a.stderr.read_text().splitlines()
need(outs[:5]==census[:5] and not any(l.startswith("path ") for l in outs),"wrong census or a terminal path")
markers=[[l for l in stream if l.startswith("third-slice-")] for stream in (outs,logs)]
expected=[f"third-slice-{event} {a.second} {lo} {hi}" for lo,hi in spec for event in ("start","done")]
for m in markers:
    need(m==expected[:len(m)],"invalid marker order or scope")
need(abs(len(markers[0])-len(markers[1]))<=1,"marker streams disagree")
count=min(map(len,markers))//2
pattern={"two-t4":"4 2 0","one-t5":"5 0 1"}[a.pattern]
for lo,hi in spec[:count]:
    start=f"third-slice-start {a.second} {lo} {hi}"
    stop=f"third-slice-done {a.second} {lo} {hi}"
    out=outs[outs.index(start)+1:outs.index(stop)]
    log=logs[logs.index(start)+1:logs.index(stop)]
    bridge=f"{j} {a.key} {target}"
    boundaries=[l for l in log if not l.startswith("second-index ")]
    need(len(boundaries)==4 and boundaries[:2]==[f"root-start {a.root} {offset}","bridge-start "+bridge],"wrong root or target")
    done=boundaries[2].split()
    need(done[:5]==["bridge-done",str(j),str(a.key),str(target),"0"] and len(done)==12,"incomplete bridge or terminal")
    v=list(map(int,done[5:]))
    need(v[:2]==[1,1] and v[-1]==0 and min(v)>=0,"invalid exact visits")
    vec=" ".join(done[5:])
    need(boundaries[-1]==f"root-done {a.root} {offset} 0 "+vec and
         out==[f"run 53 13 1 7 {pattern} visits {vec} survivors 0"],"incomplete exact summary")
    ix=[int(l.split()[1]) for l in log if l.startswith("second-index ")]
    need(ix==[a.second],"second singleton was not visited exactly once")
    print(a.pattern,a.root,offset,j,a.key,target,a.second,lo,hi,*v,sep="\t")
print(f"{count}/{len(spec)} exact slices",file=sys.stderr)


