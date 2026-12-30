#!/usr/bin/env python3
"""Retain exact third-stage pending offset cover; cuts and caps are scheduling hints only."""
from pathlib import Path
from collections import defaultdict
from bisect import bisect_left,bisect_right
import sys
p=int(sys.argv[1]);n=int(sys.argv[2]);missing=Path(sys.argv[3]);gaps=defaultdict(list);bounds=defaultdict(set)
for l in missing.read_text().splitlines():
 pp,i,z,k2,z2,a,b=map(int,l.split())
 if pp==p:
  assert 0<=a<b<=n;gaps[i,z,k2,z2].append((a,b))
for path in sys.argv[4:]:
 f=Path(path)
 for l in f.read_text().splitlines():
  t=l.split()
  if not t:continue
  if t[0] in ('third-start','third-skip','third-done'):
   r=list(map(int,t[1:]));key=(r[0],r[2],r[5],r[6]);a,b=r[10:12]
   if key not in gaps:continue
   assert 0<=a<b<=n;bounds[key].update((a,b))
   if t[0]=='third-skip' and b-a>1:bounds[key].add(a+(b-a)//2)
  elif len(t)==8 and t[0].isdigit():
   pp,i,z,k2,z2,a,b,c=map(int,t);key=(i,z,k2,z2)
   if pp==p and key in gaps:
    assert 0<=a<b<=n;bounds[key].update((a,b))
  else:raise ValueError(l)
count=slots=0
for key,ls in sorted(gaps.items()):
 assert ls==sorted(ls) and all(x[1]<=y[0] for x,y in zip(ls,ls[1:]))
 pts=sorted(bounds[key])
 for a,b in ls:
  cuts=[a]+pts[bisect_right(pts,a):bisect_left(pts,b)]+[b]
  for x,y in zip(cuts,cuts[1:]):print(*key,x,y);slots+=y-x;count+=1
assert slots==sum(b-a for ls in gaps.values() for a,b in ls)
print('exact uncovered slots',slots,'in',count,'scheduling intervals',file=sys.stderr)
