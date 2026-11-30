from itertools import product
from collections import Counter
from importlib import import_module
from random import Random
import numpy as np
lp=import_module('verify-residual15-cell-prices');bb=import_module('verify-residual15-price-branch')
rnd=Random(5905)
counts=Counter()
for trial in range(80):
 n=4+trial%3; cells=list(range(n))
 edges=sorted({tuple(sorted((p,(p+1)%n))) for p in cells})
 ns={p:sorted(q for q in cells if tuple(sorted((p,q))) in edges) for p in cells}
 ids={e:{v:3*j+v for v in range(3)} for j,e in enumerate(edges)}
 E={p:[tuple(sorted((p,q))) for q in ns[p]] for p in cells}
 mats={};cost={};esc={};tag={};raw={}
 for p in cells:
  esc[p]=1+rnd.randrange(3)
  raw[p]={v:rnd.randrange(esc[p]) for v in product(range(3),repeat=2) if rnd.random()<0.4}
  v=sorted(raw[p])
  mats[p]=np.array([[ids[e][i] for e,i in zip(E[p],x,strict=True)] for x in v],dtype=np.int64).reshape(-1,2)
  cost[p]=np.array([raw[p][x] for x in v],dtype=np.int64)
  tag[p]=[(np.array(list(ids[e].values())),1 if p==e[0] else -1) for e in E[p]]
 true=min(sum(raw[p].get(tuple(x[edges.index(e)] for e in E[p]),esc[p]) for p in cells) for x in product(range(3),repeat=len(edges)))
 data=cells,ns,ids,mats,cost,esc,tag,len(edges)*3
 cut=max(0,true-(trial%2))
 x=bb.run(data,cut,[0]*(len(edges)*3),1<<16,4,1000)
 assert (x['status']=='unsat')==(true>cut),(true,cut,x)
 counts['controls']+=1;counts[x['status']]+=1
print(dict(counts))
