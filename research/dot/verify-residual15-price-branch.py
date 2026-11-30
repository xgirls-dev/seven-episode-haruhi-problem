"""Exact branch-and-bound on complete port-table matches, with relaxed escapes."""
from importlib import import_module
from collections import Counter
import numpy as np
import json,sys,time
a=import_module('verify-residual15-cell-prices')

def run(data,budget,price,unit,seconds,limit):
 names,ns,eid,mats,cost,escape,tags,z=data
 ci={p:i for i,p in enumerate(names)}
 pairs=list(sorted(eid))
 adj=[[] for p in names]
 E=[]
 for idx,(p,q) in enumerate(pairs):
  i,j=ci[p],ci[q]
  ip,iq=ns[p].index(q),ns[q].index(p)
  ii=tags[p][ip][0];assert np.array_equal(ii,tags[q][iq][0])
  E.append((i,j,ip,iq,ii))
  adj[i].append((idx,ip,j,1));adj[j].append((idx,iq,i,-1))
 adj=[sorted(x,key=lambda a:a[1]) for x in adj]
 arr=[mats[p] for p in names]
 local=[[arr[i][:,k]-E[e][4][0] for e,k,_,_ in v] for i,v in enumerate(adj)]
 C=[cost[p]*unit for p in names]
 clip=np.array([escape[p]*unit for p in names],dtype=np.int64)
 assert 0<=budget<=50 and 0<unit<=2**30
 assert max(map(len,ns.values()))<=24
 assert max(abs(int(x)) for x in price)<2**40
 T=budget*unit; lim=time.monotonic()+seconds
 count=Counter();small=None
 INF=np.int64(2**50)
 def propagate(ports,rows,wild,price,sweeps):
  budgetsteps=0
  price=price.copy()
  F=[C[i]+sum((price[arr[i][:,k]]*sgn for _,k,_,sgn in adj[i]),start=np.zeros(len(C[i]),dtype=np.int64)) for i in range(len(names))]
  def escape_lowers():
   low=[]
   for i,v in enumerate(adj):
    low.append(sum(int(np.min((price[E[e][4]]*s)[ports[e]])) for e,k,_,s in v) if wild[i] else 0)
   return low
  def marginal(i,e,k,sgn,w):
   I=E[e][4];L=np.full(len(I),INF,dtype=np.int64)
   if wild[i]:L=clip[i]+w-int(np.min((price[I]*sgn)[ports[e]]))+price[I]*sgn
   if rows[i].any():np.minimum.at(L,local[i][k][rows[i]],F[i][rows[i]])
   L[~ports[e]]=INF
   return L
  while True:
   for _ in range(sweeps):
    for e,(i,j,ip,jp,I) in enumerate(E):
     opts=ports[e];pi=price[I]
     ib=sum(int(np.min((price[E[k][4]]*s)[ports[k]])) for k,_,_,s in adj[i]) if wild[i] else 0
     jb=sum(int(np.min((price[E[k][4]]*s)[ports[k]])) for k,_,_,s in adj[j]) if wild[j] else 0
     x=marginal(i,e,ip,1,ib);y=marginal(j,e,jp,-1,jb)
     good=(x<INF)&(y<INF)
     if not good.any():return None
     if np.any(good!=opts):
      ports[e]=good
      for v,k in [(i,ip),(j,jp)]:rows[v]&=good[local[v][k]]
     z=np.zeros(len(I),dtype=np.int64)
     z[good]=(y[good]-x[good])//2
     z[good]-=z[good][0]
     price[I]+=z
     assert np.max(np.abs(price[I]))<2**40
     F[i]+=z[local[i][ip]];F[j]-=z[local[j][jp]]
   change=False
   w=escape_lowers()
   mm=np.array([min(int(F[i][rows[i]].min()) if rows[i].any() else INF,int(clip[i])+w[i] if wild[i] else INF) for i in range(len(names))],dtype=np.int64)
   if np.any(mm>=INF):return None
   q=int(mm.sum())
   if q>T:return None
   extra=T-q
   for i,u in enumerate(adj):
    cap=mm[i]+extra
    r=rows[i]&(F[i]<=cap)
    if not np.array_equal(r,rows[i]):rows[i]=r;change=True
    if wild[i] and clip[i]+w[i]>cap:wild[i]=False;change=True
   for e,(i,j,ip,jp,I) in enumerate(E):
    x=marginal(i,e,ip,1,w[i]);y=marginal(j,e,jp,-1,w[j])
    # Both ends must take the same signature.  Its two marginal penalties
    # charge disjoint cells, so add them rather than testing individually.
    good=ports[e]&(x<INF)&(y<INF)&((x-mm[i]+y-mm[j])<=extra)
    if not good.any():return None
    if not np.array_equal(good,ports[e]):
     ports[e]=good;change=True
     for v,k in [(i,ip),(j,jp)]:
      rows[v]&=good[local[v][k]]
   budgetsteps+=1
   if not change or budgetsteps>=8:return ports,rows,wild,price,extra
   sweeps=min(sweeps,1)
 def dfs(ports,rows,wild,price,dep):
  nonlocal small
  if count['nodes']>=limit or time.monotonic()>lim:return False
  count['nodes']+=1;count['depth']=max(count['depth'],dep)
  res=propagate(ports,rows,wild,price,100 if dep==0 else 4 if dep<4 else 1)
  if res is None:count['closed']+=1;return True
  ports,rows,wild,price,extra=res
  if small is None or extra<small:small=extra
  if not any(r.any() for r in rows) or all(int(x.sum())==1 for x in ports):
   # Propagation exhausted but found a feasible relaxed assignment.
   count['model']+=1;return False
  options=[i for i in range(len(names)) if wild[i] and rows[i].any()]
  if options:
   i=max(options,key=lambda i:(escape[names[i]], -rows[i].sum()))
   r=rows.copy(); w=wild.copy();r[i]=np.zeros_like(r[i])
   if not dfs([x.copy() for x in ports],[x.copy() for x in r],w,price,dep+1):return False
   wild[i]=False
   return dfs(ports,rows,wild,price,dep+1)
  choices=[e for e,x in enumerate(ports) if x.sum()>1]
  if not choices:count['model']+=1;return False
  e=min(choices,key=lambda e:ports[e].sum())
  ids=np.flatnonzero(ports[e]);l=ids[:len(ids)//2]
  q=ports[e].copy();q[l]=False
  ports[e][ids[len(ids)//2:]]=False
  i,j,ip,jp,_=E[e]
  r=[x.copy() for x in rows];r[i]&=ports[e][local[i][ip]];r[j]&=ports[e][local[j][jp]]
  if not dfs([x.copy() for x in ports],r,wild.copy(),price,dep+1):return False
  ports[e]=q
  rows[i]&=q[local[i][ip]];rows[j]&=q[local[j][jp]]
  return dfs(ports,rows,wild,price,dep+1)
 # Keeping wildcard available is necessary in regions with two escaped cells.
 d0=[np.ones(len(t[4]),dtype=bool) for t in E]
 rs=[np.ones(len(x),dtype=bool) for x in C]
 ok=dfs(d0,rs,[True]*len(names),np.array(price,dtype=np.int64),0)
 return dict(status='unsat' if ok else 'relaxed' if count['model'] else 'limit',counts=dict(count),small_extra=small)

if __name__=='__main__':
 import base64,gzip
 from pathlib import Path
 d,r=(json.load(open(p)) for p in sys.argv[1:3])
 cert=json.loads(gzip.decompress(base64.b85decode(Path(sys.argv[3]).read_bytes().strip())))
 pre=a.replay(d,r,cert)
 dt=a.build(d,r)
 out=run(dt,120-r[5],[0]*dt[-1],1<<20,int(sys.argv[4]),12000)
 print(json.dumps({"preprocessing":pre,**out}))
 if out['status']!='unsat':raise SystemExit(1)
