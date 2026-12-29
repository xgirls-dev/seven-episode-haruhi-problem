#!/usr/bin/env python3
"""Check root 7026 first-join relabeling equivalences and derive missing rows.

Usage: python audit-weight-nine-eight-joins-u48-7026-first-equivalence.py census48.txt source-first.tsv
The source must consist of independently audited exact first-choice rows
(or exact aggregates of gap-free second-bank ledgers). Output is only derived
rows, not a direct replay.
"""
import csv
from collections import defaultdict
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

def need(ok, message):
    if not ok:
        raise SystemExit(message)

need(len(sys.argv)==3, "usage: census source-first.tsv")
raw=Path(sys.argv[1]).read_bytes()
need(sha256(raw).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc", "wrong census")
r=raw.decode().splitlines()[5+7026].split()
need(r==["root","7026","7595997","0","0","0","1","5A5A5A5A5"], "wrong root")
states=list(permutations(range(7)))
ids={t:i for i,t in enumerate(states)}
def cyc(t):
    i=t.index(0)
    return t[i:]+t[:i]
s=tuple(range(7)); m={cyc(s)}
for op in r[-1]:
    if op=="A":
        s=s[2:6]+(s[1],s[0],s[6])
        need(cyc(s) not in m,"root collision")
        m.add(cyc(s))
    else:
        need(op in "012345","unexpected root spelling")
        for _ in range(int(op)):
            s=s[1:6]+(s[0],s[6])
            need(cyc(s) not in m,"root collision")
            m.add(cyc(s))
need(len(m)==30,"wrong root geometry")
# A global symbol permutation preserves equality/inequality of letters,
# cyclic-class collisions, bridge weight and legal intermediate windows,
# each bank spelling (and rank), and all remaining resource counts.
# At a fixed root the rank floor is fixed. Equal normalized masks and
# the same bridge weight therefore give bijective suffix searches.
targets={}; pairs={}
for j in (3,4):
    arr=[t for t in states if t[:6-j]==s[j:6] and
         all(len(set((s[:6]+t[6-j:6])[a:a+6]))<6 for a in range(1,j))]
    need(len(arr)=={3:8,4:44}[j],"wrong bridge count")
    groups=defaultdict(list)
    for k,t in enumerate(arr):
        targets[j,k]=t
        inv={v:i for i,v in enumerate(t)}
        norm=tuple(sorted(cyc(tuple(inv[v] for v in c)) for c in m))
        groups[norm,cyc(t) in m].append(k)
    need(all(len(g)==2 for g in groups.values()),"not exact pairs")
    for a,b in groups.values():
        x,y=arr[a],arr[b]
        relabel=dict(zip(x,y))
        need({cyc(tuple(relabel[v] for v in c)) for c in m}==m,
             "first mask relabel failed")
        need((cyc(x) in m)==(cyc(y) in m),"blocked flag differs")
        pairs[j,a]=(j,b)
        pairs[j,b]=(j,a)
need(len(pairs)==52,"wrong pair census")
source={}
with Path(sys.argv[2]).open() as f:
    for a in csv.DictReader(f,delimiter="\t"):
        key=int(a["bridge_weight"]),int(a["bridge_index"])
        need(key in targets and key not in source,"invalid or repeated key")
        need(int(a["root"])==7026 and int(a["bank_offset"])==7595997 and
             int(a["target"])==ids[targets[key]],"wrong row scope")
        v=tuple(int(a[f"depth_{i}"]) for i in range(1,10))
        need(v[0]==1 and min(v)>=0 and v[-1]==0,"not exact terminal zero")
        source[key]=v
for key,v in sorted(source.items()):
    dest=pairs[key]
    if dest in source:
        need(source[dest]==v,"independent replay counts disagree")
    else:
        print(7026,7595997,*dest,ids[targets[dest]],*v,sep="\t")
print("Verified 26 exact relabeling pairs, including all independent paired controls.",file=sys.stderr)
