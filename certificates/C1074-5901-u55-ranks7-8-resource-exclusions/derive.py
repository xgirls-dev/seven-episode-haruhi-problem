#!/usr/bin/env python3
"""Exact resource-only suffix census for minimum profile A, and minimum outside A."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys,csv
U,E,Q=55,15,5;limit=(1<<(U+1))-1
bank=Path(sys.argv[1]);out=Path(sys.argv[2]);alo,ahi=map(int,sys.argv[3:5])
h=sha256();profiles=Counter();nrows=0
with bank.open('rb') as f:
 for l in f:
  h.update(l);d,e,q,r,c,w=l.split();assert int(r)==0
  profiles[int(d),int(e),int(q)]+=1;nrows+=1
assert h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c' and nrows==6016133
ranks=sorted(profiles,key=lambda p:(profiles[p],p));assert len(ranks)==863 and 1<=alo<=ahi<len(ranks)
a_profiles=ranks[alo-1:ahi]
# dp[n][e][q] bit d exactly iff n blocks from currently allowed profile types attain d,e,q.
# Reuse of any profile type is allowed as a relaxation. Ascending n makes each addition unbounded.
dp=[[[0]*(Q+1) for _ in range(E+1)] for _ in range(5)];dp[0][0][0]=1
def include(p):
 d,e,q=p
 for n in range(1,5):
  for ee in range(e,E+1):
   for qq in range(q,Q+1):
    dp[n][ee][qq]|=(dp[n-1][ee-e][qq-q]<<d)&limit
for a in a_profiles:include(a)
rows=[]
for rank in range(len(ranks),ahi,-1):
 b=ranks[rank-1];include(b)
 for ar,a in enumerate(a_profiles,alo):
  d,e,q=(U-a[0]-b[0],E-a[1]-b[1],Q-a[2]-b[2])
  feasible=int(min(d,e,q)>=0 and any(dp[4][e][qq]>>d&1 for qq in range(q+1)))
  rows.append((rank,ar,*a,*b,feasible))
with out.open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('b_rank','a_rank','a_d','a_e','a_q','b_d','b_e','b_q','feasible'));w.writerows(sorted(rows))
impossible=[r for r in range(ahi+1,len(ranks)+1) if all(not row[-1] for row in rows if row[0]==r)]
print(f'{len(ranks)} ranks, {len(rows)} exact resource cases, {len(impossible)} B ranks resource-infeasible',flush=True)
