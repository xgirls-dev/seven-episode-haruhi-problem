import ctypes as C
import json
import os
from itertools import combinations
import base64,gzip
import sys
import time
from collections import defaultdict
from bisect import bisect_left

z=C.CDLL("libz3.so.4")
ptr=C.c_void_p; strp=C.c_char_p; uint=C.c_uint
def bind(n,ret,*params):
 f=getattr(z,"Z3_"+n);f.restype=ret;f.argtypes=params;return f
cfg_new=bind("mk_config",ptr)
cfg_set=bind("set_param_value",None,ptr,strp,strp)
cfg_drop=bind("del_config",None,ptr)
ctx_new=bind("mk_context",ptr,ptr)
ctx_drop=bind("del_context",None,ptr)
symbol=bind("mk_string_symbol",ptr,ptr,strp)
snew=bind("mk_solver_for_logic",ptr,ptr,ptr)
sinc=bind("solver_inc_ref",None,ptr,ptr)
parse=bind("solver_from_string",None,ptr,ptr,strp)
reason=bind("solver_get_reason_unknown",strp,ptr,ptr)
btype=bind("mk_bool_sort",ptr,ptr)
const=bind("mk_const",ptr,ptr,ptr,ptr)
sset=bind("solver_set_params",None,ptr,ptr,ptr)
pnew=bind("mk_params",ptr,ptr)
pinc=bind("params_inc_ref",None,ptr,ptr)
pdrop=bind("params_dec_ref",None,ptr,ptr)
pset=bind("params_set_uint",None,ptr,ptr,ptr,uint)

def OR(xs):
 return 'false' if not xs else xs[0] if len(xs)==1 else '(or '+' '.join(xs)+')'

ck=bind("solver_check_assumptions",C.c_int,ptr,ptr,uint,C.POINTER(ptr))
sget=bind("solver_get_model",ptr,ptr,ptr)
model_inc=bind("model_inc_ref",None,ptr,ptr)
model_dec=bind("model_dec_ref",None,ptr,ptr)
m_eval=bind("model_eval",C.c_bool,ptr,ptr,ptr,C.c_bool,C.POINTER(ptr))
get_bool=bind("get_bool_value",C.c_int,ptr,ptr)



