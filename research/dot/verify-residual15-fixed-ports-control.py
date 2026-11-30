from itertools import product
from importlib import import_module
from random import Random

fixed=import_module('verify-residual15-fixed-ports')
rng=Random(120)
rejections=0
for case in range(320):
 names=list('abcde'[:4+case%2])
 ns={p:sorted({names[(i-1)%len(names)],names[(i+1)%len(names)]}) for i,p in enumerate(names)}
 D={p:[xy for xy in product(range(3),repeat=2) if rng.randrange(7)<3] for p in names}
 if case%3==0:D.pop(names[case%len(names)])
 if any(not layer for layer in D.values()):continue
 out=D.copy()
 why=fixed.prune(ns,out)
 def compatible(x):
  vals=dict(zip(D,x,strict=True))
  return all(vals[p][ns[p].index(q)]==vals[q][ns[q].index(p)] for p in D for q in ns[p] if q in D)
 real=[x for x in product(*D.values()) if compatible(x)]
 if why:
  assert not real
  rejections+=1
 else:
  for x in real:
   assert all(row in out[p] for p,row in zip(D,x,strict=True))
print(f'320 generated controls; {rejections} propagated contradictions; no matching assignment rejected')
