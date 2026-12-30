#!/usr/bin/env python3
"""Validate exact block-offset slices; only completed zero-terminal rows."""
from pathlib import Path
from w7d5_54_first_geometry import geometry,need
import sys
from collections import deque
p=int(sys.argv[1]);census,plan,log=sys.argv[2:5]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
need(wanted and all(len(x)==4 for x in wanted) and wanted==sorted(set(wanted)),"plan")
for a,b in zip(wanted,wanted[1:]):
 if a[:2]==b[:2]:need(a[3]<=b[2],"overlap")
header="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
print(header)
if "--target-priority" in sys.argv[5:]:
 from collections import defaultdict
 counts=defaultdict(int); widths=defaultdict(int)
 for i,z,a,b in wanted:
  counts[i,z]+=1; widths[i,z]+=b-a
 wanted=sorted(wanted,key=lambda x:(counts[x[:2]],widths[x[:2]],x[0],x[1],x[2],x[3]))
queue=deque(wanted);pos=0;active=None;n=0
for line in Path(log).read_text().splitlines():
 parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
 if tag=="block-start":
  need(active is None and len(r)==7 and bool(queue) and (r[0],r[2],r[5],r[6])==queue[0],"started interval")
  k,ch,_,_=geometry(p,r[0],census)
  need(r[1]==k and 0<=r[2]<len(ch) and tuple(r[3:5])==ch[r[2]] and 0<=r[5]<r[6]<=2116749,"literal first target and range")
  active=r;pos+=1;queue.popleft()
 elif tag=="block-skip":
  need(active==r,"skip");active=None
  i,z,a,b=r[0],r[2],r[5],r[6]
  if b-a>1:
   mid=a+(b-a)//2;queue.append((i,z,a,mid));queue.append((i,z,mid,b))
 elif tag=="block-done":
  need(active==r[:7] and len(r)==13 and r[7]==1 and r[-1]==0 and min(r)>=0,"done")
  print(0,p,*r,sep="\t");active=None;n+=1
 else:raise SystemExit("unexpected log "+line)
print(f"Exact {n} literal intervals from {pos} attempted; {len(queue)} adaptive queue items not started",file=sys.stderr)
