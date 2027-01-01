#!/usr/bin/env python3
"""Audit disjoint exact intervals and reconcile complete anchor representative shards."""
from pathlib import Path
from collections import defaultdict
from w7d5_anchor_first_geometry import geometry
import sys
census,bank,selected,prefix=sys.argv[1:5];n=int(bank);data=defaultdict(dict)
head='pattern\tposition\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6'
shardhead='pattern\tposition\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6'
keys=[tuple(map(int,l.split())) for l in Path(selected).read_text().splitlines()]
assert keys==sorted(set(keys));keyset=set(keys)
for f in sys.argv[5:]:
 ls=Path(f).read_text().splitlines();assert ls[0]==head
 for l in ls[1:]:
  row=list(map(int,l.split()));assert len(row)==15 and row[-6]==1 and row[-1]==0 and min(row)>=0
  p,pos,i,k,z,j,t,a,b=row[:9];key=(p,pos,i,z);assert key in keyset and 0<=a<b<=n
  kk,ch,blocked,groups=geometry(census,p,pos,i)
  assert k==kk and z in {g[0] for g in groups} and (j,t)==ch[z]
  if (a,b) in data[key]:assert data[key][a,b]==row
  data[key][a,b]=row
with open(prefix+'.intervals.tsv','w') as bf,open(prefix+'.shards.tsv','w') as sf,open(prefix+'.missing.txt','w') as mf:
 print(head,file=bf);print(shardhead,file=sf)
 total=exact=closed=0
 for p,pos,i,z in keys:
  k,ch,b,g=geometry(census,p,pos,i);assert z in {grp[0] for grp in g};j,t=ch[z]
  v=[1,0,0,0,0,0];prev=0;full=True
  for (a,b),row in sorted(data[p,pos,i,z].items()):
   assert prev<=a
   if prev<a:print(p,pos,i,z,prev,a,file=mf);full=False
   prev=b;exact+=1;total+=b-a
   print(*row,sep='\t',file=bf)
   for l in range(1,6):v[l]+=row[-6+l]
  if prev<n:print(p,pos,i,z,prev,n,file=mf);full=False
  if full:print(p,pos,i,k,z,j,t,*v,sep='\t',file=sf);closed+=1
 print('exact intervals',exact,'offset slots',total,'of',len(keys)*n,'closed representatives',closed,'of',len(keys),file=sys.stderr)
