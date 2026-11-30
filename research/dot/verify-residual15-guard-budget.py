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
sset=bind("solver_set_params",None,ptr,ptr,ptr)
pnew=bind("mk_params",ptr,ptr)
pinc=bind("params_inc_ref",None,ptr,ptr)
pdrop=bind("params_dec_ref",None,ptr,ptr)
pset=bind("params_set_uint",None,ptr,ptr,ptr,uint)

def OR(xs):
 return 'false' if not xs else xs[0] if len(xs)==1 else '(or '+' '.join(xs)+')'

ck=bind("solver_check_assumptions",C.c_int,ptr,ptr,uint,C.POINTER(ptr))
def solve(data,seconds,budget=120,nclass=639):
 R=data["rows"]; low=data["groups"]+[0]
 qs=defaultdict(list); groups=defaultdict(list)
 for i,(g,cs,aa,pp) in enumerate(R):
  for c in cs: qs[c].append(i)
  groups[g if g>=0 else len(low)-1].append(i)
 assert len(qs)==nclass and sum(low)==data["bound"]
 assert 0<=data["bound"]<=budget
 x=[f"r{i}" for i in range(len(R))]
 H=[f"h{g}" for g in range(len(low))]
 script=[f"(declare-const {r} Bool)" for r in x+H]
 def a(s):script.append("(assert "+s+")")
 def pb(kind,vs,b):
  if not vs:return "true" if kind=="le" or b==0 else "false"
  if kind=="eq" and len(vs)==b==1:return vs[0]
  return "((_ pb"+kind+" "+str(b)+" "+" ".join("1" for _ in vs)+") "+" ".join(vs)+")"
 for ids in qs.values(): a(pb("eq",[x[i] for i in ids],1))
 # With a guard set, exactly the minimum number of rows may be used.
 for g,dl in enumerate(low):
  cand=[x[i] for i in groups[g]]
  if dl:a(pb("ge",cand,dl))
  if len(cand)>dl:a(f"(=> {H[g]} "+pb("le",cand,dl)+")")
 # Add redundant binary clauses for classes unique to a capped single-row group.
 private=defaultdict(set)
 for c,v in qs.items():
  gg={R[i][0] for i in v}
  if len(gg)==1:private[next(iter(gg))].add(c)
 for g,dl in enumerate(low):
  if dl!=1 or not private[g]:continue
  for i in groups[g]:
   if not private[g].issubset(R[i][1]):a(f"(or (not {H[g]}) (not {x[i]}))")
 incoming=[[] for _ in R]
 for i,(_,_,out,_) in enumerate(R):
  for j in out:incoming[j].append(i)
 for i,(_,_,out,_) in enumerate(R):
  a(f"(=> {x[i]} {OR([x[j] for j in out])})")
  a(f"(=> {x[i]} {OR([x[j] for j in incoming[i]])})")
 for i in data.get("required_rows",[]):a(x[i])
 t=time.monotonic()
 cfg=cfg_new();cfg_set(cfg,b"unsat_core",b"true");ctx=ctx_new(cfg);cfg_drop(cfg)
 sol=snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
 parse(ctx,sol,"\n".join(script).encode())
 # Only one PB constraint on the small set of cap-guard variables.
 guard=pb("ge",H,len(low)-(budget-sum(low)))
 parse(ctx,sol,("(assert "+guard+")").encode())
 param=pnew(ctx);pinc(ctx,param);pset(ctx,param,symbol(ctx,b"timeout"),int(seconds*1000));sset(ctx,sol,param);pdrop(ctx,param)
 result=ck(ctx,sol,0,None)
 label="unsat" if result==-1 else "selection" if result==1 else reason(ctx,sol).decode()
 ctx_drop(ctx)
 return [label,round(time.monotonic()-t,2)]

if __name__=="__main__":
 inpath, seconds = sys.argv[1:3]
 take=int(sys.argv[3]) if len(sys.argv)>3 else 1000000
 inp=sys.stdin if inpath=="-" else open(inpath,encoding="utf-8")
 for i,l in enumerate(inp):
  if i>=take: break
  d=json.loads(l)
  print(json.dumps([i,d["symbols"],d["borrow"],len(d["rows"]),*solve(d,float(seconds))]),flush=True)


