#!/usr/bin/env python3
"""Audit complete entries in a budgeted U54 second-index series at a pinned normalized root."""
import argparse
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("pattern", choices=("two-t4", "one-t5"))
p.add_argument("root", type=int)
p.add_argument("weight", type=int)
p.add_argument("key", type=int)
p.add_argument("census", type=Path)
p.add_argument("series", type=Path)
p.add_argument("stdout", type=Path)
p.add_argument("stderr", type=Path)
a = p.parse_args()

def need(ok, message):
    if not ok:
        raise SystemExit(message)

raw = a.census.read_bytes()
need(sha256(raw).hexdigest() ==
     "7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189",
     "unexpected census")
census = raw.decode().splitlines()
need(0 <= a.root < 6511, "root outside pinned census")
row = census[5+a.root].split()
need(row[0:2] == ["root", str(a.root)] and row[5] == "0", "wrong normalized root")
offset = row[2]

def rotation_class(t):
    z = t.index(0)
    return t[z:] + t[:z]

end = tuple(range(7))
occupied = {rotation_class(end)}
for op in row[-1]:
    if op == "A":
        end = end[2:6] + (end[1], end[0], end[6])
        occupied.add(rotation_class(end))
    elif op == "B":
        end = end[2:6] + (end[1], end[6], end[0])
        occupied.add(rotation_class(end))
    else:
        need(op in "012345", "invalid normalized spelling")
        for _ in range(int(op)):
            end = end[1:6] + (end[0], end[6])
            occupied.add(rotation_class(end))
need(len(occupied) == 30 + 11*int(row[3]) - 6*int(row[4]), "wrong mask geometry")
states = list(permutations(range(7)))
ids = {t:i for i,t in enumerate(states)}
targets = {}
for j in (3, 4 if a.pattern=="two-t4" else 5):
    arr = []
    for t in states:
        if t[:6-j] != end[j:6]:
            continue
        w = end[:6] + t[6-j:6]
        if all(len(set(w[i:i+6]))<6 for i in range(1,j)):
            arr.append(t)
    need(len(arr)=={3:8,4:44,5:296}[j], "bridge count differs")
    targets[j] = arr
j=a.weight
need(j in targets and 0<=a.key<len(targets[j]), "invalid bridge selector")
target=ids[targets[j][a.key]]
spec=[tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(spec and all(0<=u<v<=20671735 for u,v in spec) and
     all(v<=w for (_,v),(w,_) in zip(spec,spec[1:])),"invalid second-block series")
outs=a.stdout.read_text().splitlines()
logs=a.stderr.read_text().splitlines()
need(outs[:5]==census[:5] and not any(l.startswith("path ") for l in outs),"wrong census or a terminal path")
markers=[[l for l in stream if l.startswith("second-slice-")] for stream in (outs,logs)]
expected=[f"second-slice-{event} {lo} {hi}" for lo,hi in spec for event in ("start","done")]
for m in markers:
    need(m==expected[:len(m)],"invalid marker order or scope")
need(abs(len(markers[0])-len(markers[1]))<=1,"marker streams disagree")
count=min(map(len,markers))//2
pattern={"two-t4":"4 2 0","one-t5":"5 0 1"}[a.pattern]
for lo,hi in spec[:count]:
    start=f"second-slice-start {lo} {hi}"
    stop=f"second-slice-done {lo} {hi}"
    out=outs[outs.index(start)+1:outs.index(stop)]
    log=logs[logs.index(start)+1:logs.index(stop)]
    bridge=f"{j} {a.key} {target}"
    boundaries=[l for l in log if not l.startswith("second-index ")]
    need(len(boundaries)==4 and boundaries[:2]==[f"root-start {a.root} {offset}","bridge-start "+bridge],"wrong root or target")
    done=boundaries[2].split()
    need(done[:5]==["bridge-done",str(j),str(a.key),str(target),"0"] and len(done)==12,"incomplete bridge or terminal")
    v=list(map(int,done[5:]))
    need(v[0]==1 and v[-1]==0 and min(v)>=0,"invalid exact visits")
    vec=" ".join(done[5:])
    need(boundaries[-1]==f"root-done {a.root} {offset} 0 "+vec and
         out==[f"run 54 14 0 7 {pattern} visits {vec} survivors 0"],"incomplete exact summary")
    ix=[int(l.split()[1]) for l in log if l.startswith("second-index ")]
    if ix:
        need(len(ix)==v[1] and ix==sorted(set(ix)) and lo<=ix[0]<=ix[-1]<hi,"second indices fail slice")
    print(a.pattern,a.root,offset,j,a.key,target,lo,hi,*v,sep="\t")
print(f"{count}/{len(spec)} exact slices",file=sys.stderr)
