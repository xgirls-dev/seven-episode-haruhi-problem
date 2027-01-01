#!/usr/bin/env python3
"""Independent per-threshold profile convolution vs descending rank bitset DP."""
from pathlib import Path
from collections import Counter,defaultdict
import sys,hashlib
U,E,Q=map(int,sys.argv[1:4]);bank,census=map(Path,sys.argv[4:6]);N=5;limit=(1<<(U+1))-1
h=hashlib.sha256()
with bank.open('rb') as f:
 for b in iter(lambda:f.read(1048576),b''):h.update(b)
expected={55:'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c',56:'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac'}
assert h.hexdigest()==expected[U]
p=Counter()
for l in bank.open():
 d,e,q,r,c,w=l.split();k=tuple(map(int,(d,e,q)));assert r=='0' and k[0]<=U and k[1]<=E and k[2]<=Q;p[k]+=1
ranked=sorted(p,key=lambda x:(p[x],x));ranks={int(l.split()[6]) for l in census.read_text().splitlines()[6:]}
# In-place descending-profile recurrence, repeated multiplicity allowed.
dp=[[[0]*(Q+1) for _ in range(E+1)] for _ in range(N+1)];dp[0][0][0]=1
checked=0
for rank in range(len(ranked),0,-1):
 d,e,q=ranked[rank-1]
 for n in range(1,N+1):
  for j in range(e,E+1):
   for k in range(q,Q+1):dp[n][j][k]|=(dp[n-1][j-e][k-q]<<d)&limit
 if rank not in ranks:continue
 # Independent forward exact-count convolution, choosing one allowed profile at each step.
 # Group profiles with equal e,q only to reduce OR operations, not to change feasibility.
 allowed=defaultdict(list)
 for a,b,c in ranked[rank-1:]:allowed[b,c].append(a)
 cur={(0,0):1}
 for n in range(N+1):
  for e in range(E+1):
   for q in range(Q+1):
    assert dp[n][e][q]==cur.get((e,q),0),(rank,n,e,q)
    checked+=U+1
  if n==N:break
  nxt=defaultdict(int)
  for (e,q),bits in cur.items():
   for (a,b),ds in allowed.items():
    if e+a>E or q+b>Q:continue
    x=0
    for d in ds:x|=bits<<d
    nxt[e+a,q+b]|=x&limit
  cur=nxt
print('U',U,'profiles',len(ranked),'anchor thresholds',len(ranks),'exact d/e/q/count predicate entries',checked,'all match')
