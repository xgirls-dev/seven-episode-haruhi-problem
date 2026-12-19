#!/usr/bin/env python3
"""Audit (not run) an exact third-block series at U54 root 6400."""
import argparse
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("pattern",choices=("two-t4","one-t5"))
p.add_argument("j",type=int,choices=(3,4,5))
p.add_argument("key",type=int)
p.add_argument("second",type=int,help="fixed second-block bank index")
p.add_argument("census",type=Path)
p.add_argument("series",type=Path)
p.add_argument("stdout",type=Path)
p.add_argument("stderr",type=Path)
a=p.parse_args()
def need(ok,message):
    if not ok: raise SystemExit(message)
need(0 <= a.second < 20671735,"second singleton outside the filtered bank")
raw=a.census.read_bytes()
need(sha256(raw).hexdigest()=="7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189","wrong ordered census")
census=raw.decode().splitlines()
identity="root 6400 19697574 0 0 0 1 5A5A5A5A5"
row=census[6405].split()
need(row[:6]==identity.split()[:6] and row[-1]==identity.split()[-1],"wrong root")
ps=list(permutations(range(7)))
def rotate(w):
    i=w.index(0)
    return w[i:]+w[:i]
def swap(w):
    return tuple(11-c if c in (5,6) else c for c in w)
end=tuple(range(7))
occupied={rotate(end)}
for op in row[-1]:
    if op=="A":
        end=end[2:6]+(end[1],end[0],end[6])
        occupied.add(rotate(end))
    else:
        for _ in range(int(op)):
            end=end[1:6]+(end[0],end[6])
            occupied.add(rotate(end))
need(len(occupied)==30 and {rotate(swap(x)) for x in occupied}==occupied,"root mask is not invariant")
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
need(swap(t) in targets and swap(t)!=t,"no checked swap mate")
mate=targets.index(swap(t))
target=ps.index(t)
spec=[tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(spec and all(0<=u<v<=20671735 for u,v in spec) and
     all(v<=w for (_,v),(w,_) in zip(spec,spec[1:])),"invalid third-block series")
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
    need(len(boundaries)==4 and boundaries[:2]==["root-start 6400 19697574","bridge-start "+bridge],"wrong root or target")
    done=boundaries[2].split()
    need(done[:5]==["bridge-done",str(j),str(a.key),str(target),"0"] and len(done)==12,"incomplete bridge or terminal")
    v=list(map(int,done[5:]))
    need(v[0]==1 and v[-1]==0 and min(v)>=0,"invalid exact visits")
    vec=" ".join(done[5:])
    need(boundaries[-1]=="root-done 6400 19697574 0 "+vec and
         out==[f"run 54 14 0 7 {pattern} visits {vec} survivors 0"],"incomplete exact summary")
    ix=[int(l.split()[1]) for l in log if l.startswith("second-index ")]
    need(v[1] in (0,1) and ix==[a.second]*v[1],"second singleton missing or wrong")
    print(lo,hi,a.key,target,mate,*v)
print(f"{count}/{len(spec)} exact slices",file=sys.stderr)
