#!/usr/bin/env python3
"""Independent literal first-target and interval checks for interior anchors."""
from collections import deque
from functools import lru_cache
from pathlib import Path
from w7d5_54_first_geometry import P,index,relative
import sys
@lru_cache(None)
def load(path):
 c=Path(path).read_text().splitlines();r=c[6:];assert int(c[5].split()[-1])==len(r);return r
@lru_cache(maxsize=1024)
def geometry(path,p,pos,i):
 line=load(path)[i].split();assert line[0]=="root" and int(line[1])==i
 k=int(line[2]);w=line[7];a=tuple(range(7))
 for c in w:
  if c=="A":a=tuple(a[j] for j in (2,3,4,5,1,0,6))
  elif c=="B":a=tuple(a[j] for j in (2,3,4,5,1,6,0))
  elif c=="q":a=a[1:]+a[:1]
  else:
   n=int(c);assert 0<=n<=5;a=a[n:6]+a[:n]+a[6:]
 if pos:a=(5,4,3,2,1,0,6)
 targets=[]
 for j in (3,5 if p==0 else 4):
  targets.extend((j,t) for t in sorted(index[tuple(a[x] for x in b)] for b in relative(j)))
 assert len(targets)==(304 if p==0 else 52)
 return k,targets
if __name__=="__main__":
 p,pos,mode=map(int,sys.argv[1:4]);census,plan,log=sys.argv[4:7]
 adapt="--adaptive" in sys.argv[7:];assert mode in (1,2) and pos in (0,1,2)
 wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
 assert wanted and wanted==sorted(set(wanted)) and all(len(x)==(4 if mode==2 else 2) for x in wanted)
 q=deque(wanted);active=None;n=0
 head="pattern\tposition\troot\tkept_offset\tshard\tjoin\ttarget"
 if mode==2:head+="\tstart\tstop"
 print(head+"\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
 for line in Path(log).read_text().splitlines():
  t=line.split();tag=t[0];r=list(map(int,t[1:]));prefix="anchor-block-" if mode==2 else "anchor-shard-";assert tag.startswith(prefix)
  if tag.endswith("-start"):
   assert active is None and q and len(r)==(9 if mode==2 else 7) and r[:2]==[p,pos]
   k,ch=geometry(census,p,pos,r[2]);assert r[3]==k and 0<=r[4]<len(ch) and tuple(r[5:7])==ch[r[4]]
   key=(r[2],r[4],r[7],r[8]) if mode==2 else (r[2],r[4]);assert key==q.popleft()
   active=r
  elif tag.endswith("-skip"):
   assert active==r;active=None
   if mode==2 and adapt and r[8]-r[7]>1:
    a,b=r[7:9];m=a+(b-a)//2;q.append((r[2],r[4],a,m));q.append((r[2],r[4],m,b))
  elif tag.endswith("-done"):
   assert active==r[:-6] and r[-6]==1 and r[-1]==0 and min(r)>=0
   print(*r,sep="\t");active=None;n+=1
  else:raise SystemExit("unexpected log "+line)
 print("exact",n,"queued not started",len(q),file=sys.stderr)
