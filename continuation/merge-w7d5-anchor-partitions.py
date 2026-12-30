#!/usr/bin/env python3
"""Reconcile completed anchor shard or interval rows, never credit a gap."""
from pathlib import Path
from collections import defaultdict
from runpy import run_path
geometry=run_path(str(Path(__file__).with_name('audit-w7d5-anchor-partition.py')))['geometry']
import sys
# Module's public repository filename uses a hyphen; import via underscored alias.
mode=int(sys.argv[1]);census=sys.argv[2];bankcount=int(sys.argv[3]);data=defaultdict(dict);head=None
for f in sys.argv[4:]:
 lines=Path(f).read_text().splitlines()
 if head is None:head=lines[0]
 assert head==lines[0]
 for l in lines[1:]:
  r=list(map(int,l.split()));p,pos,i,k,z,j,t=r[:7];assert p in(0,1) and pos in(0,1,2) and r[-6]==1 and r[-1]==0
  kk,ch=geometry(census,p,pos,i);assert k==kk and 0<=z<len(ch) and tuple(r[5:7])==ch[z]
  if mode==2:
   assert len(r)==15 and 0<=r[7]<r[8]<=bankcount
   key=(p,pos,i,k,z,j,t);sub=tuple(r[7:9])
  else:
   assert len(r)==13;key=(p,pos,i,k);sub=z
  if sub in data[key]:assert data[key][sub]==r
  data[key][sub]=r
if mode==2:
 print("pattern\tposition\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
 for key,rows in sorted(data.items()):
  prev=0;full=True;v=[1,0,0,0,0,0]
  for (a,b),r in sorted(rows.items()):
   assert prev<=a
   if prev<a:full=False
   prev=b
   for j in range(1,6):v[j]+=r[-6+j]
  if full and prev==bankcount:print(*key,*v,sep="\t")
else:
 print("pattern\tposition\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
 for key,rows in sorted(data.items()):
  p,pos,i,k=key;_,ch=geometry(census,p,pos,i)
  if len(rows)==len(ch):
   v=[1]+[sum(r[-6+j] for r in rows.values()) for j in range(1,6)]
   print(*key,*v,sep="\t")
