#!/usr/bin/env python3
"""Independent direct required-B flag DP on every newly excluded singleton."""
from collections import Counter,defaultdict
from pathlib import Path
from hashlib import sha256
import csv,sys
here=Path(__file__).resolve().parent
p=Counter();h=sha256();n=0
with open(sys.argv[1],'rb') as f:
 for l in f:
  h.update(l);a,b,c,r,_,_=l.split();assert int(r)==0;p[int(a),int(b),int(c)]+=1;n+=1
assert n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c'
ranked=sorted(p,key=lambda x:(p[x],x));assert len(ranked)==863
a=ranked[6:8];assert set(a)=={(2,0,0),(4,0,0)} and all(p[x]==1 for x in a)
r=defaultdict(list)
for x in csv.DictReader((here/'rank7-8.tsv').open(),delimiter='\t'):r[int(x['b_rank'])].append(int(x['feasible']))
assert set(r)==set(range(9,864)) and all(len(v)==2 for v in r.values()) and sum(not any(v) for v in r.values())==581
prior=[(int(x['b_lo']),int(x['b_hi'])) for x in csv.DictReader((here/'bands-before.tsv').open(),delimiter='\t')]
new=[int(x['b_rank']) for x in csv.DictReader((here/'new-exclusions.tsv').open(),delimiter='\t')]
assert new==[k for k,v in sorted(r.items()) if not any(v) and not any(lo<=k<=hi for lo,hi in prior)] and len(new)==62
U,E,Q=55,15,5;mask=(1<<(U+1))-1
for b in new:
 allowed=[(d,e,q,int(j==b)) for j,(d,e,q) in enumerate(ranked,1) if 7<=j<=8 or j>=b]
 dp=[[[[0,0]for _ in range(Q+1)]for _ in range(E+1)]for _ in range(6)];dp[0][0][0][0]=1
 for n in range(1,6):
  for d,e,q,flag in allowed:
   for ee in range(e,E+1):
    for qq in range(q,Q+1):
     dp[n][ee][qq][flag]|=(dp[n-1][ee-e][qq-q][0]<<d)&mask
     dp[n][ee][qq][1]|=(dp[n-1][ee-e][qq-q][1]<<d)&mask
 for d,e,q in a:
  assert not any(dp[5][E-e][qq][1]>>(U-d)&1 for qq in range(Q-q+1)),b
print('Independent required-B flag recurrence confirms all 62 new rank exclusions.')
