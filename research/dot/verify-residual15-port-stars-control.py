from itertools import permutations,product
from random import Random
from importlib import import_module
star=import_module("verify-residual15-port-stars")
optimum,frontier=star.optimum,star.frontier
rng=Random(189)
def circ(s):return min(s[i:]+s[:i] for i in range(len(s)))
ph={}
for p in permutations('0123456'):
 w=''.join(p)
 if w[-1] not in '56':continue
 ph.setdefault(circ(''.join(c for c in w if c not in '56')),[]).append(w)
cnt=[0,0,0]
for trial in range(160):
 n=4+2*rng.randrange(2);P=sorted(ph)[:n]; E=[(i,(i+1)%n) for i in range(n)]
 d=dict(symbols=[5,6],anchor=[],borrow='demo',bound=0,rows=[])
 tags=[]
 for i,j in E:
  edge=['']
  for k in range(2):
   p=ph[P[i]][2*i+k];q=ph[P[j]][2*i+k]; l=len(d['rows'])
   d['rows'].extend([[0,[l],[l+1],[p]],[0,[l+1],[],[q]]]);edge.append(p+':'+q)
  tags.append(edge)
 v=[[set((rng.randrange(3),rng.randrange(3)) for _ in range(1+rng.randrange(5))) for k in range(2)] for _ in range(n)]
 at=[]
 for i,row in enumerate(v):
  layers=[sorted('|'.join(sorted(x for x in (tags[i-1][a],tags[i][b]) if x)) for a,b in tier) for tier in row]
  at.append([P[i],0,0,'atlas',0,0,layers[0],layers[1:]])
 rr=[None,d['symbols'],d['borrow'],d['anchor'],d['bound'],0,{},at]
 ns,esc,s,m,t=frontier(d,rr)
 mm=[optimum(ns,esc,s),optimum(ns,esc,s,m),optimum(ns,esc,s,m|t)]
 true=min(sum(next((i for i,h in enumerate(v[k]) if (x[k-1],x[k]) in h),2) for k in range(n)) for x in product(range(3),repeat=n))
 assert 0<=mm[0]<=mm[1]<=mm[2]<=true,(mm,true)
 for k,y in enumerate(mm):cnt[k]+=y==true
print(f'160 controls, exact-optimum matches at 1/2/3 centers: {cnt}')
