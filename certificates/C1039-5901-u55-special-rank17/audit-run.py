#!/usr/bin/env python3
"""Audit direct anchor hypotheses against the complete ordered census."""
from pathlib import Path
import sys
c=Path(sys.argv[1]).read_text().splitlines();rows=c[6:]
assert c[5].split()[-1]==str(len(rows))
offsets=[]
for i,line in enumerate(rows):
 t=line.split();assert t[0]=="root" and int(t[1])==i;offsets.append(int(t[2]))
head="pattern\tposition\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
done={};assigned=set()
for l in Path(sys.argv[2]).read_text().splitlines():
 p,pos,budget,listpath,log,out=l.split();p,pos,budget=map(int,(p,pos,budget))
 roots=list(map(int,Path(listpath).read_text().splitlines()))
 assert roots and roots==sorted(set(roots)) and 0<=roots[0]<=roots[-1]<len(rows)
 assert p in (0,1) and 0<=pos<=2 and budget>=0
 assert not (assigned&{(p,pos,i) for i in roots})
 assigned.update((p,pos,i) for i in roots)
 active=None;start=0
 for line in Path(log).read_text().splitlines():
  t=line.split();tag=t[0];r=list(map(int,t[1:]))
  if tag=="anchor-start":
   assert active is None and start<len(roots) and r==[p,pos,roots[start],offsets[roots[start]]]
   active=r;start+=1
  elif tag=="anchor-skip":
   assert active==r;active=None
  elif tag=="anchor-done":
   assert active==r[:4] and len(r)==10 and r[4]==1 and r[-1]==0 and min(r)>=0 and tuple(r[:3]) not in done
   done[tuple(r[:3])]=r;active=None
  else:raise SystemExit("unexpected log: "+line)
print(head)
for key,result in sorted(done.items()):print(*result,sep="\t")
print("exact",len(done),"of assigned",len(assigned),"of all",len(rows)*6,file=sys.stderr)
