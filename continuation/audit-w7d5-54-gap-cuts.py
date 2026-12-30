#!/usr/bin/env python3
"""Check candidate-balanced scheduling cuts cover precisely each input gap."""
from pathlib import Path
import sys
jobs=[tuple(map(int,l.split())) for l in Path(sys.argv[1]).read_text().splitlines()]
assert jobs==sorted(set(jobs)) and all(p in (0,1) and 0<=r<8907 and 0<=z<(304 if p==0 else 52) and 0<=a<b<=2116749 and lim>0 for p,r,z,a,b,lim in jobs)
assert all(x[:3]!=y[:3] or x[4]<=y[3] for x,y in zip(jobs,jobs[1:]))
out=iter(Path(sys.argv[2]).read_text().splitlines())
for p,r,z,a,b,lim in jobs:
 cur=a;n=0;parts=0
 while cur<b:
  row=list(map(int,next(out).split()));assert len(row)==6 and row[:3]==[p,r,z]
  lo,hi,c=row[3:];assert lo==cur and lo<hi<=b and 0<=c<=lim
  cur=hi;n+=c;parts+=1
 print(p,r,z,a,b,parts,n,lim,sep="\t")
assert next(out,None) is None
