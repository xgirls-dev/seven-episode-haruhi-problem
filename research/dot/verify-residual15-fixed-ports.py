"""Enumerate tight allocations, then prune exact-tier port choices."""
import ctypes as C
from importlib import import_module
import json, sys
from collections import deque
from functools import lru_cache
st=import_module('verify-residual15-port-stars')
z=st.ZZ

def allocations(ns, escape, star, extra, default=False):
 names=sorted(ns); ix={p:i for i,p in enumerate(names)}
 cs=[]
 for vv,vals in star:
  cs.append([tuple((ix[q],k) for q,k in zip(vv,x,strict=True) if k) for x in vals])
 # In a tight allocation the clipped and actual spends sum to the same budget.
 def v(i,k):return f'x{i}_{k}'
 vs=[v(i,j) for i,p in enumerate(names) for j in range(1,escape[p]+1)]
 smt=[f'(declare-const {x} Bool)' for x in vs]
 for i,p in enumerate(names):
  for j in range(2,escape[p]+1):smt.append(f'(assert (=> {v(i,j)} {v(i,j-1)}))')
 for c in cs:smt.append('(assert '+st.OR([st.AND([v(i,j) for i,j in a]) for a in c])+')')
 smt.append('(assert ((_ pble '+str(extra)+' '+' '.join('1' for _ in vs)+') '+' '.join(vs)+'))')
 cfg=z.cfg_new();ctx=z.ctx_new(cfg);z.cfg_drop(cfg)
 try:
  sol=st.sdefault(ctx) if default else z.snew(ctx,z.symbol(ctx,b'QF_FD'));z.sinc(ctx,sol)
  z.parse(ctx,sol,'\n'.join(smt).encode())
  bt=z.btype(ctx)
  xs=[z.const(ctx,z.symbol(ctx,x.encode()),bt) for x in vs]
  out=[]
  while True:
   a=z.ck(ctx,sol,0,None)
   if a==-1:break
   assert a==1
   m=z.sget(ctx,sol);z.model_inc(ctx,m);tmp=z.ptr()
   live=[]
   for name,var in zip(vs,xs,strict=True):
    assert z.m_eval(ctx,m,var,True,C.byref(tmp))
    if z.get_bool(ctx,tmp)==1:live.append(name)
   z.model_dec(ctx,m)
   assert len(live)==extra
   z.parse(ctx,sol,('(assert (not '+st.AND(live)+'))').encode())
   x=dict.fromkeys(names,0)
   for y in live:
    i,j=map(int,y[1:].split('_'));x[names[i]]=max(x[names[i]],j)
   out.append(x)
  return sorted(out,key=lambda x:tuple(x.values()))
 finally:z.ctx_drop(ctx)

def prune(ns, D):
 """Each domain contains full tuples of interface signatures; absent cells are relaxed."""
 adj={p:[q for q in ns[p] if q in D] for p in D}
 E={(p,q):ns[p].index(q) for p in D for q in adj[p]}
 work=deque(sorted(E))
 while work:
  p,q=work.popleft()
  i,j=E[p,q],E[q,p]
  options={x[j] for x in D[q]}
  revised=[x for x in D[p] if x[i] in options]
  if not revised:return p,q
  if len(revised)!=len(D[p]):
   D[p]=revised
   work.extend((k,p) for k in adj[p] if k!=q)
 return None

def pattern_domains(data,at,ns):
 colors=set(map(str,data['symbols']))
 @lru_cache(None)
 def cell(p):
  s=''.join(x for x in p if x not in colors);return min(s[i:]+s[:i] for i in range(len(s)))
 @lru_cache(None)
 def ends(t):
  a,b=t.split(':');return cell(a),cell(b)
 out={}
 for p,n,b,label,_,_,first,more in at[7]:
  if label!='atlas':continue
  ix={q:i for i,q in enumerate(ns[p])}
  def xlate(spec):
   x=[[] for _ in ix]
   if spec:
    for t in spec.split('|'):
     a,c=ends(t);assert p in (a,c)
     i=ix[c if a==p else a];x[i].append(t)
   return tuple(tuple(a) for a in x)
  out[p]=[sorted(set(map(xlate,layer))) for layer in [first]+more]
 return out

if __name__=='__main__':
 d=json.loads(open(sys.argv[1]).readline());r=json.loads(open(sys.argv[2]).readline())
 ns,e,s,m,t=st.frontier(d,r)
 pairs=[([p]+ns[p],s[p]) for p in sorted(ns)]+list(m.values())
 X=allocations(ns,e,pairs,120-r[5])
 assert X==allocations(ns,e,pairs,120-r[5],True)
 dom=pattern_domains(d,r,ns)
 ans=[]
 for i,x in enumerate(X):
  D={p:dom[p][k] for p,k in x.items() if p in dom and k<len(dom[p])}
  start=sum(len(v) for v in D.values())
  why=next(((p,p) for p,v in D.items() if not v),None) or prune(ns,D)
  ans.append([i,why,sorted(set(x)-set(D)),start,sum(map(len,D.values()))])
 print(json.dumps({'allocations':X,'results':ans},sort_keys=True))
