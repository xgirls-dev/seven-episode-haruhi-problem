#!/usr/bin/env python3
"""Independent forward zero-flag convolution vs positive-count rank-threshold DP."""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
import sys
bank,census=map(Path,sys.argv[1:]);U,E,Q,N=55,15,5,5;limit=(1<<(U+1))-1
h=sha256()
with bank.open('rb') as f:
 for b in iter(lambda:f.read(1048576),b''):h.update(b)
assert h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c'
p=Counter()
for l in bank.open():
 d,e,q,r,c,w=l.split();k=tuple(map(int,(d,e,q)));assert r=='0';p[k]+=1
ranked=sorted(p,key=lambda x:(p[x],x));assert ranked[0]==(0,0,0) and p[0,0,0]==1
ranks={int(l.split()[6]) for l in census.read_text().splitlines()[6:]};assert min(ranks)>=2
dp=[[[0]*(Q+1) for _ in range(E+1)] for _ in range(N+1)];dp[0][0][0]=1
checked=0
for rank in range(len(ranked),1,-1):
 d,e,q=ranked[rank-1]
 for n in range(1,N+1):
  for j in range(e,E+1):
   for k in range(q,Q+1):dp[n][j][k]|=(dp[n-1][j-e][k-q]<<d)&limit
 if rank not in ranks:continue
 allowed=defaultdict(list)
 for a,b,c in ranked[rank-1:]:allowed[b,c,0].append(a)
 allowed[0,0,1].append(0)
 cur={(0,0,0):1}
 for n in range(N+1):
  for e in range(E+1):
   for q in range(Q+1):
    for need in (0,1):
     x=0
     for m in range(n-need+1):x|=dp[m][e][q]
     y=cur.get((e,q,1),0)
     if not need:y|=cur.get((e,q,0),0)
     assert x==y,(rank,n,e,q,need);checked+=U+1
  if n==N:break
  nxt=defaultdict(int)
  for (e,q,flag),bits in cur.items():
   for (a,b,z),ds in allowed.items():
    if e+a>E or q+b>Q:continue
    x=0
    for d in ds:x|=bits<<d
    nxt[e+a,q+b,flag|z]|=x&limit
  cur=nxt
print('U55 profiles',len(ranked),'positive anchor thresholds',len(ranks),'exact d/e/q/count/zero-flag predicate entries',checked,'all match')
