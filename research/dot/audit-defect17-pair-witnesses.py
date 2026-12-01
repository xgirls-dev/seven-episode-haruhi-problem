from itertools import permutations
from pathlib import Path
import hashlib,json,sys
M=json.loads(Path(sys.argv[2]).read_text())
text=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(text).hexdigest()==M["sha"]
P=list(permutations(range(7)));C=[p for p in P if p[0]==0]
L=iter(text.decode().splitlines())
assert int(next(L))==len(M["results"])
Y=N=0
for line in M["results"]:
 tag,i,j,a,vis,x,y,t=line.split()
 assert tag=="CASE" and next(L)==i+" "+j
 A=[]
 for _ in range(2):
  d,n=map(int,next(L).split());r=[]
  for _ in range(n):
   z=list(map(int,next(L).split()))
   assert len(z)==d and z==sorted(set(z)) and all(0<=c<720 for c in z)
   r.append(z)
  A.append(r)
 a,vis,x,y,t=map(int,(a,vis,x,y,t));assert a in (0,1)
 if x<0:
  assert (x,y,t)==(-1,-1,-1)
  assert vis==len(A[0])*len(A[1])*5040
  N+=1
 else:
  assert 0<=x<len(A[a]) and 0<=y<len(A[1-a]) and 0<=t<5040
  base={C[i]for i in A[a][x]}
  for i in A[1-a][y]:
   q=tuple(P[t][c]for c in C[i]);k=q.index(0)
   assert q[k:]+q[:k] not in base
  Y+=1
assert next(L,None) is None
print(f"Independently replayed {Y} disjoint witnesses and checked coverage of {N} negative allocations.")
