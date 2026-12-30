#!/usr/bin/env python3
"""Merge exact representative shards; derive only blocked/identical-mask choices."""
from pathlib import Path
from collections import defaultdict
from w7d5_54_first_geometry import geometry,need
import sys
p=int(sys.argv[1]);census=sys.argv[2];rootlist=Path(sys.argv[3]);prefix=Path(sys.argv[4])
roots=list(map(int,rootlist.read_text().splitlines()));need(roots==sorted(set(roots)),"root list")
allowed=set(roots);rows=defaultdict(dict)
head="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
for path in sys.argv[5:]:
 lines=Path(path).read_text().splitlines();need(lines[0]==head,"header")
 for line in lines[1:]:
  r=list(map(int,line.split()))
  need(len(r)==13 and r[:2]==[0,p] and r[2] in allowed and r[7]==1 and r[-1]==0 and min(r)>=0,"shard row")
  k,ch,b,g=geometry(p,r[2],census)
  need(r[3]==k and 0<=r[4]<len(ch) and tuple(r[5:7])==ch[r[4]],"shard geometry")
  if r[4] in rows[r[2]]:need(rows[r[2]][r[4]]==r,"duplicate mismatch")
  rows[r[2]][r[4]]=r
roothead="S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
done=literal=closed=total=0
with prefix.with_suffix(".direct.tsv").open("w") as direct,prefix.with_suffix(".roots.tsv").open("w") as rootfile,prefix.with_suffix(".missing-plan.txt").open("w") as missing:
 print(head,file=direct);print(roothead,file=rootfile)
 for root in roots:
  k,choices,blocked,groups=geometry(p,root,census)
  r=rows[root];literal+=len(r);total+=len(choices)
  for z,v in sorted(r.items()):print(*v,sep="\t",file=direct)
  full=dict(r)
  for z in blocked:
   expected=[0,p,root,k,z,*choices[z],1,0,0,0,0,0]
   if z in full:need(full[z]==expected,"blocked shard mismatch")
   full[z]=expected
  for g in groups:
   known=[z for z in g if z in full]
   if not known:
    print(root,g[0],file=missing);continue
   v=full[known[0]][7:]
   need(all(full[z][7:]==v for z in known),"equal normalized target mismatch")
   for z in g:full[z]=[0,p,root,k,z,*choices[z],*v]
  done+=len(full)
  if len(full)==len(choices):
   closed+=1;v=[1]+[sum(r[i] for r in full.values()) for i in range(8,13)]
   print(0,p,root,k,*v,sep="\t",file=rootfile)
print("literal",literal,"covered",done,"of",total,"whole roots",closed,"of",len(roots),file=sys.stderr)
