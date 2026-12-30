#!/usr/bin/env python3
"""Preserve scheduling cut boundaries across capped replays; no proof credit."""
from collections import defaultdict
from pathlib import Path
from bisect import bisect_left,bisect_right
import sys
p=int(sys.argv[1]);bankcount=int(sys.argv[2]);gaps=Path(sys.argv[3]);known=Path(sys.argv[4]) # audited completed interval rows from this pass
# Optional cut files (six columns) and history logs of previously attempted intervals.
# Hints only determine cut boundaries, never subtract coverage.
targets=defaultdict(list)
for l in gaps.read_text().splitlines():
 r,z,a,b=map(int,l.split());assert 0<=a<b<=bankcount;targets[r,z].append((a,b))
boundaries=defaultdict(set);completed=defaultdict(list)
for l in known.read_text().splitlines()[1:]:
 x=list(map(int,l.split()));assert len(x)==15 and x[0]==0 and x[1]==p and x[-6]==1 and x[-1]==0
 r,z,a,b=x[2],x[4],x[7],x[8];assert 0<=a<b<=bankcount
 completed[r,z].append((a,b))
for name in sys.argv[5:]:
 f=Path(name)
 for l in f.read_text().splitlines():
  t=l.split()
  if not t:continue
  if t[0] in ('block-start','block-skip','block-done'):
   x=list(map(int,t[1:]));r,z,a,b=x[0],x[2],x[5],x[6]
   if (r,z) not in targets:continue
   assert 0<=a<b<=bankcount;boundaries[r,z].update([a,b])
   if t[0]=='block-skip' and b-a>1:boundaries[r,z].add(a+(b-a)//2)
  elif len(t)==6 and t[0].isdigit():
   pp,r,z,a,b,c=map(int,t)
   if pp==p and (r,z) in targets:
    assert 0<=a<b<=bankcount;boundaries[r,z].update([a,b])
  else:raise ValueError('unrecognized cut hint '+l)
assert set(completed)<=set(targets)
rows=0;total=0
for key,ls in sorted(targets.items()):
 assert ls==sorted(ls) and all(ls[i][1]<=ls[i+1][0] for i in range(len(ls)-1))
 done=sorted(completed.get(key,[]));assert all(done[i][1]<=done[i+1][0] for i in range(len(done)-1))
 cuts=sorted(boundaries[key]);credit=0
 for a,b in ls:
  ds=[(lo,hi) for lo,hi in done if lo<b and a<hi]
  assert all(a<=lo<hi<=b for lo,hi in ds)
  cur=a
  for lo,hi in ds+[(b,b)]:
   assert cur<=lo
   if cur<lo:
    inner=cuts[bisect_right(cuts,cur):bisect_left(cuts,lo)]
    pts=[cur]+inner+[lo]
    for x,y in zip(pts,pts[1:]):print(*key,x,y);rows+=1;total+=y-x
   credit+=hi-lo;cur=hi
 assert credit==sum(b-a for a,b in done)
 # The cuts do not change the exact uncovered offset total.
 assert credit<=sum(b-a for a,b in ls)
assert total+sum(b-a for ls in completed.values() for a,b in ls)==sum(b-a for ls in targets.values() for a,b in ls)
print('remaining intervals',rows,'offset slots',total,file=sys.stderr)
