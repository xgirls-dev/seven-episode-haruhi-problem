#!/usr/bin/env python3
"""Reconcile a complete or partial exact block-offset interval partition."""
from pathlib import Path
from collections import defaultdict
from w7d5_54_first_geometry import geometry,need
import sys
p=int(sys.argv[1]);census=sys.argv[2];want=Path(sys.argv[3]);prefix=Path(sys.argv[4])
wanted=[tuple(map(int,l.split())) for l in want.read_text().splitlines()]
need(wanted and wanted==sorted(set(wanted)) and all(len(x)==2 for x in wanted),"shard target set")
targets=set(wanted);rows=defaultdict(dict)
head="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
outhead="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
for path in sys.argv[5:]:
 lines=Path(path).read_text().splitlines();need(lines[0]==head,"header")
 for line in lines[1:]:
  r=list(map(int,line.split()))
  need(len(r)==15 and r[:2]==[0,p] and (r[2],r[4]) in targets and r[9]==1 and r[-1]==0 and min(r)>=0,"interval row")
  k,ch,_,_=geometry(p,r[2],census)
  need(r[3]==k and 0<=r[4]<len(ch) and tuple(r[5:7])==ch[r[4]] and 0<=r[7]<r[8]<=2116749,"interval geometry")
  key=(r[2],r[4]);interval=tuple(r[7:9])
  if interval in rows[key]:need(rows[key][interval]==r,"duplicate mismatch")
  rows[key][interval]=r
covered=complete=intervals=0
with prefix.with_suffix(".intervals.tsv").open("w") as out,prefix.with_suffix(".shards.tsv").open("w") as shard,prefix.with_suffix(".missing-plan.txt").open("w") as missing:
 print(head,file=out);print(outhead,file=shard)
 for root,z in wanted:
  k,ch,_,_=geometry(p,root,census)
  prev=0;full=True;vv=[1,0,0,0,0,0]
  for (a,b),r in sorted(rows[root,z].items()):
   need(prev<=a,"overlapping intervals")
   if prev<a:print(root,z,prev,a,file=missing);full=False
   print(*r,sep="\t",file=out);covered+=b-a;intervals+=1;prev=b
   for i in range(1,6):vv[i]+=r[9+i]
  if prev<2116749:print(root,z,prev,2116749,file=missing);full=False
  if full:print(0,p,root,k,z,*ch[z],*vv,sep="\t",file=shard);complete+=1
print("exact intervals",intervals,"offset slots",covered,"of",len(wanted)*2116749,"complete shards",complete,"of",len(wanted),file=sys.stderr)
