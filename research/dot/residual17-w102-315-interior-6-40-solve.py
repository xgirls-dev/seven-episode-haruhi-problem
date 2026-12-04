import json,sys,math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,vstack,csr_matrix
from time import perf_counter
P0=1000000
def emit(z):
 with open(sys.argv[2], "a", encoding="utf-8") as f:
  f.write(json.dumps(z,separators=(",",":"))+"\n")
for d in json.load(open(sys.argv[1])):
 z={'key':d['key'],'R':d['R']}
 if 'missing' in d:
  emit(dict(z,method='reach',missing=d['missing'][0]));continue
 raw=d['classes'];Q=d['starts'];E=d['ends'];row=d['rows'];S=d['links'];roots=d['roots'];N=len(raw)
 w={c:i for i,c in enumerate(raw)};a={q:N+i for i,q in enumerate(Q)};b={p:N+len(Q)+i for i,p in enumerate(E)};s,t=N+len(Q)+len(E),N+len(Q)+len(E)+1
 if not roots or not d['terminals']:
  emit(dict(z,method='no-root'));continue
 rr=[];cc=[];vv=[];B=[]
 def put(x,u):
  for j,k in x: rr.append(len(B));cc.append(j);vv.append(k)
  B.append(u)
 for q,p,*C in row:put([(w[c],1) for c in C]+[(a[q],1),(b[p],1)],1)
 for p,q in S:put([(b[p],-1),(a[q],-1)],0)
 for q in roots:put([(s,1),(a[q],-1)],0)
 for p in d['terminals']:put([(t,1),(b[p],-1)],0)
 A=coo_matrix((np.array(vv),(rr,cc)),shape=(len(B),t+1)).tocsc()
 c=np.zeros(t+1);c[:N]=-1;c[s]=c[t]=-1
 clock=perf_counter()
 target = d['R']+0.25
 answer=linprog(np.zeros_like(c),A_ub=vstack([A,csr_matrix(c.reshape(1,-1))],format='csc'),b_ub=np.r_[B,-target],bounds=(-8,8),method="highs-ipm",options={"time_limit":4})
 lane='threshold'
 if answer.x is None or float(-c@answer.x)<target-0.00001:
  answer=linprog(c,A_ub=A,b_ub=np.array(B),bounds=(-8,8),method="highs-ipm",options={"time_limit":22})
  lane='maximize'
 z.update({'lane':lane,'solverSec':perf_counter()-clock})

 z.update({'status':answer.status,'nRow':len(row),'nSeam':len(S)})
 if answer.x is None:
  emit(z);continue
 v=np.rint(P0*answer.x).astype(np.int64)
 δ=max([0]+[-int(v[b[p]]+v[a[q]]) for p,q in S])
 for p in E:v[b[p]]+=δ
 v[s]=min(v[a[q]] for q in roots);v[t]=min(v[b[p]] for p in d['terminals'])
 P=max([P0]+[sum(int(v[w[c]]) for c in C)+int(v[a[q]])+int(v[b[p]]) for q,p,*C in row])
 z.update({'lp':float(-c@answer.x),'scale':P,'intObj':int(sum(v[:N])+v[s]+v[t]),'method':'open'})
 if z['intObj']>P*d['R']:
  z.update({'method':'dual','W':[[c,int(v[i])] for c,i in w.items() if v[i]],'A':[[q,int(v[i])] for q,i in a.items() if v[i]],'B':[[p,int(v[i])] for p,i in b.items() if v[i]],'s':int(v[s]),'t':int(v[t])})
 emit(z)
