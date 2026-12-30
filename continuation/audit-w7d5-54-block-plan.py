#!/usr/bin/env python3
"""Validate exact block-offset slices; only completed zero-terminal rows."""
from pathlib import Path
from w7d5_54_first_geometry import geometry,need
import sys
p=int(sys.argv[1]);census,plan,log=sys.argv[2:5]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
need(wanted and all(len(x)==4 for x in wanted) and wanted==sorted(set(wanted)),"plan")
for a,b in zip(wanted,wanted[1:]):
 if a[:2]==b[:2]:need(a[3]<=b[2],"overlap")
header="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
print(header)
pos=0;active=None;n=0
for line in Path(log).read_text().splitlines():
 parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
 if tag=="block-start":
  need(active is None and len(r)==7 and pos<len(wanted) and (r[0],r[2],r[5],r[6])==wanted[pos],"started interval")
  k,ch,_,_=geometry(p,r[0],census)
  need(r[1]==k and 0<=r[2]<len(ch) and tuple(r[3:5])==ch[r[2]] and 0<=r[5]<r[6]<=2116749,"literal first target and range")
  active=r;pos+=1
 elif tag=="block-skip":
  need(active==r,"skip");active=None
 elif tag=="block-done":
  need(active==r[:7] and len(r)==13 and r[7]==1 and r[-1]==0 and min(r)>=0,"done")
  print(0,p,*r,sep="\t");active=None;n+=1
 else:raise SystemExit("unexpected log "+line)
print(f"Exact {n} literal intervals from {pos} of {len(wanted)} planned",file=sys.stderr)
