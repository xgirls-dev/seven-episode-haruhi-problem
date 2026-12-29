#!/usr/bin/env python3
"""Derive exact U48 T3/2 third-singleton zeros by literal target collision.

Usage: bank13q0.tsv census48.txt cases.tsv
Each case row is a filtered second bank index. Output has exact third
coverage format; only literal third-target collisions are credited.
"""
import hashlib
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import sys

def need(ok,msg):
    if not ok: raise SystemExit(msg)
need(len(sys.argv)==4,"usage: bank census cases")
bank,census,cases=map(Path,sys.argv[1:])
need(hashlib.sha256(census.read_bytes()).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
need(census.read_text().splitlines()[5+7026]=="root 7026 7595997 0 0 0 1 5A5A5A5A5","wrong root")
with bank.open("rb") as f:
    need(hashlib.file_digest(f,"sha256").hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
states=list(permutations(range(7)))
def cyclic(s):
    i=s.index(0)
    return s[i:]+s[:i]
def expand(s,w,d,e):
    need(bool(w) and len(w)%2==1,"invalid block spelling")
    m={cyclic(s)}
    deficit=strands=0
    for i,op in enumerate(w):
        if i%2:
            need(op in ("A","B"),"bad seam")
            s=s[2:6]+((s[1],s[0],s[6]) if op=="A" else (s[1],s[6],s[0]))
            need(cyclic(s) not in m,"repeated seam class")
            m.add(cyclic(s))
        else:
            need(op in "012345","invalid O length")
            n=int(op);strands+=1;deficit+=5-n
            for _ in range(n):
                s=s[1:6]+(s[0],s[6])
                need(cyclic(s) not in m,"repeated O class")
                m.add(cyclic(s))
    need((deficit,5+2*deficit-strands)==(d,e),"wrong block resources")
    need(len(m)==30+11*d-6*e,"wrong block class count")
    return s,m
s,m=expand(tuple(range(7)),"5A5A5A5A5",0,0)
targets=[t for t in states if t[:3]==s[3:6] and
         all(len(set((s[:6]+t[3:6])[i:i+6]))<6 for i in (1,2))]
need(len(targets)==8 and targets[0]==states[864] and targets[2]==states[866],"wrong first bridge census")
# A third interval has one visited second child. Verify the literal
# second is disjoint and its exact resource profile can be followed by
# seven bank blocks (only a necessary resource condition is used).
wanted=set(map(int,cases.read_text().splitlines()))
need(bool(wanted) and all(0<=i<7954067 for i in wanted),"invalid second indices")
profiles=set();selected={};idx=0
with bank.open() as f:
    for line in f:
        d,e,q,r,_,w=line.split()
        d,e,q,r=map(int,(d,e,q,r))
        if d>48 or e>13 or q>0 or r:
            continue
        profiles.add((d,e))
        if idx in wanted:selected[idx]=(d,e,w)
        idx+=1
need(idx==7954067 and set(selected)==wanted,"wrong bank coverage")
reach={(0,0)}
for _ in range(7):
    reach={(a+d,b+e) for a,b in reach for d,e in profiles if a+d<=48 and b+e<=13}
def bridges(s,j):
    return [t for t in states if t[:6-j]==s[j:6] and
         all(len(set((s[:6]+t[6-j:6])[i:i+6]))<6 for i in range(1,j))]
count=0
for idx in sorted(wanted):
    d,e,w=selected[idx]
    need((48-d,13-e) in reach,"second resource infeasible")
    end,m2=expand(targets[2],w,d,e)
    need(m.isdisjoint(m2),"second block collision")
    occ=m|m2
    for j in (3,4):
        a=bridges(end,j)
        need(len(a)==(8 if j==3 else 44),"wrong third census")
        for k,t in enumerate(a):
            if cyclic(t) not in occ:continue
            key=k+(0 if j==3 else 8)
            # The fixed first and second form exactly one root and one
            # second visit, then the third bridge target is blocked.
            print(7026,7595997,3,2,866,idx,key,key+1,1,1,0,0,0,0,0,0,0,sep="\t")
            count+=1
print(f"Literal third-target collisions: {count} across {len(wanted)} second indices.",file=sys.stderr)
