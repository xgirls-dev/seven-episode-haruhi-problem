#!/usr/bin/env python3
"""Reconstruct complete anchor hypotheses from exact representative shards."""
from pathlib import Path
from collections import defaultdict
from w7d5_anchor_first_geometry import geometry
import sys
census,selected,prefix=sys.argv[1:4];rows=defaultdict(dict)
shardhead="pattern\tposition\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
roothead="pattern\tposition\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
keys=[tuple(map(int,l.split())) for l in Path(selected).read_text().splitlines()]
assert keys==sorted(set(keys)) and all(p in (0,1) and pos in (0,1,2) for p,pos,i in keys)
keyset=set(keys)
for f in sys.argv[4:]:
 lines=Path(f).read_text().splitlines();assert lines[0]==shardhead
 for l in lines[1:]:
  r=list(map(int,l.split()));assert len(r)==13 and r[-6]==1 and r[-1]==0 and min(r)>=0
  p,pos,i,k,z,j,t=r[:7];key=(p,pos,i);assert key in keyset
  kk,ch,b,g=geometry(census,p,pos,i);assert k==kk and 0<=z<len(ch) and (j,t)==ch[z] and z in {grp[0] for grp in g}
  if z in rows[key]:assert rows[key][z]==r
  rows[key][z]=r
with open(prefix+'.reps.tsv','w') as rf,open(prefix+'.roots.tsv','w') as of,open(prefix+'.missing.txt','w') as mf:
 print(shardhead,file=rf);print(roothead,file=of)
 exact=total=closed=0
 for key in keys:
  p,pos,i=key;k,ch,b,g=geometry(census,p,pos,i)
  known=rows[key];v=[1,0,0,0,0,0];full=True
  for group in g:
   total+=1;z=group[0]
   if z not in known:print(*key,z,file=mf);full=False;continue
   r=known[z];print(*r,sep='\t',file=rf);exact+=1
   for j in range(1,6):v[j]+=len(group)*r[-6+j]
  if full:print(*key,k,*v,sep='\t',file=of);closed+=1
 print('representatives',exact,'of',total,'complete anchors',closed,'of',len(keys),file=sys.stderr)
