from pathlib import Path
import csv,collections,functools,itertools,sys
meta,out=map(Path,sys.argv[1:])
rank=sorted([tuple(map(int,l.split()))for l in meta.open()],key=lambda x:(x[-1],x[:3]));rm={x[:3]:i+1 for i,x in enumerate(rank)}
MAXD,MAXE,MAXQ=56,16,4
# Suffix resource bitsets, exact e and q, d represented by bits.
dp=[None]*(len(rank)+2);base=[[[0]*(MAXQ+1) for _ in range(MAXE+1)]for _ in range(6)];base[0][0][0]=1;dp[len(rank)+1]=base
bits=(1<<(MAXD+1))-1
for k in range(len(rank),0,-1):
 x,y,z=rank[k-1][:3];old=dp[k+1];a=[[v[:]for v in level]for level in old]
 for n in range(1,6):
  for e in range(y,MAXE+1):
   for q in range(z,MAXQ+1):
    a[n][e][q]|=(a[n-1][e-y][q-z]<<x)&bits
 dp[k]=a
def feasible(lo,n,d,e,q):
 return min(d,e,q)>=0 and any((dp[lo][n][e][j]>>d)&1 for j in range(q+1))
@functools.lru_cache(None)
def asc(lo,n,d,e,q):
 if not feasible(lo,n,d,e,q):return ()
 if n==0:return ((),)if d==e==0 else ()
 if n==1:return tuple((v,)for z in range(q+1)if (v:=rm.get((d,e,z),0))>=lo)
 out=[]
 for rr in range(lo,len(rank)+1):
  x,y,z=rank[rr-1][:3]
  if not feasible(rr,n-1,d-x,e-y,q-z):continue
  for t in asc(rr,n-1,d-x,e-y,q-z):out.append((rr,*t))
 return tuple(out)
with out.open('w')as f:
 for a in (30,56,59,64,70,102):
  ad,ae,aq=rank[a-1][:3];rows={(a,*t)for t in asc(a,5,56-ad,16-ae,4-aq)}
  assert all(len(t)==6 and tuple(sorted(t))==t for t in rows)
  for t in sorted(rows):print(*t,sep='\t',file=f)
  print(a,len(rows),flush=True)
