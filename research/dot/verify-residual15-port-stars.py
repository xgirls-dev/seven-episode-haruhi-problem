import json, sys
from functools import lru_cache
from itertools import combinations,product
from importlib import import_module
from os import getenv
ZZ=import_module("verify-residual15-cell-stitch")
cfg_new,ctx_new,cfg_drop,ctx_drop,snew,symbol,sinc,parse,ck,OR=(getattr(ZZ,v) for v in "cfg_new ctx_new cfg_drop ctx_drop snew symbol sinc parse ck OR".split())
sdefault=ZZ.bind("mk_solver",ZZ.ptr,ZZ.ptr)

def AND(x):
 return 'true' if not x else x[0] if len(x)==1 else '(and '+' '.join(x)+')'

def pareto(xs):
 keep=[]
 for x in sorted(set(xs),key=lambda x:(sum(x),x)):
  if not any(all(a<=b for a,b in zip(y,x,strict=True)) for y in keep):keep.append(x)
 return keep

def frontier(d,r,three=True):
 assert r[1:5]==[d['symbols'],d['borrow'],d['anchor'],d['bound']]
 labels={x[0] for x in r[7]}
 colors=set(map(str,d['symbols']))
 @lru_cache(None)
 def cell(p):
  s=''.join(x for x in p if x not in colors)
  return min(s[i:]+s[:i] for i in range(len(s)))
 ns={p:set() for p in labels}
 for _,_,aa,pp in d['rows']:
  p=cell(pp[-1])
  for j in aa:
   q=cell(d['rows'][j][3][0])
   if p!=q:ns[p].add(q);ns[q].add(p)
 ns={p:sorted(qs) for p,qs in ns.items()}
 for p in ns:
  assert all(p in ns[q] for q in ns[p])
 tiers={p:([at]+more if label=='atlas' else []) for p,n,b,label,_,_,at,more in r[7]}
 @lru_cache(None)
 def route(port):
  x,y=port.split(':');return cell(x),cell(y)
 def project(p,sp):
  uu={q:[] for q in ns[p]}
  if sp:
   for t in sp.split('|'):
    x,y=route(t)
    assert p in (x,y)
    uu[y if x==p else x].append(t)
  return tuple(tuple(uu[q]) for q in ns[p])

 tables={}; patterns={}; escape={p:len(tiers[p]) for p in labels}
 for p in sorted(labels):
  pp={}
  for k,layer in enumerate(tiers[p]):
   for s in layer:
    pp.setdefault(project(p,s),k)
  patterns[p]=pp
  tables[p]=[{} for _ in ns[p]]
  for vec,k in pp.items():
   for j,v in enumerate(vec):
    z=tables[p][j];z[v]=min(z.get(v,k),k)
 star={}
 fans={}
 keys={}
 for p in sorted(labels):
  back=[tables[q][ns[q].index(p)] for q in ns[p]]
  pvars=[p]+ns[p]
  keys[p]=pvars
  vecs=[]
  fans[p]={q:{} for q in ns[p]}
  for vec,k in patterns[p].items():
   costs=(k,*(back[j].get(port,escape[ns[p][j]]) for j,port in enumerate(vec)))
   vecs.append(costs)
   for q,port in zip(ns[p],vec,strict=True):
    fans[p][q].setdefault(port,[]).append(costs)
  star[p]=pareto([(escape[p],*(0 for _ in ns[p]))]+vecs)
 multi={}
 for p in sorted(ns):
  for q in ns[p]:
   if p>=q:continue
   f,g=fans[p][q],fans[q][p]
   vv=sorted(set(keys[p]+keys[q])); ix={v:i for i,v in enumerate(vv)}
   ip,iq=([ix[v] for v in keys[w]] for w in (p,q))
   def join(a,b):
    y=[0]*len(vv)
    for i,j in zip(ip,a,strict=True):y[i]=j
    for i,j in zip(iq,b,strict=True):y[i]=max(y[i],j)
    return tuple(y)
   p0=(escape[p],)+(0,)*len(ns[p]);q0=(escape[q],)+(0,)*len(ns[q])
   clauses=[join(p0,q0)]
   clauses.extend(join(a,q0) for a in star[p])
   clauses.extend(join(p0,b) for b in star[q])
   for port in f.keys()&g.keys():
    ff=pareto(f[port]);gg=pareto(g[port])
    clauses.extend(join(a,b) for a in ff for b in gg)
   multi[p,q]=(vv,pareto(clauses))
 # The two outer cells in each length-two path are nonadjacent (parity).
 triples={}
 if not three:return ns,escape,star,multi,triples
 for p in sorted(ns):
  back=[tables[q][ns[q].index(p)] for q in ns[p]]
  for i,j in combinations(range(len(ns[p])),2):
   q,r0=ns[p][i],ns[p][j]
   assert r0 not in ns[q]
   labels2=sorted(set(keys[p]+keys[q]+keys[r0]))
   idx={v:k for k,v in enumerate(labels2)}
   ip,iq,ir=([idx[v] for v in keys[w]] for w in (p,q,r0))
   def lift(a,ii):
    v=[0]*len(labels2)
    for k,x in zip(ii,a,strict=True):v[k]=x
    return tuple(v)
   fallback=(lift((escape[q],)+(0,)*len(ns[q]),iq),lift((escape[r0],)+(0,)*len(ns[r0]),ir))
   lookup=[]
   for end,index,fb in [(q,iq,fallback[0]),(r0,ir,fallback[1])]:
    lookup.append({t:pareto([fb]+[lift(a,index) for a in pareto(v)]) for t,v in fans[end][p].items()})
   vectors={lift((escape[p],)+(0,)*len(ns[p]),ip)}
   coarse={}
   for vec,k in patterns[p].items():
    a=(k,*(back[h].get(port,escape[ns[p][h]]) for h,port in enumerate(vec)))
    coarse.setdefault((vec[i],vec[j]),set()).add(a)
   for (u,v),alist in coarse.items():
    bc=lookup[0].get(u,[fallback[0]])
    dc=lookup[1].get(v,[fallback[1]])
    for a in pareto(alist):
     aa=lift(a,ip)
     for b,c in product(bc,dc):
      vectors.add(tuple(map(max,zip(aa,b,c,strict=True))))
   triples[q,p,r0]=(labels2,pareto(vectors))

 return ns,escape,star,multi,triples

