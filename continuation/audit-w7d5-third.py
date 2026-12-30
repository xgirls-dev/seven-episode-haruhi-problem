#!/usr/bin/env python3
"""Independent literal second-target audit for singleton first-block subdivisions."""
from collections import deque
from pathlib import Path
from w7d5_third_geometry import geometry
import sys
p=int(sys.argv[1]);census,bank,n,plan,log=sys.argv[2:7];n=int(n);adapt='--adaptive' in sys.argv[7:]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
assert wanted==sorted(set(wanted))
q=deque(wanted);active=None
print('pattern\troot\troot_offset\tfirst_shard\tfirst_join\tfirst_target\tfirst_block\tsecond_shard\tsecond_join\tsecond_target\tsecond_count\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6')
for line in Path(log).read_text().splitlines():
 t=line.split();tag=t[0];r=list(map(int,t[1:]))
 if tag=='third-start':
  assert active is None and len(r)==12 and q
  i,k,z,j,t,k2,z2,j2,t2,count,a,b=r
  assert q.popleft()==(i,z,k2,z2,a,b) and 0<=a<b<=n
  kk,jj,tt,ch=geometry(census,bank,p,i,z,k2)
  assert (k,j,t)==(kk,jj,tt) and count==len(ch) and ch[z2]==(j2,t2)
  active=r
 elif tag=='third-skip':
  assert active==r;active=None
  i,k,z,j,t,k2,z2,j2,t2,count,a,b=r
  if adapt and b-a>1:
   m=a+(b-a)//2;q.extend([(i,z,k2,z2,a,m),(i,z,k2,z2,m,b)])
 elif tag=='third-done':
  assert active==r[:-6] and r[-6:-4]==[1,1] and r[-1]==0;active=None;print(p,*r,sep='\t')
 else:raise ValueError(tag)
