from itertools import permutations
from pathlib import Path
import hashlib,json,sys

grid_path,manifest_path=sys.argv[1:]
m=json.loads(Path(manifest_path).read_text())
raw=Path(grid_path).read_bytes()
assert hashlib.sha256(raw).hexdigest()==m["sha"]
I=iter(raw.decode().splitlines())
n=int(next(I))
assert n==len(m["results"])
P=list(permutations(range(7)))
C=[p for p in P if p[0]==0]
assert len(P)==5040 and len(C)==720
yes=no=0
for line in m["results"]:
 tag,*args=line.split()
 assert tag=="CASE"
 a,b,p,q,r,ab,disjoint,abc,*W=map(int,args)
 assert tuple(map(int,next(I).split()))==(a,b)
 rows=[]
 for _ in range(3):
  size,k=map(int,next(I).split())
  group=[tuple(map(int,next(I).split()))for _ in range(k)]
  assert all(len(x)==size and list(x)==sorted(set(x)) and all(0<=j<len(C)for j in x) for x in group)
  rows.append(group)
 X,Y,Z=[rows[i]for i in (p,q,r)]
 aa,bb,t,cc,u=W
 if aa<0:
  assert W==[-1]*5
  no+=1
  continue
 assert 0<=aa<len(X) and 0<=bb<len(Y) and 0<=cc<len(Z)
 assert 0<=t<len(P) and 0<=u<len(P)
 used=set()
 for word,pose in [(X[aa],P[0]),(Y[bb],P[t]),(Z[cc],P[u])]:
  for j in word:
   x=tuple(pose[k]for k in C[j])
   z=x.index(0)
   y=x[z:]+x[:z]
   assert y not in used
   used.add(y)
 assert len(used)==len(X[aa])+len(Y[bb])+len(Z[cc])
 yes+=1
assert next(I,None) is None
print(f"Independent footprint validator: {yes} disjoint witnesses and {no} recorded negatives.")
