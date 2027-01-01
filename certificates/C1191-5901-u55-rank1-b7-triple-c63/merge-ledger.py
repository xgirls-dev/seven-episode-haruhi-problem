#!/usr/bin/env python3
"""Merge exact special-profile re-anchor rows, with a separate open census."""
import sys
from pathlib import Path
from collections import defaultdict
lo,hi,l2,h2,l3,h3,census,out,openfile,*ledgers=sys.argv[1:];lo,hi,l2,h2,l3,h3=map(int,(lo,hi,l2,h2,l3,h3));assert 1<=lo<=hi<l2<=h2<l3<=h3
raw=Path(census).read_text().splitlines()
assert raw[:5]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312","bank 6016133"]
rows=[s.split() for s in raw[6:]]
assert raw[5]==f"root census 6016133 {len(rows)}"
for i,t in enumerate(rows):assert len(t)==8 and t[0]=="root" and int(t[1])==i and int(t[6])>h3
head="pattern\tposition\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
done={}
for f in ledgers:
 lines=Path(f).read_text().splitlines();assert lines[0]==head
 for line in lines[1:]:
  r=tuple(map(int,line.split()));p,pos,i,k,*v=r
  assert p in (0,1) and pos in (0,1,2) and 0<=i<len(rows) and k==int(rows[i][2])
  assert len(v)==6 and v[0]==1 and v[-1]==0 and min(v)>=0
  key=p,pos,i
  if key in done:assert done[key]==r
  done[key]=r
with Path(out).open("w") as f:
 print(head,file=f)
 for key,r in sorted(done.items()):print(*r,sep="\t",file=f)
with Path(openfile).open("w") as f:
 print("pattern\tposition\troot\tkept_offset",file=f)
 for p in (0,1):
  for pos in (0,1,2):
   for i,r in enumerate(rows):
    if (p,pos,i) not in done:print(p,pos,i,r[2],sep="\t",file=f)
cnt=defaultdict(int)
for key in done:cnt[key[:2]]+=1
for p in (0,1):
 for pos in (0,1,2):print(p,pos,cnt[p,pos],file=sys.stderr)
print("exact",len(done),"remaining",6*len(rows)-len(done),file=sys.stderr)
