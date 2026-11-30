"""Whole-cell weighted interface agreement LP and exact integer-price replay."""
from collections import defaultdict
from functools import lru_cache
import json,sys,time
import numpy as np

def build(d,r):
 assert r[1:5]==[d['symbols'],d['borrow'],d['anchor'],d['bound']]
 colors=set(map(str,d['symbols']))
 @lru_cache(None)
 def cell(w):
  t=''.join(c for c in w if c not in colors);return min(t[i:]+t[:i] for i in range(len(t)))
 R=d['rows']
 names=sorted(x[0] for x in r[7]); nbs={p:set() for p in names}
 for _,_,adj,ph in R:
  p=cell(ph[-1])
  for j in adj:
   q=cell(R[j][3][0])
   if p!=q:nbs[p].add(q);nbs[q].add(p)
 nbs={p:sorted(x) for p,x in nbs.items()}
 nind={p:{q:j for j,q in enumerate(nbs[p])} for p in names}
 @lru_cache(None)
 def seam(t):
  x,y=t.split(':');return cell(x),cell(y)
 variants={}; cost={}; escape={}; edges={}
 for p in names:
  for q in nbs[p]:
   if p<q:edges[p,q]={():None,('wildcard',):None}
 z=0
 for p,_,_,kind,_,_,a,more in r[7]:
  layers=[a]+more if kind=='atlas' else []
  local={}
  for k,ls in enumerate(layers):
   for s in ls:
    row=[[] for _ in nbs[p]]
    for t in s.split('|') if s else []:
     b,c=seam(t);assert p in (b,c)
     q=c if p==b else b;row[nind[p][q]].append(t)
    v=tuple(map(tuple,row))
    local.setdefault(v,k)
  escape[p]=len(layers)
  keys=sorted(local);variants[p]=keys
  cost[p]=np.array([local[v] for v in keys],dtype=np.int64)
  for row in keys:
   for q,v in zip(nbs[p],row,strict=True):
    edges[tuple(sorted((p,q)))][v]=None
 eid={}
 for (p,q),vv in sorted(edges.items()):
  eid[p,q]={v:i+z for i,v in enumerate(sorted(vv))}
  z+=len(vv)
 mats={}; tags={}
 for p in names:
  yy=[eid[tuple(sorted((p,q)))] for q in nbs[p]]
  mats[p]=np.array([[a[k] for a,k in zip(yy,x,strict=True)] for x in variants[p]],dtype=np.int64).reshape(-1,len(yy))
  tags[p]=[(np.array(list(a.values()),dtype=np.int64), 1 if p<q else -1) for a,q in zip(yy,nbs[p])]
 return names,nbs,eid,mats,cost,escape,tags,z

def exact_prices(data,price,scale):
 names,nbs,eid,mats,cost,esc,tags,z=data
 assert len(price)==z and scale>0
 price=np.asarray(price,dtype=np.int64)
 # Certified replay is integer arithmetic only, with explicit overflow guard.
 assert max(abs(int(p)) for p in price)*(max(map(len,nbs.values()))+1)+scale*50<2**62
 bounds={}
 for p in names:
  signs=np.array([s for arr,s in tags[p]],dtype=np.int64)
  a=esc[p]*scale+sum(int(np.min(price[v]*s)) for v,s in tags[p])
  if len(cost[p]):a=min(a,int(np.min(cost[p]*scale+(price[mats[p]]*signs).sum(axis=1))))
  bounds[p]=a
 return sum(bounds.values()),bounds

def replay(d,r,c):
 assert c['case']==[d['mask'],d['symbols'],d['borrow'],d['anchor']]
 dt=build(d,r);names,ns,eid,_,_,esc,tags,z=dt
 unit=c['scale'];pw=np.array(c['weights'],dtype=np.int64)
 value,minima=exact_prices(dt,pw,unit)
 assert value==c['units']
 slack=(120-r[5])*unit-value
 assert slack>=0
 colors=set(map(str,d['symbols']))
 @lru_cache(None)
 def cell(w):
  s=''.join(t for t in w if t not in colors);return min(s[i:]+s[:i] for i in range(len(s)))
 @lru_cache(None)
 def pair(t):
  x,y=t.split(':');return tuple(sorted((cell(x),cell(y))))
 n0=n1=0
 for row in r[7]:
  p,n,b,kind,_,_,first,more=row
  if kind!='atlas':continue
  ix={tuple(sorted((p,q))):j for j,q in enumerate(ns[p])}
  def ok(s,k):
   v=[[] for _ in ix]
   for t in s.split('|') if s else []:v[ix[pair(t)]].append(t)
   total=k*unit
   for q,w in zip(ns[p],v,strict=True):
    j=eid[tuple(sorted((p,q)))][tuple(w)]
    total+=int(pw[j])*(1 if p<q else -1)
   return total<=minima[p]+slack
  stay=[]
  for k,layer in enumerate([first]+more):
   keep=[t for t in layer if ok(t,k)];stay.append(keep)
   n0+=len(layer);n1+=len(keep)
  row[6],row[7]=stay[0],stay[1:]
 assert (n0,n1)==(c['before'],c['after'])
 return {"row_bound":r[5]+(value+unit-1)//unit,"before":n0,"kept":n1}

if __name__=='__main__':
 import base64,gzip
 from pathlib import Path
 d,r=(json.load(open(p)) for p in sys.argv[1:3])
 cert=json.loads(gzip.decompress(base64.b85decode(Path(sys.argv[3]).read_bytes().strip())))
 ans=replay(d,r,cert)
 if len(sys.argv)>4:Path(sys.argv[4]).write_text(json.dumps(r)+'\n')
 print(json.dumps(ans))
