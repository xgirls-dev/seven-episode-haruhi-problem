"""Subset-rank covering test for the ordinary-ring zero-loop complement."""
import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
import runpy
helpers = runpy.run_path(str(Path(__file__).with_name("verify-ring-cover.py")))
instance, load_rings, positive_controls = (helpers[k] for k in ("instance", "load_rings", "positive_controls"))

def check(n,k,es,c):
    y,d,qs = c["y"],c["d"],c["subsets"]
    assert type(d) is int and d>0 and len(y)==n and all(type(v) is int and v>=0 for v in y)
    terms=[]
    for q,z in qs:
        assert len(set(q))==len(q) and len(q)>=2
        assert all(type(i) is int and 0<=i<n for i in q)
        assert type(z) is int and z>=0
        terms.append((set(q),z))
    assert all(sum(y[v] for v in e)-sum(z*max(0,len(q.intersection(e))-1) for q,z in terms)<=d for e in es)
    return sum(y)-sum(z*(len(q)-1) for q,z in terms)>d*k

def generate(n,k,es,max_rounds):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix, vstack
    from scipy.sparse.csgraph import maximum_flow, breadth_first_order
    m=len(es)
    counts=Counter(p for e in es for p in combinations(e,2))
    subsets={p for p,t in counts.items() if t>=2}
    A=csr_matrix((np.ones(6*m),(np.array(es).ravel(),np.repeat(np.arange(m),6))),shape=(n,m))
    def find(x):
        # Max closure with vertex profits degree_x(v)-1 and ring costs x_e.
        # Anchor one vertex to exclude the empty closure. Capacities are rounded
        # only to choose candidate cuts; every proposed Q is a valid rank row.
        scale=10**6
        fx=np.round(x*scale).astype(np.int64)
        profit=np.asarray(A@fx,dtype=np.int64)-scale
        source,sink=n+m,n+m+1
        rows,cols,vals=[],[],[]
        def arc(u,v,w):
            if w>0:
                rows.append(u);cols.append(v);vals.append(w)
        inf=int(sum(abs(profit))+sum(fx)+1)
        for v,p in enumerate(profit):
            if p>0: arc(source,v,int(p))
            elif p<0: arc(v,sink,int(-p))
        for j,e in enumerate(es):
            arc(n+j,sink,int(fx[j]))
            for v in e: arc(v,n+j,inf)
        M=csr_matrix((vals,(rows,cols)),shape=(sink+1,sink+1),dtype=np.int64).tolil()
        found=set()
        for v in range(n):
            old=M[source,v]
            M[source,v]=inf
            G=M.tocsr()
            M[source,v]=old
            flow=maximum_flow(G,source,sink)
            g=G-flow.flow
            g.data[g.data<=0]=0;g.eliminate_zeros()
            q=tuple(sorted(int(i) for i in breadth_first_order(g,source,directed=True,return_predecessors=False) if i<n))
            if len(q)<3 or len(q)==n or q in found or q in subsets: continue
            z=set(q)
            if sum(x[j]*max(0,len(z.intersection(e))-1) for j,e in enumerate(es))>len(q)-1+1e-7:
                found.add(q)
        return found
    for it in range(max_rounds+1):
        qs=sorted(subsets); qq=[set(q) for q in qs]
        entries=[(i,j,r-1) for i,q in enumerate(qq) for j,e in enumerate(es) if (r:=len(q.intersection(e)))>1]
        ri,ci,va=zip(*entries) if entries else ([],[],[])
        Z=csr_matrix((va,(ri,ci)),shape=(len(qs),m))
        D=vstack([-A,Z],format="csr")
        bound=[len(q)-1 for q in qs]
        r=linprog(np.ones(m), A_ub=D,b_ub=[-1]*n+bound,method="highs")
        if r.status==2 or (r.success and r.fun>k+1e-7):
            z=linprog([-1]*n+bound,A_ub=-D.T,b_ub=np.ones(m),bounds=(0,100),method="highs")
            if not z.success: return "uncertified",None,it,len(qs)
            y=[max(0,int(np.floor(v*10**10))) for v in z.x[:n]]
            a=[max(0,int(np.ceil(v*10**10))) for v in z.x[n:]]
            d=max([10**10]+[sum(y[v] for v in e)-sum(w*max(0,len(q.intersection(e))-1) for q,w in zip(qq,a) if w) for e in es])
            c={"y":y,"d":d,"subsets":[(q,w) for q,w in zip(qs,a) if w]}
            if check(n,k,es,c): return "excluded",c,it,len(qs)
            return "uncertified",None,it,len(qs)
        if not r.success or it==max_rounds:
            return "open",None,it,len(qs)
        # The min objective can lie below k. Separate the exact-budget
        # constraint instead: enlarge total mass to k within the same rows.
        if r.fun<k-1e-7:
            r=linprog(np.zeros(m), A_ub=D,b_ub=[-1]*n+bound,A_eq=[np.ones(m)],b_eq=[k],method="highs")
            # A min-cost certificate cannot establish failure only at k.
            if not r.success: return "exact-budget-open",None,it,len(qs)
        new=find(r.x)
        if not new: return "no-cut",None,it,len(qs)
        subsets.update(new)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path)
    p.add_argument("--check",type=Path)
    p.add_argument("--rounds",type=int,default=12)
    args=p.parse_args()
    here=Path(__file__).resolve().parent
    rings=load_rings(here/"verify-u22-ring.js")
    if args.check:
        data=json.loads(args.check.read_text())
        for row in data:
            n,k,es=instance(int(row["mask"],16),rings)
            assert check(n,k,es,row["certificate"])
        print("verified",len(data));return
    cases=[(g,int(h,16)) for l in (here/"ring-cover-controls.tsv").read_text().splitlines()
           if l.startswith("harder-negative") for g,h in [l.split("\t")]]
    cases += [("positive",m) for m in positive_controls(rings)]
    data=[]
    for j,(group,mask) in enumerate(cases):
        n,k,es=instance(mask,rings)
        status,cert,it,rows=generate(n,k,es,args.rounds)
        if group=="positive": assert status!="excluded"
        print(j,group,status,"round",it,"rank rows",rows,flush=True)
        if cert:
            data.append(dict(mask=format(mask,"x"),certificate=cert))
    if args.out: args.out.write_text(json.dumps(data,separators=(",",":"))+"\n")
if __name__=="__main__":main()
