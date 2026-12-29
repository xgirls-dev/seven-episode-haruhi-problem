#!/usr/bin/env python3
"""Derive exact third-choice rows for U48 root 7026, T4/38, second 7595997.

Inputs: pinned bank13q0.tsv, pinned census48.txt, exact third coverage TSV.
The output contains only missing rows related to audited singleton choices
by a global symbol relabeling. It does not certify an interrupted search.
"""
import csv
import hashlib
from itertools import permutations
from pathlib import Path
import sys

def need(ok, msg):
    if not ok:
        raise SystemExit(msg)

need(len(sys.argv)==4, "usage: bank census exact-third.tsv")
bank,census,ledger=map(Path,sys.argv[1:])
need(hashlib.sha256(census.read_bytes()).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
with bank.open("rb") as stream:
    need(hashlib.file_digest(stream,"sha256").hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
need(census.read_text().splitlines()[5+7026]=="root 7026 7595997 0 0 0 1 5A5A5A5A5","wrong root")
states=list(permutations(range(7)))
def cyclic(s):
    k=s.index(0)
    return s[k:]+s[:k]
def expand(s,w):
    m={cyclic(s)}
    for op in w:
        if op=="A":
            s=s[2:6]+(s[1],s[0],s[6])
            need(cyclic(s) not in m,"repeat")
            m.add(cyclic(s))
        else:
            need(op in "012345","unexpected spelling")
            for _ in range(int(op)):
                s=s[1:6]+(s[0],s[6])
                need(cyclic(s) not in m,"repeat")
                m.add(cyclic(s))
    return s,m
def targets(s,j):
    return [t for t in states if t[:6-j]==s[j:6] and all(len(set((s[:6]+t[6-j:6])[a:a+6]))<6 for a in range(1,j))]
s,m=expand(tuple(range(7)),"5A5A5A5A5")
a=targets(s,4)
need(len(a)==44 and a[38]==states[1734],"wrong first target")
# Both bank offsets are the same spelling. Validate the filtered offset
# against the literal bank rather than assuming its resource profile.
idx=0
with bank.open() as f:
    for l in f:
        d,e,q,r,_,w=l.split()
        d,e,q,r=map(int,(d,e,q,r))
        if d>48 or e>13 or q>0 or r:
            continue
        if idx==7595997:
            need((d,e,q,w)==(0,0,0,"5A5A5A5A5"),"wrong second block")
        idx+=1
need(idx==7954067,"wrong filtered bank count")
s,m2=expand(a[38],"5A5A5A5A5")
need(len(m)==len(m2)==30 and m.isdisjoint(m2),"invalid mask")
m|=m2
a=targets(s,3)
need(len(a)==8,"wrong third census")
pairs=[(0,1),(2,3),(4,6),(5,7)]
for i,j in pairs:
    relabel=dict(zip(a[i],a[j]))
    need({cyclic(tuple(relabel[v] for v in c)) for c in m}==m,"mask differs")
    need((cyclic(a[i]) in m)==(cyclic(a[j]) in m),"blocked flag differs")
# Because there is no T4 left and no other change to the resource
# counters or fixed rank floor, relabeling bijects every suffix.
rows={}
with ledger.open() as f:
    for row in csv.DictReader(f,delimiter="\t"):
        pre=[int(row[k]) for k in ("root","bank_offset","bridge_weight","bridge_index","target","second_index")]
        need(pre==[7026,7595997,4,38,1734,7595997],"wrong row scope")
        lo,hi=int(row["third_lo"]),int(row["third_hi"])
        v=tuple(int(row[f"depth_{i}"]) for i in range(1,10))
        need(0<=lo<hi<=52 and v[:2]==(1,1) and min(v)>=0 and v[-1]==0,"nonexact row")
        if hi==lo+1 and lo<8:
            need(lo not in rows,"duplicate row")
            rows[lo]=v
for i,j in pairs:
    if i in rows and j in rows:
        need(rows[i]==rows[j],"independent counts disagree")
    elif i in rows or j in rows:
        source,dest=(i,j) if i in rows else (j,i)
        print(7026,7595997,4,38,1734,7595997,dest,dest+1,*rows[source],sep="\t")
print("Verified all four third-join relabeling pairs.",file=sys.stderr)
