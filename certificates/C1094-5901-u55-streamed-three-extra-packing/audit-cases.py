#!/usr/bin/env python3
"""Audit all resource-feasible A multiplicities and remaining C/D profile tuples."""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import csv,sys
here=Path(__file__).resolve().parent;bank=Path(sys.argv[1]);U,E,Q=55,15,5;mask=(1<<(U+1))-1
h=sha256();p=Counter();n=0
with bank.open('rb') as f:
 for l in f:
  h.update(l);d,e,q,r,c,w=l.split();assert int(r)==0;p[int(d),int(e),int(q)]+=1;n+=1
assert n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c'
ranked=sorted(p,key=lambda k:(p[k],k));assert len(ranked)==863 and ranked[6]==(2,0,0) and ranked[7]==(4,0,0) and p[ranked[6]]==p[ranked[7]]==1
rank={k:i+1 for i,k in enumerate(ranked)};claimed=defaultdict(set)
for r in csv.DictReader((here/'cases.tsv').open(),delimiter='\t'):
 b,x,y,c,d=map(int,(r['b_rank'],r['n_rank7'],r['n_rank8'],r['c_rank'],r['d_rank']));assert (x,y,c,d) not in claimed[b];claimed[b].add((x,y,c,d))
need=set(claimed);assert need=={141,156,173,188,189,190,195,196,214,231,234,235,236,245,246}
for b in sorted(need):
 db,eb,qb=ranked[b-1];dp=[[[0]*(Q+1) for _ in range(E+1)]for _ in range(5)];dp[0][0][0]=1
 for n in range(1,5):
  for dd,e,q in ranked[b-1:]:
   for ee in range(e,E+1):
    for qq in range(q,Q+1):dp[n][ee][qq]|=(dp[n-1][ee-e][qq-q]<<dd)&mask
 exp=set()
 for x in range(6):
  for y in range(6-x):
   if not x+y:continue
   d=U-db-2*x-4*y;e=E-eb;q=Q-qb
   if min(d,e,q)>=0 and any(dp[5-x-y][e][qq]>>d&1 for qq in range(q+1)):
    assert x+y in (3,4),(b,x,y)
    if x+y==4:
     exp.update((x,y,c,0) for c,(dd,ee,qq) in enumerate(ranked,1) if c>=b and dd==d and ee==e and qq<=q)
    else:
     for c,(dc,ec,qc) in enumerate(ranked[b-1:],b):
      if min(d-dc,e-ec,q-qc)<0:continue
      for f,(df,ef,qf) in enumerate(ranked[c-1:],c):
       if dc+df==d and ec+ef==e and qc+qf<=q:exp.add((x,y,c,f))
 assert exp==claimed[b],(b,exp,claimed[b])
offsets=set()
with bank.open() as f:
 for i,l in enumerate(f):
  d,e,q,r,c,w=l.split();b=rank[int(d),int(e),int(q)]
  if b in need:offsets.add((b,i))
rs=list(csv.DictReader((here/'ledger.tsv').open(),delimiter='\t'));assert len(rs)==len(offsets) and {(int(x['b_rank']),int(x['b_offset'])) for x in rs}==offsets and all(x['status']=='excluded' for x in rs)
print(f'Independent counts and complete C/D profile census: {len(need)} B ranks, {sum(map(len,claimed.values()))} resource cases, {len(rs)} B words.')