def solve(d,r,seconds,oldcuts,replay,forced):
 from functools import lru_cache
 from collections import Counter
 R=d["rows"];markers=set(map(str,d["symbols"]))
 @lru_cache(None)
 def cell(p):
  a="".join(c for c in p if c not in markers);return min(a[i:]+a[:i] for i in range(len(a)))
 cls={}
 for _,cs,_,pp in R:
  for c,p in zip(cs,pp):assert cls.setdefault(p,c)==c
 lit=sorted({(pp[-1],R[j][3][0]) for _,_,e,pp in R for j in e if cell(pp[-1])!=cell(R[j][3][0])})
 E=[f"e{i}" for i in range(len(lit))];eid={":".join(t):v for t,v in zip(lit,E)}
 phases=sorted({x for e in lit for x in e});P={p:f"p{i}" for i,p in enumerate(phases)}
 labels={a[0] for a in r[7]};H={p:f"h{p}" for p in labels}
 levels={r0[0]:[H[r0[0]]]+[f"h{r0[0]}_{j+1}" for j in range(len(r0[7]))] for r0 in r[7]}
 guards=[v for vs in levels.values() for v in vs]
 st=[f"(declare-const {v} Bool)" for v in E+list(P.values())+sorted(guards)]
 def a(v):st.append(f"(assert {v})")
 def pb(kind,vs,k):
  if not vs:return "true" if k==0 or kind=="le" else "false"
  if kind=="eq" and len(vs)==k==1:return vs[0]
  return "((_ pb"+kind+" "+str(k)+" "+" ".join("1" for _ in vs)+") "+" ".join(vs)+")"
 def AND(vs):return "true" if not vs else vs[0] if len(vs)==1 else "(and "+" ".join(vs)+")"
 cIn=defaultdict(list);cOut=defaultdict(list);gIn=defaultdict(list);gOut=defaultdict(list);possible=defaultdict(list)
 for (p,q),e in zip(lit,E):
  x,y=cell(p),cell(q)
  assert p[-1]==q[-1]
  cOut[cls[p]].append(e);cIn[cls[q]].append(e);gOut[x].append(e);gIn[y].append(e)
  a(f"(=> {e} (and {P[p]} {P[q]}))")
 for p,v in P.items():possible[cls[p]].append(v)
 for ar in [cIn,cOut,possible]:
  for vv in ar.values():
   if len(vv)>1:a(pb("le",vv,1))
 extra=120-r[5]
 assert extra>=0
 if extra<len(guards):a(pb("ge",guards,len(guards)-extra))
 for p,q in r[6]["pairs"]:a(f"(or (not {H[p]}) (not {H[q]}))")
 info={}
 for row in r[7]:
  p,n,b,result,nodes,enough,atlas,more=row
  oo,ii=gOut[p],gIn[p]
  a(OR(oo));a(OR(ii));a(pb("eq",oo+[f"(not {v})" for v in ii],len(ii)))
  if result!="atlas":continue
  # Partition seam variables by the neighboring cell. With width 0 use
  # the entire cell signature. Otherwise project onto each neighbor subset.
  universe=set(oo+ii)
  by_neighbor=defaultdict(list)
  for e in sorted(universe):
   x,y=(cell(v) for v in lit[int(e[1:])])
   by_neighbor[y if x==p else x].append(e)
  width=min(len(by_neighbor),int(os.getenv("HARUHI_PORT_WIDTH","1")) or len(by_neighbor))
  ordered=sorted(universe,key=lambda e:(tuple(sorted(cell(x) for x in lit[int(e[1:])])),int(e[1:])))
  bit={e:1<<i for i,e in enumerate(ordered)}
  masks=[];univ=(1<<len(ordered))-1;alltiers=[]
  for neighbors in combinations(sorted(by_neighbor),width):
   es=[e for b in neighbors for e in by_neighbor[b]]
   masks.append(sum(bit[e] for e in es))
  cache={}
  def bdd(bitmap,items,lo,hi,base):
   if lo==hi:return "false"
   if not bitmap:return "true"
   i=bitmap.bit_length()-1;off=1<<i
   m=bisect_left(items,base+off,lo,hi)
   f=bdd(bitmap^off,items,lo,m,base);t=bdd(bitmap^off,items,m,hi,base+off)
   if f==t:return f
   key=(i,f,t)
   if key not in cache:
    v=f"bdd_{p}_{len(cache)}";cache[key]=v
    st.append(f"(declare-const {v} Bool)")
    a(f"(= {v} (ite {ordered[i]} {t} {f}))")
   return cache[key]
  if not atlas:raise ValueError("empty minimum atlas")
  patterns=set()
  for j,(guard,tier) in enumerate(zip(levels[p],[atlas]+more,strict=True)):
   if j:a(f"(=> {levels[p][j-1]} {guard})")
   a(f"(=> {guard} {pb('le',oo,b+j)})")
   for spec in tier:
    chosen={eid[i] for i in spec.split("|") if i}
    assert chosen<=universe
    patterns.add(sum(bit[e] for e in chosen))
   alltiers.append(set(patterns))
   for mask in masks:
    items=sorted({v&mask for v in patterns})
    root=bdd(mask,items,0,len(items),0)
    a(f"(=> {guard} {root})")

  info[p] = (ordered, bit, by_neighbor, alltiers)
 if oldcuts:
  import importlib
  f=importlib.import_module('verify-residual15-fixed-ports')
  nbs={p:sorted(q for q in labels if any(p in (x,y) and q in (x,y) for x,y in {(cell(u),cell(v)) for u,v in lit}) and q!=p) for p in labels}
  dd=f.pattern_domains(d,r,nbs)
  for cut in oldcuts:
   assert all(1<=j<=len(dd[p]) for p,j in cut)
   # Every cell layer is exact; the old inference is on their union.
   assert f.prune(nbs,{p:list({v for layer in dd[p][:j] for v in layer}) for p,j in cut})
   a(OR([f"(not {levels[p][j-1]})" for p,j in cut]))

 a(pb("le",E,120))
 for t in forced:a(eid[t])
 t=time.monotonic();cfg=cfg_new();ctx=ctx_new(cfg);cfg_drop(cfg)
 sol=bind("mk_solver",ptr,ptr)(ctx) if os.getenv("HARUHI_REFINE_DEFAULT") else snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
 parse(ctx,sol,"\n".join(st).encode());B=btype(ctx)
 
 calls=0;cuts=[];counts=defaultdict(int)
 indexed={}
 def supports(p,k,var,truth):
  if (p,k) not in indexed:
   order,b,_,tiers=info[p]
   vals=sorted(tiers[k])
   indexed[p,k]=(vals,(1<<len(vals))-1,{})
  vals,al,idx=indexed[p,k]
  if var not in idx:
   q=bytearray((len(vals)+7)//8)
   b=info[p][1][var]
   for i,x in enumerate(vals):
    if x&b:q[i>>3]|=1<<(i&7)
   idx[var]=int.from_bytes(q,'little')
  return idx[var] if truth else al^idx[var]
 def remaining(p,k,assignment):
  val=None
  for v,t in assignment:
   q=supports(p,k,v,t)
   val=q if val is None else val&q
   if not val:return 0
  return val
 def clause(p,k,assignment,check=True):
  assignment=[tuple(v) for v in assignment]
  assert assignment and len({v for v,_ in assignment})==len(assignment)
  assert 0<=k<len(info[p][3]) and all(v in info[p][1] and type(t) is bool for v,t in assignment)
  if check:assert not remaining(p,k,assignment)
  return "(assert "+OR([f"(not {levels[p][k]})"]+[f"(not {v})" if t else v for v,t in assignment])+")"
 try:
  for c in replay:parse(ctx,sol,clause(*c).encode())
  params=pnew(ctx);pinc(ctx,params);pset(ctx,params,symbol(ctx,b"timeout"),seconds*1000)
  sset(ctx,sol,params);pdrop(ctx,params)
  ans=ck(ctx,sol,0,None)
  print(json.dumps({"status":"unsat" if ans==-1 else "open" if ans==1 else reason(ctx,sol).decode(),"validated_cuts":len(replay),"validated_row_cuts":len(oldcuts)}))
  if ans!=-1:raise SystemExit(1)
 finally:ctx_drop(ctx)

if __name__=="__main__":
 from pathlib import Path
 import subprocess
 d=json.load(open(sys.argv[1]));r=json.load(open(sys.argv[2]))
 data=json.loads(gzip.decompress(base64.b85decode(Path(sys.argv[3]).read_bytes().strip())))
 old=[2,[4,6],'6501234',['3650124','6501234']]
 assert [d['mask'],d['symbols'],d['borrow'],d['anchor']]==data.get('case',old)
 assert r[1:5]==[d['symbols'],d['borrow'],d['anchor'],d['bound']]
 force=Path(__file__).with_name('verify-residual15-forced-port.py')
 forced=data.get('force',[['01235','2136504:3650124']])
 for p,seam in forced:
  subprocess.run([sys.executable,str(force),sys.argv[1],p,seam],check=True)
 solve(d,r,int(sys.argv[4]),data['oldcuts'],data['cuts'],[s for _,s in forced])
