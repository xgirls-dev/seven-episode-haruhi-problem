#!/usr/bin/env python3
"""Audit complete entries in a budgeted U53 first-bridge series at a pinned normalized root."""
import argparse
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("pattern", choices=("two-t4", "one-t5"))
p.add_argument("root", type=int)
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
     "6db62f3f8cd4c7a17aea51710ed5e3497b8aaaa8a68db0c985959d26807d6836",
     "unexpected census")
census = raw.decode().splitlines()
need(0 <= a.root < 5885, "root outside pinned census")
row = census[5+a.root].split()
need(row[0:2] == ["root", str(a.root)] and row[5] in ("0", "1"), "wrong normalized root")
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
    elif op == "q":
        end = end[1:] + end[:1]
    else:
        need(op in "012345", "invalid normalized spelling")
        for _ in range(int(op)):
            end = end[1:6] + (end[0], end[6])
            occupied.add(rotation_class(end))
need(len(occupied) == 30 + 11*int(row[3]) - 6*int(row[4]) + 5*int(row[5]), "wrong mask geometry")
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
spec = [tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(spec and len(set(spec)) == len(spec) and
     all(j in targets and 0<=k<len(targets[j]) for j,k in spec), "bad or duplicate bridge key")
out = a.stdout.read_text().splitlines()
log = a.stderr.read_text().splitlines()
need(out[:5]==census[:5] and not any(l.startswith("path ") for l in out),
     "wrong census or a terminal path")
def markers(lines):
    return [(i,l.split()[0].removeprefix("first-series-"),tuple(map(int,l.split()[1:])))
            for i,l in enumerate(lines) if l.startswith("first-series-")]
mo, ml = markers(out), markers(log)
for seq in (mo,ml):
    need(len(seq)<=2*len(spec), "unexpected series marker")
    for n,(_,state,key) in enumerate(seq):
        need(key==spec[n//2] and state in (("start",) if n%2==0 else ("done","capped")),
             "wrong marker scope or order")
need(abs(len(mo)-len(ml))<=1 and
     all(x[1:]==y[1:] for x,y in zip(mo,ml)), "inconsistent marker streams")
finished=min(len(mo),len(ml))//2
exact=capped=0
joins={"two-t4":"4 2 0","one-t5":"5 0 1"}[a.pattern]
for i in range(finished):
    j,k=spec[i]
    target=ids[targets[j][k]]
    lo,hi=ml[2*i][0],ml[2*i+1][0]
    span=log[lo+1:hi]
    need(span[:2]==[f"root-start {a.root} {offset}",f"bridge-start {j} {k} {target}"],
         "wrong root or bridge target")
    olo,ohi=mo[2*i][0],mo[2*i+1][0]
    if ml[2*i+1][1]=="capped":
        skip=span[-1].split()
        need(len(span)==3 and len(skip)==5 and skip[:4]==["root-skip",str(a.root),offset,"0"]
             and int(skip[4])>0 and
             out[olo+1:ohi]==[f"run 53 13 1 7 {joins} visits 0 0 0 0 0 0 0 survivors 0"],
             "invalid budget timeout record")
        capped+=1
        continue
    need(len(span)==4, "missing exact completion")
    done=span[2].split()
    need(done[:5]==["bridge-done",str(j),str(k),str(target),"0"] and len(done)==12,
         "invalid bridge completion")
    v=list(map(int,done[5:]))
    vec=" ".join(done[5:])
    need(v[0]==1 and v[-1]==0 and min(v)>=0 and span[3]==f"root-done {a.root} {offset} 0 "+vec
         and out[olo+1:ohi]==[f"run 53 13 1 7 {joins} visits {vec} survivors 0"],
         "invalid exact visit totals")
    print(a.pattern,a.root,offset,j,k,target,*v,sep="\t")
    exact+=1
print(f"{exact} exact, {capped} capped, {len(spec)-finished} incomplete",file=sys.stderr)

