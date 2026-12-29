#!/usr/bin/env python3
"""Derive T3/0 second-bank intervals from audited T3/1 intervals at root 7026.

The symbol relabeling preserves the literal root mask and maps first target 1
to target 0. Each bank index is a relative block spelling and resource profile,
so the relabeling preserves that index and all suffix constraints. A partial
source interval therefore maps to the very same half-open interval; no other
interval is credited. Any overlap with an independent destination row must
be exactly that row, with identical visit counts.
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

need(len(sys.argv)==4, "usage: census source-T3-1-second.tsv independent-T3-0-second.tsv")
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
need(pairs[3,1]==(3,0),"unexpected first pair")
def read(path,key):
    out={}
    end=0
    with Path(path).open() as f:
        for a in csv.DictReader(f,delimiter="\t"):
            need((int(a["root"]),int(a["bank_offset"]),int(a["bridge_weight"]),int(a["bridge_index"]),int(a["target"]))==(7026,7595997,3,key,ids[targets[3,key]]),"wrong row scope")
            lo,hi=int(a["second_lo"]),int(a["second_hi"])
            need(0<=end<=lo<hi<=7954067,"overlapping or invalid source intervals")
            end=hi
            v=tuple(int(a[f"depth_{i}"]) for i in range(1,10))
            need(v[0]==1 and min(v)>=0 and v[-1]==0,"not an exact terminal zero")
            out[lo,hi]=v
    return out
src,dst=read(sys.argv[2],1),read(sys.argv[3],0)
need(bool(src),"empty source")
controls=derived=0
for (lo,hi),v in src.items():
    overlaps=[k for k in dst if k[0]<hi and lo<k[1]]
    if overlaps:
        need(overlaps==[(lo,hi)] and dst[lo,hi]==v,"independent overlap disagrees")
        controls+=1
        continue
    print(7026,7595997,3,0,ids[targets[3,0]],lo,hi,*v,sep="\t")
    derived+=1
need(controls>=2,"two independent controls required")
print(f"Exact first-mask bijection: {controls} independent controls, {derived} new intervals.",file=sys.stderr)
