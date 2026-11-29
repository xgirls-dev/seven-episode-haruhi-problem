"""Scope: a single fixed root, ordinary rings, and prescribed A-only rotors."""
import argparse, json, subprocess
from collections import Counter
from itertools import combinations
from pathlib import Path
HERE=Path(__file__).resolve().parent
N=720

def catalogue():
    js="const a=require(process.argv[1]);console.log(JSON.stringify([a.rings,a.rotors]))"
    rings,rotors=json.loads(subprocess.check_output(["node","-e",js,str(HERE/"verify-u22-ring.js")]))
    for bank,size in ((rings,6),(rotors,30)):
        assert bank and len({tuple(e) for e in bank})==len(bank)
        assert all(e==sorted(set(e)) and len(e)==size and min(e)>=0 and max(e)<N for e in bank)
    return rings,rotors

def instance(mask,K,banks):
    assert 0<mask<(1<<N) and K>0
    ids={v:i+1 for i,v in enumerate(i for i in range(N) if not(mask>>i&1))}
    h=len(ids)-29*K
    assert h>=0 and h%5==0
    q=(h//5,K)
    es=[]
    for t,bank in enumerate(banks):
        if not q[t]: continue
        for e in bank:
            x=tuple(sorted(ids.get(v,0) for v in e))
            # A repeated quotient vertex gives a two-edge incidence cycle.
            if len(set(x))==len(x):
                es.append((x,t))
    return len(ids)+1,q,es

def check(n,quota,es,c):
    y,beta,groups=c["y"],c["beta"],c["groups"]
    assert len(y)==n and len(beta)==2
    assert all(type(i) is int and i>=0 for i in y)
    assert all(type(i) is int for i in beta)
    terms=[]
    for vs,z in groups:
        S=set(vs)
        assert len(S)==len(vs) and len(S)>=2 and all(type(v) is int and 0<=v<n for v in S)
        assert type(z) is int and z>=0
        terms.append((S,z))
    for e,t in es:
        assert sum(y[v] for v in e)-sum(z*max(0,len(S.intersection(e))-1) for S,z in terms)<=beta[t]
    return sum(y)-sum(z*(len(S)-1) for S,z in terms)>sum(x*y for x,y in zip(beta,quota))

def proposer(n,quota,es,rounds):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix, vstack, hstack
    from scipy.sparse.csgraph import maximum_flow, breadth_first_order
    m=len(es)
    types={t for e,t in es}
    missing=[t for t,q in enumerate(quota) if q>0 and t not in types]
    if missing:
        cert=dict(y=[0]*n,beta=[-int(t in missing) for t in range(2)],groups=[])
        assert check(n,quota,es,cert)
        return 0,cert
    ij=[(v,j) for j,(e,t) in enumerate(es) for v in e]
    rr,cc=zip(*ij) if ij else ([],[])
    A=csr_matrix((np.ones(len(ij)),(rr,cc)),shape=(n,m))
    T=csr_matrix((np.ones(m),([t for _,t in es],list(range(m)))),shape=(2,m))
    count=Counter(pair for e,t in es for pair in combinations(e,2))
    groups=set()
    def separate(x):
        scale=10**5
        fx=np.rint(x*scale).astype(np.int64)
        profit=np.asarray(A@fx,dtype=np.int64)-scale
        source,sink=n+m,n+m+1
        ii,jj,ww=[],[],[]
        def arc(i,j,w):
            if w>0: ii.append(i);jj.append(j);ww.append(w)
        inf=int(sum(abs(profit))+sum(fx)+1)
        for v,p in enumerate(profit):
            if p>0: arc(source,v,int(p))
            if p<0: arc(v,sink,int(-p))
        for j,(e,t) in enumerate(es):
            arc(n+j,sink,int(fx[j]))
            for v in e: arc(v,n+j,inf)
        G=csr_matrix((ww,(ii,jj)),shape=(sink+1,sink+1),dtype=np.int64).tolil()
        found=set()
        for v in range(n):
            old=G[source,v];G[source,v]=inf
            M=G.tocsr();G[source,v]=old
            flow=maximum_flow(M,source,sink)
            residual=M-flow.flow
            residual.data[residual.data<=0]=0;residual.eliminate_zeros()
            vs=tuple(sorted(int(w) for w in breadth_first_order(residual,source,directed=True,
                                                             return_predecessors=False) if w<n))
            if len(vs)<2 or len(vs)==n or vs in found or vs in groups: continue
            S=set(vs)
            if sum(a*max(0,len(S.intersection(e))-1) for a,(e,t) in zip(x,es))>len(S)-1+1e-7:
                found.add(vs)
        return found
    for stage in range(rounds+2):
        qs=sorted(groups); ss=[set(q) for q in qs]
        entries=[(i,j,r-1) for i,S in enumerate(ss) for j,(e,t) in enumerate(es) if (r:=len(S.intersection(e)))>1]
        rr,cc,dd=zip(*entries) if entries else ([],[],[])
        Z=csr_matrix((dd,(rr,cc)),shape=(len(qs),m))
        B=vstack([-A,Z],format="csr")
        r=linprog(np.zeros(m), A_ub=B,b_ub=[-1]*n+[len(q)-1 for q in qs],
                  A_eq=T,b_eq=quota,method="highs")
        if r.status==2:
            # Signed type prices account for exact, not upper-bound, quotas.
            D=hstack([A.T,-Z.T,-T.T],format="csr")
            z=linprog([-1]*n+[len(q)-1 for q in qs]+list(quota),A_ub=D,b_ub=np.zeros(m),
                      bounds=[(0,1)]*(n+len(qs))+[(None,None)]*2,method="highs")
            if not z.success: return stage,None
            scale=10**10
            y=[max(0,int(np.floor(a*scale))) for a in z.x[:n]]
            weights=[max(0,int(np.ceil(a*scale))) for a in z.x[n:n+len(qs)]]
            terms=[(S,a) for S,a in zip(ss,weights) if a]
            scores=[[] for _ in quota]
            for e,t in es:
                scores[t].append(sum(y[v] for v in e)-sum(a*max(0,len(S.intersection(e))-1) for S,a in terms))
            beta=[max(s) if s else -scale for s in scores]
            cert=dict(y=y,beta=beta,groups=[(q,a) for q,a in zip(qs,weights) if a])
            return stage,cert if check(n,quota,es,cert) else None
        if not r.success or stage==rounds+1: return stage,None
        if stage==0:
            groups={pair for pair,c in count.items() if c>=2}
        else:
            extra=separate(r.x)
            if not extra: return stage,None
            groups.update(extra)

def positive(banks):
    for K,J in ((1,3),(1,32),(2,3),(2,24)):
        used=set();chosen=[]
        for bank,num in ((banks[1],K),(banks[0],J)):
            remaining=num
            for e in bank:
                if not used.intersection(e):
                    used.update(e);chosen.append(e);remaining-=1
                    if not remaining: break
            assert not remaining
        outside={v for e in chosen for v in e[1:]}
        assert len(outside)==29*K+5*J
        yield K,((1<<N)-1)^sum(1<<v for v in outside)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path)
    p.add_argument("--check",type=Path)
    p.add_argument("--rounds",type=int,default=3)
    args=p.parse_args(); banks=catalogue()
    if args.check:
        rows=json.loads(args.check.read_text())
        for r in rows:
            n,q,es=instance(int(r["root"],16),r["rotors"],banks)
            assert check(n,q,es,r["cert"])
        print("exact certificates verified:",len(rows));return
    rows=[]
    for i,line in enumerate((HERE/"rotor-cover-controls.tsv").read_text().splitlines()):
        if not line or line.startswith("#"):continue
        k,h=line.split(":");rows.append(("negative",int(k),int(h,16)))
    rows.extend(("positive",k,h) for k,h in positive(banks))
    results=[]
    for j,(group,k,h) in enumerate(rows):
        n,q,es=instance(h,k,banks)
        stage,cert=proposer(n,q,es,args.rounds)
        print(j,group,k,"rings",q[0],"stage",stage,"excluded" if cert else "open",flush=True)
        if group=="positive":assert not cert
        if cert:results.append(dict(root=format(h,"x"),rotors=k,cert=cert))
    if args.out:args.out.write_text(json.dumps(results,separators=(",",":"))+"\n")
if __name__=="__main__":main()