def optimum(ns,escape,star,multi=None):
 # x_{p,j} means p uses at least j rows beyond its local minimum.
 def v(p,k):return 'true' if not k else f"x{p}_{k}"
 vs=[v(p,j) for p in sorted(ns) for j in range(1,escape[p]+1)]
 st=[f'(declare-const {x} Bool)' for x in vs]
 for p in sorted(ns):
  for j in range(2,escape[p]+1):
   st.append(f'(assert (=> {v(p,j)} {v(p,j-1)}))')
  st.append('(assert '+OR([AND([v(q,k) for q,k in zip([p]+ns[p],x,strict=True) if k]) for x in star[p]])+')')
 for vv,vals in (multi or {}).values():
  st.append('(assert '+OR([AND([v(q,k) for q,k in zip(vv,x,strict=True) if k]) for x in vals])+')')
 if not vs:return 0
 cfg=cfg_new();ctx=ctx_new(cfg);cfg_drop(cfg)
 try:
  sol=sdefault(ctx) if getenv("HARUHI_STAR_DEFAULT") else snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
  parse(ctx,sol,'\n'.join(st).encode())
  lo=0;hi=len(vs)
  # Accumulate descending cost caps so the last SAT is the exact minimum.
  for k in reversed(range(hi)):
   cc='(assert ((_ pble '+str(k)+' '+' '.join('1' for _ in vs)+') '+' '.join(vs)+'))'
   parse(ctx,sol,cc.encode()); a=ck(ctx,sol,0,None)
   if a==-1:return k+1
   if a!=1:raise RuntimeError('unknown')
  return lo
 finally:ctx_drop(ctx)

if __name__=='__main__':
 for l,k in zip(open(sys.argv[1]),open(sys.argv[2]),strict=True):
  d=json.loads(l);r=json.loads(k)
  if r[5]+len(r[6]['matching'])>120:
   print(json.dumps([d['mask'],d['symbols'],d['borrow'],d['anchor'],r[5],'already over budget']),flush=True);continue
  ns,escape,star,multi,triples=frontier(d,r)
  opt=optimum(ns,escape,star)
  print(json.dumps([d['mask'],d['symbols'],d['borrow'],d['anchor'],r[5],len(r[6]['matching']),opt,r[5]+opt,optimum(ns,escape,star,multi)+r[5],optimum(ns,escape,star,multi|triples)+r[5],sum(map(len,star.values()))]),flush=True)
