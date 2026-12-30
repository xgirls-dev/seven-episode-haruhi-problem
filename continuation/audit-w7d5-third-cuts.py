#!/usr/bin/env python3
"""Validate exact coverage of third-stage scheduling cuts; no proof credit."""
from pathlib import Path
import sys
p=int(sys.argv[1]);n=int(sys.argv[2]);jobs=[tuple(map(int,l.split())) for l in Path(sys.argv[3]).read_text().splitlines()]
assert p in (0,1) and jobs==sorted(set(jobs)) and all(0<=a<b<=n and lim>0 for i,z,k2,z2,a,b,lim in jobs)
assert all(x[:4]!=y[:4] or x[5]<=y[4] for x,y in zip(jobs,jobs[1:]))
rows=iter(Path(sys.argv[4]).read_text().splitlines())
for i,z,k2,z2,a,b,lim in jobs:
 cur=a;total=parts=0
 while cur<b:
  x=list(map(int,next(rows).split()));assert len(x)==8 and x[:5]==[p,i,z,k2,z2]
  lo,hi,c=x[5:];assert lo==cur and lo<hi<=b and 0<=c<=lim;cur=hi;total+=c;parts+=1
 print(p,i,z,k2,z2,a,b,parts,total,lim,sep='\t')
assert next(rows,None) is None
