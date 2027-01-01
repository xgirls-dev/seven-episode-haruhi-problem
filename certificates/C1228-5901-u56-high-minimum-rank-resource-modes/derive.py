from pathlib import Path
from collections import Counter
import csv,sys
meta,out=map(Path,sys.argv[1:]);U,E,Q=56,16,4
rows=[tuple(map(int,l.split()))for l in meta.read_text().splitlines()];p={tuple(r[:3]):r[-1]for r in rows};ranks=sorted(p,key=lambda x:(p[x],x));assert len(ranks)==994
A=(30, 31, 32, 34, 35, 37, 39, 56, 59, 60, 61, 62, 64, 65, 66, 70, 72, 102, 103, 104, 106, 112, 127, 128, 129)
for a in A:
 assert p[ranks[a-1]]>=1
 ad,ae,aq=ranks[a-1];assert 6*ad!=U or 6*ae!=E or 6*aq>Q
dp=[[[0]*(Q+1)for _ in range(E+1)]for _ in range(6)];dp[0][0][0]=1;mask=(1<<(U+1))-1
res=[]
for b in range(len(ranks),1,-1):
 x,y,z=ranks[b-1];ind={}
 for a in A:
  if b<=a:continue
  ad,ae,aq=ranks[a-1];ind[a]=[]
  for m in range(1,6):
   for nb in range(1,7-m):
    n=6-m-nb;d=U-nb*x-m*ad;e=E-nb*y-m*ae;q=Q-nb*z-m*aq
    if min(d,e,q)>=0 and any(dp[n][e][j]>>d&1 for j in range(q+1)):ind[a].append(m);break
 for n in range(1,6):
  for e in range(y,E+1):
   for q in range(z,Q+1):dp[n][e][q]|=(dp[n-1][e-y][q-z]<<x)&mask
 for a in A:
  if b<=a:continue
  ad,ae,aq=ranks[a-1];possible=[]
  for m in range(1,6):
   n=5-m;d=U-x-m*ad;e=E-y-m*ae;q=Q-z-m*aq
   if min(d,e,q)>=0 and any(dp[n][e][j]>>d&1 for j in range(q+1)):possible.append(m)
  assert ind[a]==possible,(a,b,ind[a],possible)
  res.append((a,b,int(bool(possible)),min(possible)if possible else 0,','.join(map(str,possible)),p[ranks[b-1]]))
with out.open('w')as f:
 print('a_rank\tb_rank\tfeasible\tmin_a\tpossible_counts\twords',file=f)
 for r in sorted(res):print(*r,sep='\t',file=f)
for a in A:
 rs=[r for r in res if r[0]==a];yes=[r for r in rs if r[2]]
 print(a,'modes',len(rs),'feasible',len(yes),'words',sum(r[-1]for r in yes),'count distribution',dict(Counter(r[3]for r in yes)))
