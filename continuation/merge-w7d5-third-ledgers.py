#!/usr/bin/env python3
"""Reconcile exact third-stage interval rows and certify only full singleton first blocks."""
from pathlib import Path
from collections import defaultdict
from w7d5_third_geometry import geometry
import sys
census,bank,n,selected,prefix,*files=sys.argv[1:];n=int(n)
keys=[tuple(map(int,l.split())) for l in Path(selected).read_text().splitlines()]
assert keys==sorted(set(keys)) and all(p in (0,1) for p,i,z,k2 in keys)
keyset=set(keys);rows=defaultdict(lambda:defaultdict(dict))
head='pattern\troot\troot_offset\tfirst_shard\tfirst_join\tfirst_target\tfirst_block\tsecond_shard\tsecond_join\tsecond_target\tsecond_count\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6'
fullhead='S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6'
for f in files:
 ls=Path(f).read_text().splitlines();assert ls[0]==head
 for l in ls[1:]:
  r=list(map(int,l.split()));assert len(r)==19 and r[-6:-4]==[1,1] and r[-1]==0 and min(r)>=0
  p,i,k,z,j,t,k2,z2,j2,t2,count,a,b=r[:13];key=(p,i,z,k2);assert key in keyset
  kk,jj,tt,ch=geometry(census,bank,p,i,z,k2)
  assert (k,j,t,count)==(kk,jj,tt,len(ch)) and 0<=z2<count and ch[z2]==(j2,t2) and 0<=a<b<=n
  if (a,b) in rows[key][z2]:assert rows[key][z2][a,b]==r
  rows[key][z2][a,b]=r
exact=closed=slots=total=0
with open(prefix+'.intervals.tsv','w') as bf,open(prefix+'.blocks.tsv','w') as sf,open(prefix+'.missing.txt','w') as mf:
 print(head,file=bf);print(fullhead,file=sf)
 for key in keys:
  p,i,z,k2=key;k,j,t,ch=geometry(census,bank,p,i,z,k2);count=len(ch);total+=count*n
  v=[1,1,0,0,0,0];full=True;by=rows[key]
  for z2 in range(count):
   prev=0
   for (a,b),r in sorted(by[z2].items()):
    assert prev<=a
    if prev<a:print(p,i,z,k2,z2,prev,a,file=mf);full=False
    prev=b;exact+=1;slots+=b-a;print(*r,sep='\t',file=bf)
    for j2 in range(2,6):v[j2]+=r[-6+j2]
   if prev<n:print(p,i,z,k2,z2,prev,n,file=mf);full=False
  if full:print(0,p,i,k,z,j,t,k2,k2+1,*v,sep='\t',file=sf);closed+=1
print('exact intervals',exact,'offset slots',slots,'of',total,'closed singleton blocks',closed,'of',len(keys),file=sys.stderr)
