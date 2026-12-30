#!/usr/bin/env python3
"""Independent profile convolution and ordered reversal-normalized U55 census."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
bank=Path(sys.argv[1]);census=Path(sys.argv[2]);U=55;E=15;Q=5
p=Counter()
total=0
for line in bank.open():
 d,e,q,r,c,w=line.split();d,e,q,r=map(int,(d,e,q,r));total+=1
 assert r==0 and 0<=d<=U and 0<=e<=E and 0<=q<=Q
 p[d,e,q]+=1
# Bitset convolution: state (e,q) contains the set of possible deficits as bits.
tables=[{(0,0):1}];limit=(1<<(U+1))-1
profiles=defaultdict(list)
for d,e,q in p:profiles[e,q].append(d)
for _ in range(5):
 nxt=defaultdict(int)
 for (e,q),bits in tables[-1].items():
  for (a,b),ds in profiles.items():
   if e+a>E or q+b>Q:continue
   shifted=0
   for d in ds:shifted|=bits<<d
   nxt[e+a,q+b]|=shifted&limit
 tables.append(nxt)
def reachable(n,d,e,q):
 if min(d,e,q)<0:return False
 return any(tables[n].get((e,i),0)>>d&1 for i in range(q+1))
eligible={x for x in p if reachable(5,U-x[0],E-x[1],Q-x[2])}
rank={a:i for i,a in enumerate(sorted(eligible,key=lambda x:(p[x],x)),1)}
allowed={a for a in eligible if any(rank[a]<=rank[b] and reachable(4,U-a[0]-b[0],E-a[1]-b[1],Q-a[2]-b[2]) for b in eligible)}
rows=[];counts=Counter();i=0
for line in bank.open():
 d,e,q,r,c,w=line.split();d,e,q,r=map(int,(d,e,q,r));x=d,e,q
 if r or x not in eligible:continue
 counts[x]+=1
 if x in allowed:rows.append(f"root {len(rows)} {i} {d} {e} {q} {rank[x]} {w}")
 i+=1
assert counts==Counter({x:p[x] for x in eligible})
assert total==6016133 and i==6016133 and len(rows)==18871
lines=census.read_text().splitlines()
assert rows==lines[6:] and lines[:6]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312",f"bank {i}",f"root census {i} {len(rows)}"]
print("Independent U55 census matches",total,i,len(rows))
