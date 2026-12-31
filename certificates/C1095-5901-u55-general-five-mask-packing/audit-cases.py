#!/usr/bin/env python3
"""Audit exact resource tuples and complete B census."""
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
 b,x,y,r1,r2,r3=map(int,(r['b_rank'],r['n_rank7'],r['n_rank8'],r['r1'],r['r2'],r['r3']));assert (x,y,r1,r2,r3) not in claimed[b];claimed[b].add((x,y,r1,r2,r3))
need=set(claimed);assert need=={72,73,78,115,150,151,168}
by=defaultdict(list)
for r,(d,e,q) in enumerate(ranked,1):by[d,e].append((r,q))
for b in sorted(need):
 db,eb,qb=ranked[b-1];dp=[[[0]*(Q+1) for _ in range(E+1)]for _ in range(5)];dp[0][0][0]=1
 for n in range(1,5):
  for dd,e,q in ranked[b-1:]:
   for ee in range(e,E+1):
    for qq in range(q,Q+1):dp[n][ee][qq]|=(dp[n-1][ee-e][qq-q]<<dd)&mask
 def tuples(n,d,e,q,first):
  if n==0:
   if d==e==0:yield ()
  elif n==1:
   for r,qq in by[d,e]:
    if r>=first and qq<=q:yield (r,)
  else:
   for r,(dd,ee,qq) in enumerate(ranked[first-1:],first):
    if min(d-dd,e-ee,q-qq)>=0:
     for tail in tuples(n-1,d-dd,e-ee,q-qq,r):yield (r,*tail)
 exp=set()
 for x in range(6):
  for y in range(6-x):
   if not x+y:continue
   d=U-db-2*x-4*y;e=E-eb;q=Q-qb
   if min(d,e,q)>=0 and any(dp[5-x-y][e][qq]>>d&1 for qq in range(q+1)):
    assert x+y>=2,(b,x,y)
    exp.update((x,y,*t,*([0]*(3-len(t)))) for t in tuples(5-x-y,d,e,q,b))
 assert exp==claimed[b],(b,len(exp),len(claimed[b]))
offsets=set()
with bank.open() as f:
 for i,l in enumerate(f):
  d,e,q,r,c,w=l.split();b=rank[int(d),int(e),int(q)]
  if b in need:offsets.add((b,i))
rs=list(csv.DictReader((here/'ledger.tsv').open(),delimiter='\t'));assert len(rs)==len(offsets) and {(int(x['b_rank']),int(x['b_offset'])) for x in rs}==offsets and all(x['status']=='excluded' for x in rs)
print(f'Independent resource tuple and complete B census: {len(need)} B ranks, {sum(map(len,claimed.values()))} cases, {len(rs)} B words.')
