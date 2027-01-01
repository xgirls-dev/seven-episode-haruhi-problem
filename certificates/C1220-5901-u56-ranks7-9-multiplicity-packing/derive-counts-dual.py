#!/usr/bin/env python3
from pathlib import Path
from collections import Counter
import csv,sys
meta,modes,out=map(Path,sys.argv[1:]);U,E,Q=56,16,4
rows=[tuple(map(int,l.split()))for l in meta.read_text().splitlines()];p={tuple(r[:3]):r[-1]for r in rows};ranks=sorted(p,key=lambda x:(p[x],x));assert len(ranks)==994
feasible={(int(r['a_lo']),int(r['b_rank']))for r in csv.DictReader(modes.open(),delimiter='\t')if r['resource_feasible']=='1'}
# dp: remaining n blocks of ranks >= B, all exact deficits and excess, exact q.
dp=[[[0]*(Q+1)for _ in range(E+1)]for _ in range(6)];dp[0][0][0]=1;mask=(1<<(U+1))-1
res=[]
for b in range(len(ranks),6,-1):
 x,y,z=ranks[b-1]
 # Before inserting b, dp contains only ranks strictly above b.
 # Enumerate the positive multiplicity of B explicitly.
 independent={}
 for a in (7,9):
  if b<=a:continue
  ad,ae,aq=ranks[a-1];independent[a]=[]
  for m in range(1,6):
   for nb in range(1,7-m):
    n=6-m-nb;d=U-nb*x-m*ad;e=E-nb*y-m*ae;q=Q-nb*z-m*aq
    if min(d,e,q)>=0 and any(dp[n][e][j]>>d&1 for j in range(q+1)):
     independent[a].append(m);break
 for n in range(1,6):
  for e in range(y,E+1):
   for q in range(z,Q+1):dp[n][e][q]|=(dp[n-1][e-y][q-z]<<x)&mask
 for a in (7,9):
  if b<=a:continue
  ad,ae,aq=ranks[a-1];possible=[]
  for m in range(1,6):
   n=5-m;d=U-x-m*ad;e=E-y-m*ae;q=Q-z-m*aq
   if min(d,e,q)>=0 and any(dp[n][e][j]>>d&1 for j in range(q+1)):possible.append(m)
  assert independent[a]==possible,(a,b,independent[a],possible)
  assert bool(possible)==((a,b) in feasible),(a,b,possible)
  if possible:res.append((a,b,min(possible),','.join(map(str,possible)),p[ranks[b-1]]))
with out.open('w')as f:
 print('a_rank\tb_rank\tmin_a\tpossible_counts\twords',file=f)
 for r in sorted(res):print(*r,sep='\t',file=f)
