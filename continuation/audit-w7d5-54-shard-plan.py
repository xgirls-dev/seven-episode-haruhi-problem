#!/usr/bin/env python3
"""Validate a child shard-plan log; credit completed literal shards only."""
from pathlib import Path
from w7d5_54_first_geometry import geometry,need
import sys
p=int(sys.argv[1]);census,plan,log=sys.argv[2:5]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
need(wanted and all(len(x)==2 for x in wanted) and wanted==sorted(set(wanted)),"plan")
header="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
print(header)
pos=0;active=None;n=0
for line in Path(log).read_text().splitlines():
 parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
 if tag=="shard-start":
  need(active is None and len(r)==5 and pos<len(wanted) and (r[0],r[2])==wanted[pos],"started shard")
  k,choices,blocked,groups=geometry(p,r[0],census)
  need(r[1]==k and 0<=r[2]<len(choices) and tuple(r[3:5])==choices[r[2]],"literal first target")
  active=r;pos+=1
 elif tag=="shard-skip":
  need(active==r,"skip");active=None
 elif tag=="shard-done":
  need(active==r[:5] and len(r)==11 and r[5]==1 and r[-1]==0 and min(r)>=0,"done")
  print(0,p,*r,sep="\t");active=None;n+=1
 else:raise SystemExit("unexpected log "+line)
print(f"Exact {n} literal shards from {pos} of {len(wanted)} planned",file=sys.stderr)
