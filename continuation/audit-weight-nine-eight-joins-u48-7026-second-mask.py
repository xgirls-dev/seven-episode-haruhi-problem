#!/usr/bin/env python3
"""Derive exact U48 second-singleton zeros by literal cyclic-class collision.

Usage: bank13q0.tsv census48.txt cases.tsv
Each case row consists of T3 first-choice key (0 or 2) and a filtered
bank index. Output has exact second-coverage row format. A row is emitted
ONLY when the literal occupied root classes intersect the second block.
No resource-only or untested equivalence inference is used.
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
needed=defaultdict(list)
seen=set()
for line in cases.read_text().splitlines():
    row=list(map(int,line.split()))
    need(len(row)==2,"invalid case")
    k,i=row
    need(k in (0,2) and 0<=i<7954067 and (k,i) not in seen,"duplicate/out-of-scope case")
    seen.add((k,i));needed[i].append(k)
need(bool(seen),"empty cases")
idx=0
found=[]
with bank.open() as f:
    for line in f:
        d,e,q,r,_,w=line.split()
        d,e,q,r=map(int,(d,e,q,r))
        if d>48 or e>13 or q>0 or r:
            continue
        if idx in needed:
            for k in needed[idx]:
                _,m2=expand(targets[k],w,d,e)
                # DFS tests the second template against occupied root
                # classes before the child is counted. Even if the bank
                # entry fails resource feasibility earlier, its second
                # singleton contributes one root visit and no child.
                if not m.isdisjoint(m2):
                    found.append((k,idx))
        idx+=1
need(idx==7954067,"wrong filtered bank count")
for k,i in sorted(found):
    print(7026,7595997,3,k,states.index(targets[k]),i,i+1,1,0,0,0,0,0,0,0,0,sep="\t")
print(f"Literal mask collisions: {len(found)}/{len(seen)} cases.",file=sys.stderr)
