#!/usr/bin/env python3
"""Independently enumerate every first long-join target and audit completed shard rows."""
import sys
from pathlib import Path
from itertools import permutations
def need(ok,msg):
 if not ok:raise SystemExit(msg)
s,p,root=map(int,sys.argv[1:4])
lines=Path(sys.argv[4]).read_text().splitlines()[6:]
need(s in (0,1) and p in (0,1) and len(lines)==(5188 if s==0 else 1142) and 0<=root<len(lines),"census")
tag,i,k,d,e,q,rank,w=lines[root].split()
k=int(k);need(tag=="root" and int(i)==root,"root")
a=tuple(range(7))
for c in w:
 if c=="A":a=(a[2],a[3],a[4],a[5],a[1],a[0],a[6])
 elif c=="B":a=(a[2],a[3],a[4],a[5],a[1],a[6],a[0])
 elif c=="q":a=a[1:]+a[:1]
 else:
  n=int(c);need(0<=n<=5,"digit");a=a[n:6]+a[:n]+a[6:]
choices=[]
perms=list(permutations(range(7)))
for j in (3,5 if p==0 else 4):
 for t,b in enumerate(perms):
  if b[:6-j]!=a[j:6]:continue
  word=a[:6]+b[6-j:6]
  if any(len(set(word[cut:cut+6]))==6 for cut in range(1,j)):continue
  choices.append((j,t))
need(len(choices)==(304 if p==0 else 52) and len(set(choices))==len(choices),"choice census")
rows={}
for path in sys.argv[5:]:
 active=None
 for line in Path(path).read_text().splitlines():
  parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
  if tag=="shard-start":
   need(active is None and len(r)==5 and r[:2]==[root,k] and 0<=r[2]<len(choices) and tuple(r[3:5])==choices[r[2]],"start")
   active=r
  elif tag=="shard-skip":
   need(active==r,"skip");active=None
  elif tag=="shard-done":
   need(len(r)==11 and r[:5]==active and r[5]==1 and r[-1]==0 and min(r)>=0 and r[2] not in rows,"done")
   rows[r[2]]=r;active=None
  else:raise SystemExit("unexpected output "+line)
print("S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
for _,r in sorted(rows.items()):print(s,p,*r,sep="\t")
print(f"Exact shards {len(rows)}/{len(choices)}",file=sys.stderr)
if len(rows)==len(choices):
 totals=[1]+[sum(r[i] for r in rows.values()) for i in range(6,11)]
 print("Complete root row:",s,p,root,k,*totals,sep="\t",file=sys.stderr)
