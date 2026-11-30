
import ctypes as C
import json
import sys
import time
from collections import defaultdict
from functools import lru_cache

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

def has_small_hitting_set(cores,k):
 # Independent finite certificate check: the recorded conflicts must be
 # impossible to hit with k exceptional groups, even ignoring their order.
 family=tuple(sorted({tuple(sorted(c)) for c in cores},key=lambda c:(len(c),c)))
 @lru_cache(None)
 def search(family,k):
  if not family:return True
  if not k:return False
  return any(search(tuple(c for c in family if g not in c),k-1) for g in family[0])
 return search(family,k)
ck=bind("solver_check_assumptions",C.c_int,ptr,ptr,uint,C.POINTER(ptr))
core_get=bind("solver_get_unsat_core",ptr,ptr,ptr)
core_size=bind("ast_vector_size",uint,ptr,ptr)
core_elem=bind("ast_vector_get",ptr,ptr,ptr,uint)
ast_string=bind("ast_to_string",strp,ptr,ptr)
def solve(data,seconds):
 R=data["rows"]; low=data["groups"]+[0]
 qs=defaultdict(list); groups=defaultdict(list)
 for i,(g,cs,aa,pp) in enumerate(R):
  for c in cs: qs[c].append(i)
  groups[g if g>=0 else len(low)-1].append(i)
 assert len(qs)==639 and sum(low)==data["bound"]
 assert 0<=data["bound"]<=120
 x=[f"r{i}" for i in range(len(R))]
 H=[f"h{g}" for g in range(len(low))]
 script=[f"(declare-const {r} Bool)" for r in x+H]
 def a(s):script.append("(assert "+s+")")
 def pb(kind,vs,b):
  if not vs:return "true" if b==0 else "false"
  if kind=="eq" and len(vs)==b==1:return vs[0]
  return "((_ pb"+kind+" "+str(b)+" "+" ".join("1" for _ in vs)+") "+" ".join(vs)+")"
 for ids in qs.values(): a(pb("eq",[x[i] for i in ids],1))
 for g,dl in enumerate(low):
  cand=[x[i] for i in groups[g]]
  if dl:a(pb("ge",cand,dl))
  if len(cand)>dl:a(f"(=> {H[g]} "+pb("le",cand,dl)+")")
 incoming=[[] for _ in R]
 for i,(_,_,out,_) in enumerate(R):
  for j in out:incoming[j].append(i)
 for i,(_,_,out,_) in enumerate(R):
  a(f"(=> {x[i]} {OR([x[j] for j in out])})")
  a(f"(=> {x[i]} {OR([x[j] for j in incoming[i]])})")
 t=time.monotonic()
 cfg=cfg_new();cfg_set(cfg,b"unsat_core",b"true");ctx=ctx_new(cfg);cfg_drop(cfg)
 sol=snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
 parse(ctx,sol,"\n".join(script).encode())
 aa=[const(ctx,symbol(ctx,i.encode()),btype(ctx)) for i in H]
 seen=set();cores=[];hits=0;reason0=None
 def test(exc,room):
  nonlocal hits,reason0
  if exc in seen:return True
  if time.monotonic()-t>seconds:
   reason0="wall_timeout";return False
  seen.add(exc)
  for core in cores:
   if not core.intersection(exc):break
  else:
   hits+=1
   param=pnew(ctx);pinc(ctx,param);pset(ctx,param,symbol(ctx,b"timeout"),max(1,round((seconds-(time.monotonic()-t))*1000)));sset(ctx,sol,param);pdrop(ctx,param)
   active=[v for i,v in enumerate(aa) if i not in exc]
   result=ck(ctx,sol,len(active),(ptr*len(active))(*active))
   if result==1:reason0="selection";return False
   if result!= -1:reason0=reason(ctx,sol).decode();return False
   out=core_get(ctx,sol)
   core=frozenset(int(ast_string(ctx,core_elem(ctx,out,i)).decode()[1:]) for i in range(core_size(ctx,out)))
   assert all(0<=g<len(low) for g in core) and not core.intersection(exc)
   cores.append(core)
  if not room or not core:return True
  return all(test(exc|{g},room-1) for g in sorted(core))
 feas=not test(frozenset(),120-sum(low))
 if not feas:assert not has_small_hitting_set(cores,120-sum(low))
 ctx_drop(ctx)
 return [reason0 if feas else "unsat",round(time.monotonic()-t,2),hits,len(seen),[sorted(x) for x in cores]]

if __name__=="__main__":
 inpath, seconds = sys.argv[1:3]
 take=int(sys.argv[3]) if len(sys.argv)>3 else 1000000
 inp=sys.stdin if inpath=="-" else open(inpath,encoding="utf-8")
 for i,l in enumerate(inp):
  if i>=take: break
  d=json.loads(l)
  print(json.dumps([i,d["symbols"],d["borrow"],len(d["rows"]),*solve(d,float(seconds))]),flush=True)
