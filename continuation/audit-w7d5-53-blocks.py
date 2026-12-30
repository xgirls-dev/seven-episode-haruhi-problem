#!/usr/bin/env python3
"""Reconcile disjoint kept-offset intervals for one first-target shard."""
from pathlib import Path
import sys
from w7d5_53_first_geometry import geometry,need
s,p,root,z=map(int,sys.argv[1:5]);k,choices,_=geometry(s,p,root,sys.argv[5])
need(0<=z<len(choices),"shard");j,t=choices[z]
bound=660263 if s==0 else 74481
rows={}
for path in sys.argv[6:]:
 active=None
 for line in Path(path).read_text().splitlines():
  parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
  if tag=="block-start":
   need(active is None and len(r)==7 and r[:5]==[root,k,z,j,t] and 0<=r[5]<r[6]<=bound,"start");active=r
  elif tag=="block-skip":
   need(active==r,"skip");active=None
  elif tag=="block-done":
   need(len(r)==13 and r[:7]==active and r[7]==1 and r[-1]==0 and min(r)>=0 and r[5] not in rows,"done")
   rows[r[5]]=r;active=None
  else:raise SystemExit("unexpected line "+line)
print("S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tlo\thi\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
cursor=0;total=0;gap=False
for lo,r in sorted(rows.items()):
 need(lo>=cursor,"overlapping intervals")
 if lo!=cursor:gap=True
 cursor=r[6];total+=r[6]-lo
 print(s,p,*r,sep="\t")
print(f"Exact offsets {total}/{bound}",file=sys.stderr)
if not gap and cursor==bound:
 totals=[1]+[sum(r[i] for r in rows.values()) for i in range(8,13)]
 print("Complete shard row:",s,p,root,k,z,j,t,*totals,sep="\t",file=sys.stderr)
