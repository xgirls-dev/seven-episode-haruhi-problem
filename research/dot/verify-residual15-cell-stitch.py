import ctypes as C
import json
import sys
import time
from collections import defaultdict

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



def solve(d,r,seconds):
 from collections import Counter
 R=d["rows"];markers=set(map(str,d["symbols"]))
 def cell(p):
  a="".join(c for c in p if c not in markers);return min(a[i:]+a[:i] for i in range(len(a)))
 cls={}
 for _,cs,_,pp in R:
  for c,p in zip(cs,pp):assert cls.setdefault(p,c)==c
 lit=sorted({(pp[-1],R[j][3][0]) for _,_,e,pp in R for j in e if cell(pp[-1])!=cell(R[j][3][0])})
 E=[f"e{i}" for i in range(len(lit))];eid={":".join(t):v for t,v in zip(lit,E)}
 phases=sorted({x for e in lit for x in e});P={p:f"p{i}" for i,p in enumerate(phases)}
 labels={a[0] for a in r[7]};H={p:f"h{p}" for p in labels}
 st=[f"(declare-const {v} Bool)" for v in E+list(P.values())+sorted(H.values())]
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
 pair=r[6]["matching"];coupled={c for e in pair for c in e}
 assert r[5]+len(pair)==120 and len(coupled)==2*len(pair)
 for p,q in pair:a(f"(xor {H[p]} {H[q]})")
 for p in sorted(labels-coupled):a(H[p])
 for row in r[7]:
  p,n,b,result,nodes,enough,atlas=row
  oo,ii=gOut[p],gIn[p]
  a(OR(oo));a(OR(ii));a(pb("eq",oo+[f"(not {v})" for v in ii],len(ii)))
  if result!="atlas":continue
  universe=set(oo+ii);alts=[]
  if not atlas:raise ValueError("empty minimum atlas")
  for spec in atlas:
   chosen={eid[i] for i in spec.split("|") if i}
   assert chosen<=universe
   alts.append(AND(sorted(chosen)+[f"(not {e})" for e in sorted(universe-chosen)]))
  a(f"(=> {H[p]} {OR(alts)})")
 t=time.monotonic();cfg=cfg_new();ctx=ctx_new(cfg);cfg_drop(cfg)
 sol=snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
 parse(ctx,sol,"\n".join(st).encode());B=btype(ctx)
 xs=[const(ctx,symbol(ctx,e.encode()),B) for e in E]
 calls=0
 while time.monotonic()-t<seconds:
  rem=max(1,int(1000*(seconds-(time.monotonic()-t))))
  pp=pnew(ctx);pinc(ctx,pp);pset(ctx,pp,symbol(ctx,b"timeout"),rem);sset(ctx,sol,pp);pdrop(ctx,pp)
  ans=ck(ctx,sol,0,None);calls+=1
  if ans!=1:
   label="unsat" if ans==-1 else reason(ctx,sol).decode();ctx_drop(ctx);return [label,calls,round(time.monotonic()-t,2),len(E)]
  m=sget(ctx,sol);model_inc(ctx,m);tmp=ptr()
  chosen=[]
  for z,v in enumerate(xs):
   assert m_eval(ctx,m,v,True,C.byref(tmp))
   if get_bool(ctx,tmp)==1:chosen.append(lit[z])
  model_dec(ctx,m)
  dgraph=defaultdict(list)
  for p,q in chosen:dgraph[cell(p)].append(cell(q))
  seed=min(labels);seen={seed};work=[seed]
  while work:
   for q in dgraph[work.pop()]:
    if q not in seen:seen.add(q);work.append(q)
  if seen==labels:
   ctx_drop(ctx);return ["port-selection",calls,round(time.monotonic()-t,2),len(E),len(chosen)]
  cut=[e for (p,q),e in zip(lit,E) if cell(p) in seen and cell(q) not in seen]
  parse(ctx,sol,("(assert "+OR(cut)+")").encode())
 ctx_drop(ctx);return ["wall_timeout",calls,round(time.monotonic()-t,2),len(E)]


if __name__=="__main__":
 for l,k in zip(open(sys.argv[1]),open(sys.argv[2]),strict=True):
  d=json.loads(l);r=json.loads(k)
  assert r[1:5]==[d['symbols'],d['borrow'],d['anchor'],d['bound']]
  low=r[5]+len(r[6]['matching'])
  result=["row-bound",low] if low>120 else solve(d,r,float(sys.argv[3])) if low==120 else ["open-below-bound",low]
  print(json.dumps([d["mask"],d["symbols"],d["borrow"],d["anchor"],*result]),flush=True)
