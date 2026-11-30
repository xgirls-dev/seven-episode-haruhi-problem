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


def solve(data,seconds,budget=120,nclasses=639,connect=True):
 from collections import Counter
 R=data["rows"]; low=data["groups"]+[0]
 by=defaultdict(list); groups=defaultdict(list); starts=defaultdict(list); ends=defaultdict(list)
 for i,(g,cs,tt,w) in enumerate(R):
  assert len(w)==len(cs)>0 and len(set(cs))==len(cs)
  for c in cs:by[c].append(i)
  groups[g if g>=0 else len(low)-1].append(i)
  starts[w[0]].append(i);ends[w[-1]].append(i)
 assert len(by)==nclasses and sum(low)==data["bound"] and 0<=sum(low)<=budget
 x=[f"r{i}" for i in range(len(R))];H=[f"h{g}" for g in range(len(low))]
 es=sorted({(w[-1],R[j][3][0]) for i,(_,_,tt,w) in enumerate(R) for j in tt})
 y=[f"e{j}" for j in range(len(es))]
 edgeid={a:j for j,a in enumerate(es)}
 script=[f"(declare-const {r} Bool)" for r in x+H+y]
 def a(t):script.append("(assert "+t+")")
 def pb(kind,vs,k):
  if not vs:return "true" if k==0 or kind=="le" else "false"
  if kind=="eq" and len(vs)==k==1:return vs[0]
  return "((_ pb"+kind+" "+str(k)+" "+" ".join("1" for _ in vs)+") "+" ".join(vs)+")"
 for ids in by.values():a(pb("eq",[x[i] for i in ids],1))
 # The group guards remain useful even with the exact seam cardinality.
 for g,d in enumerate(low):
  cand=[x[i] for i in groups[g]]
  if d:a(pb("ge",cand,d))
  if len(cand)>d:a(f"(=> {H[g]} "+pb("le",cand,d)+")")
 a(pb("ge",H,len(low)-(budget-sum(low))))
 private=defaultdict(set)
 for c,ids in by.items():
  gs={R[i][0] for i in ids}
  if len(gs)==1:private[next(iter(gs))].add(c)
 for g,d in enumerate(low):
  if d==1 and private[g]:
   for i in groups[g]:
    if not private[g].issubset(R[i][1]):a(f"(or (not {H[g]}) (not {x[i]}))")
 pout=defaultdict(list);pin=defaultdict(list)
 for i,(p,q) in enumerate(es):pout[p].append(y[i]);pin[q].append(y[i])
 for f,rr in [(ends,pout),(starts,pin)]:
  for p,v in f.items():
   e=rr[p]
   a(f"(= {OR([x[i] for i in v])} {OR(e)})")
   if len(e)>1:a(pb("le",e,1))
 for i,(_,_,_,w) in enumerate(R):
  p=(w[-1],w[0])
  if p in edgeid:a(f"(or (not {x[i]}) (not {y[edgeid[p]]}))")
 a(pb("eq",y,budget))
 for i in data.get("required_rows",[]):a(x[i])
 t=time.monotonic()
 cfg=cfg_new();ctx=ctx_new(cfg);cfg_drop(cfg)
 sol=snew(ctx,symbol(ctx,b"QF_FD"));sinc(ctx,sol)
 parse(ctx,sol,"\n".join(script).encode())
 cuts=0;rounds=0; last=None
 bs=btype(ctx)
 XA=[const(ctx,symbol(ctx,v.encode()),bs) for v in x]
 YA=[const(ctx,symbol(ctx,v.encode()),bs) for v in y]
 def check_model(model,vs):
  tmp=ptr();ans=[]
  for i,v in enumerate(vs):
   assert m_eval(ctx,model,v,True,C.byref(tmp))
   if get_bool(ctx,tmp)==1:ans.append(i)
  return ans
 def result(label):
  ctx_drop(ctx)
  return [label,round(time.monotonic()-t,2),len(R),len(es),rounds,cuts,last]
 while time.monotonic()-t<seconds:
  rem=max(1,round((seconds-(time.monotonic()-t))*1000))
  param=pnew(ctx);pinc(ctx,param);pset(ctx,param,symbol(ctx,b"timeout"),rem);sset(ctx,sol,param);pdrop(ctx,param)
  status=ck(ctx,sol,0,None)
  if status!=1:return result("unsat" if status==-1 else reason(ctx,sol).decode())
  rounds+=1
  m=sget(ctx,sol);model_inc(ctx,m);rx=check_model(m,XA);ey=check_model(m,YA);model_dec(ctx,m)
  assert len(rx)==len(ey)==budget
  c=Counter(k for i in rx for k in R[i][1]);assert len(c)==nclasses and set(c.values())=={1}
  si={R[i][3][0]:i for i in rx};eo={R[i][3][-1]:i for i in rx}
  assert len(si)==len(eo)==budget
  successor={eo[es[j][0]]:si[es[j][1]] for j in ey}
  assert set(successor)==set(successor.values())==set(rx)
  bad=[(eo[es[j][0]],si[es[j][1]],j) for j in ey if si[es[j][1]] not in R[eo[es[j][0]]][2]]
  if bad:
   parse(ctx,sol,"\n".join(f"(assert (or (not {x[i]}) (not {x[j]}) (not {y[k]})))" for i,j,k in bad).encode())
   cuts+=len(bad);continue
  todo=set(rx);cyc=[]
  while todo:
   v=min(todo);seq=[]
   while v in todo:todo.remove(v);seq.append(v);v=successor[v]
   assert v==seq[0];cyc.append(seq)
  last={"lengths":sorted(map(len,cyc)),"cycles":cyc}
  if len(cyc)==1:return result("ring")
  if not connect:return result("cycle-cover")
  for loop in cyc:
   right={R[i][3][0] for i in loop};left={R[i][3][-1] for i in loop}
   exits=[y[j] for j,(p,q) in enumerate(es) if p in left and q not in right]
   cond=[f"(not {x[i]})" for i in loop]
   parse(ctx,sol,("(assert "+OR(cond+exits)+")").encode())
   cuts+=1
 return result("wall_timeout")

if __name__=="__main__":
 inpath,seconds=sys.argv[1:3]
 inp=sys.stdin if inpath=="-" else open(inpath,encoding="utf-8")
 for i,l in enumerate(inp):
  d=json.loads(l)
  print(json.dumps([i,d["symbols"],d["borrow"],d["bound"],*solve(d,float(seconds))]),flush=True)

