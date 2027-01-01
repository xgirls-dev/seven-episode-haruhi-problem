#!/usr/bin/env python3
"""Two exact resource recurrences for U56 low minimum-profile bands and required outside rank."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import sys,csv
bank,out=map(Path,sys.argv[1:]);U,E,Q=56,16,4;limit=(1<<(U+1))-1
p=Counter();h=sha256();nrows=0
with bank.open('rb') as f:
 for l in f:
  h.update(l);d,e,q,r,_,_=l.split();assert r==b'0' and 0<=int(d)<=U and 0<=int(e)<=E and 0<=int(q)<=Q;p[int(d),int(e),int(q)]+=1;nrows+=1
assert nrows==18150641 and h.hexdigest()=='15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac' and len(p)==994
ranks=sorted(p,key=lambda x:(p[x],x));N=len(ranks)
bands=[(1,1),(2,5),(6,9),(10,12),(13,16),(17,27),(28,29)]
# Independent threshold table for exact numbers of blocks chosen from ranks >= t.
bits=[[[0]*(Q+1) for _ in range(E+1)] for _ in range(5)]
best=[[[[0]*(U+1)for _ in range(Q+1)]for _ in range(E+1)]for _ in range(5)]
bits[0][0][0]=1;best[0][0][0][0]=N+1
for rank in range(N,0,-1):
 d,e,q=ranks[rank-1]
 for n in range(1,5):
  for a in range(e,E+1):
   for b in range(q,Q+1):
    x=(bits[n-1][a-e][b-q]<<d)&limit;new=x&~bits[n][a][b];bits[n][a][b]|=x
    while new:
     z=(new&-new).bit_length()-1;best[n][a][b][z]=rank;new&=new-1
def exists(n,d,e,q,b):
 if min(d,e,q)<0 or d>U or e>E or q>Q:return False
 return any(best[n][e][c][d]>b for c in range(q+1))
# First recurrence chooses one A and one required B, includes A and >=B, and
# adds arbitrary multiplicities to four remaining block slots.
with out.open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('a_lo','a_hi','b_rank','resource_feasible'))
 for lo,hi in bands:
  A=ranks[lo-1:hi]
  sums=[{(0,0,0)}]
  for n in range(1,7):
   sums.append({(d+x,e+y,q+z)for d,e,q in sums[-1]for x,y,z in A if d+x<=U and e+y<=E and q+z<=Q})
  assert not any(d==U and e==E for d,e,q in sums[6]),(lo,hi,'all A')
  dp=[[[0]*(Q+1)for _ in range(E+1)]for _ in range(5)];dp[0][0][0]=1
  def include(x):
   d,e,q=x
   for n in range(1,5):
    for a in range(e,E+1):
     for b in range(q,Q+1):dp[n][a][b]|=(dp[n-1][a-e][b-q]<<d)&limit
  for a in A:include(a)
  rows=[]
  for b in range(N,hi,-1):
   B=ranks[b-1];include(B)
   yes=False
   for a in A:
    d,e,q=(U-a[0]-B[0],E-a[1]-B[1],Q-a[2]-B[2])
    if min(d,e,q)>=0 and any(dp[4][e][c]>>d&1 for c in range(q+1)):yes=True;break
   # Independent explicit positive multiplicities of A and B, all remaining
   # blocks strictly above B, using the independently computed threshold table.
   independent=False
   for na in range(1,6):
    if independent:break
    for nb in range(1,7-na):
     if independent:break
     nr=6-na-nb;rd,re,rq=U-nb*B[0],E-nb*B[1],Q-nb*B[2]
     if min(rd,re,rq)<0:continue
     independent=any(exists(nr,rd-d,re-e,rq-q,b)for d,e,q in sums[na])
   assert yes==independent,(lo,hi,b,yes,independent)
   rows.append((lo,hi,b,int(yes)))
  w.writerows(reversed(rows))
  print('A',lo,hi,'required B modes',len(rows),'resource-only excluded',sum(not r[3]for r in rows),'feasible',sum(r[3]for r in rows),flush=True)
print('All seven band-mode tables independently matched; scoped necessary resource conditions only.',flush=True)
