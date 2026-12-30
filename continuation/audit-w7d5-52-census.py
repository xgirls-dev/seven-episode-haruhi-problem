"""Independent profile eligibility and ordered reversal-normalized U52 census."""
from collections import Counter
from pathlib import Path
from functools import lru_cache
import sys
bank=Path(sys.argv[1]);s=int(sys.argv[2]);census=Path(sys.argv[3])
assert s in (0,1)
U=52;E=12-s;Q=8-7*s
p=Counter()
total=0
for line in bank.open():
 d,e,q,r,c,w=line.split();d,e,q,r=map(int,(d,e,q,r));total+=1
 if not r and d<=U and e<=E and q<=Q:p[d,e,q]+=1
assert total==11031549
@lru_cache(None)
def reachable(n,d,e,q):
 if min(d,e,q)<0:return False
 if n==0:return d==e==0
 return any(reachable(n-1,d-a,e-b,q-c) for a,b,c in p)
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
cnt,roots=(220987,2517) if s==0 else (44888,981)
assert i==cnt and len(rows)==roots
lines=census.read_text().splitlines()
assert rows==lines[6:] and lines[:6]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312",f"bank {cnt}",f"root census {cnt} {roots}"]
print("Independent U52 census matches",s,cnt,roots)
