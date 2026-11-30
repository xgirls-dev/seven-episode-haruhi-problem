"""Lazy row-cap constraints: a failed cumulative port CSP gives a budget cut."""
from importlib import import_module
import sys
import ctypes as C
import json
from collections import Counter
from itertools import chain
from os import getenv
from time import monotonic
f=import_module('verify-residual15-fixed-ports')
st=f.st
z=f.z

def solve(d,r,seconds,limit,replay=None):
 ns,e,s,m,_=st.frontier(d,r,three=False)
 budget=120-r[5]
 if budget<0:return {"status":"row-lower"}
 domain=f.pattern_domains(d,r,ns)
 # cumulative tiers retain every feasible pattern at all costs up to the cap
 dom={p:[list(set(chain.from_iterable(t[:k+1]))) for k in range(len(t))] for p,t in domain.items()}
 names=sorted(ns)
 def v(p,k):return f'x{p}_{k}'
 vs=[v(p,j) for p in names for j in range(1,e[p]+1)]
 smt=[f'(declare-const {x} Bool)' for x in vs]
 for p in names:
  for j in range(2,e[p]+1):smt.append(f'(assert (=> {v(p,j)} {v(p,j-1)}))')
 for vv,vals in [([p]+ns[p],s[p]) for p in names]+list(m.values()):
  smt.append('(assert '+st.OR([st.AND([v(q,k) for q,k in zip(vv,x,strict=True) if k]) for x in vals])+')')
 smt.append('(assert ((_ pble '+str(budget)+' '+' '.join('1' for _ in vs)+') '+' '.join(vs)+'))')
 cfg=z.cfg_new();ctx=z.ctx_new(cfg);z.cfg_drop(cfg)
 t=monotonic()
 try:
  sol=st.sdefault(ctx) if getenv('HARUHI_LAZY_DEFAULT') else z.snew(ctx,z.symbol(ctx,b'QF_FD'));z.sinc(ctx,sol)
  z.parse(ctx,sol,'\n'.join(smt).encode());bt=z.btype(ctx)
  xs=[(p,j,z.const(ctx,z.symbol(ctx,v(p,j).encode()),bt)) for p in names for j in range(1,e[p]+1)]
  if replay is not None:
   for cut in replay:
    assert cut and len({p for p,j in cut})==len(cut)
    assert all(1<=j<=e[p] for p,j in cut)
    assert f.prune(ns,{p:dom[p][j-1] for p,j in cut})
    z.parse(ctx,sol,('(assert '+st.OR([v(p,j) for p,j in cut])+')').encode())
   a=z.ck(ctx,sol,0,None)
   assert a in (-1,1)
   return {"status":"unsat" if a==-1 else "port-relaxation","cuts":replay}
  cuts=[]
  for _ in range(limit):
   left=seconds-(monotonic()-t)
   if left<=0:return {"status":"time-limit","cuts":cuts}
   par=z.pnew(ctx);z.pinc(ctx,par);z.pset(ctx,par,z.symbol(ctx,b"timeout"),max(1,int(left*1000)));z.sset(ctx,sol,par);z.pdrop(ctx,par)
   a=z.ck(ctx,sol,0,None)
   if a!=1:return {"status":"unsat" if a==-1 else "solver-limit","cuts":cuts}
   model=z.sget(ctx,sol);z.model_inc(ctx,model);tmp=z.ptr()
   x=dict.fromkeys(names,0)
   for p,j,var in xs:
    assert z.m_eval(ctx,model,var,True,C.byref(tmp))
    if z.get_bool(ctx,tmp)==1:x[p]=max(x[p],j)
   z.model_dec(ctx,model)
   assert sum(x.values())<=budget
   caps={p:dom[p][k] for p,k in x.items() if k<e[p]}
   why=f.prune(ns,caps.copy())
   if not why:return {"status":"port-relaxation","cuts":cuts,"spend":x}
   # Greedily remove caps while the contradiction remains. Keep refusing to
   # use a partial atlas or a budget-only inference as a physical-port cut.
   for p in sorted(caps,key=lambda p:(p in why,-len(caps[p]),p)):
    q=caps.pop(p)
    if not f.prune(ns,caps.copy()):caps[p]=q
   assert f.prune(ns,caps.copy())
   keys=sorted((p,x[p]+1) for p in caps)
   cuts.append(keys)
   z.parse(ctx,sol,('(assert '+st.OR([v(p,j) for p,j in keys])+')').encode())
  return {"status":"cut-limit","cuts":cuts}
 finally:z.ctx_drop(ctx)

if __name__=='__main__':
 d=json.loads(open(sys.argv[1]).readline());r=json.loads(open(sys.argv[2]).readline())
 assert d['anchor']==r[3] and d['symbols']==r[1] and d['borrow']==r[2]
 result=solve(d,r,int(sys.argv[3]),int(sys.argv[4]),json.load(open(sys.argv[5]))["cuts"] if len(sys.argv)>5 else None)
 print(json.dumps(result))
