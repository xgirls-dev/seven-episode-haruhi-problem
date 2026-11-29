"""Exact bounded two-splice replay for records with a split repeated order."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import argparse
import csv
import hashlib
import random
import numpy as np
from scipy.optimize import linear_sum_assignment

def assignment(c):
    rows, cols = linear_sum_assignment(c)
    n=len(rows); assert list(rows)==list(range(n))
    m=c[rows,cols]
    d=c[:,cols]-m
    u=np.zeros(n,dtype=np.int64)
    for _ in range(n):
        t=np.minimum(u,(d+u[None,:]).min(axis=1))
        if np.array_equal(t,u):break
        u=t
    v=np.empty(n,dtype=np.int64);v[cols]=m-u
    assert np.all(u[:,None]+v[None,:]<=c)
    assert int(u.sum()+v.sum())==int(m.sum())
    return int(m.sum()),cols,c-u[:,None]-v[None,:]

def solve(c,budget,cap=5000,witness=None):
    """Rows A,C,M; columns B,D,M. Returns exact result or unknown."""
    n=len(c); visited=0
    c=c.copy(); inf=budget+1
    def visit():
        nonlocal visited
        if visited>=cap:return None
        visited+=1
        val,z,red=assignment(c)
        if val>budget:return False
        # Any valid solution spends at most slack in total reduced cost.
        # Each internal vertex must lie on a compatible start/end route.
        from scipy.sparse.csgraph import dijkstra
        slack=budget-val
        graph=np.full((n+2,n+2),np.inf)
        graph[:n,2:n]=red[:,2:]
        graph[:n,n:]=red[:,:2]
        if slack<=12:
            graph[graph>slack]=np.inf
            f=dijkstra(np.ma.masked_invalid(graph),directed=True,indices=[0,1],limit=slack)
            b=dijkstra(np.ma.masked_invalid(graph.T),directed=True,indices=[n,n+1],limit=slack)
            if f[0,n]>slack or f[1,n+1]>slack or np.any((f+b).min(axis=0)[2:n]>slack):
                return False
        remain=set(range(2,n))
        paths=[]
        for start in (0,1):
            p=start; arcs=[]
            while True:
                q=int(z[p]);arcs.append((p,q))
                if q<2:break
                remain.remove(q);p=q
            paths.append((q,arcs))
        wrong=[arcs for start,(end,arcs) in enumerate(paths) if end!=start]
        cycles=[]
        while remain:
            start=p=min(remain);arcs=[]
            while True:
                remain.remove(p)
                q=int(z[p]);arcs.append((p,q));p=q
                if p==start:break
            cycles.append(arcs)
        # Each isolated internal cycle needs an exit; each wrong-end path
        # also needs an exit from its start's incumbent component. Their
        # row sets are disjoint, so add the cheapest reduced-cost exits.
        need=cycles+wrong
        if need:
            exits=0
            for arcs in need:
                rows,cols=zip(*arcs)
                outside=sorted(set(range(n)).difference(cols))
                if not outside:return False
                exits+=int(red[np.ix_(rows,outside)].min())
                if exits>slack:return False
        options=[]
        for arcs in need:
            choices=[(i,j) for i,j in arcs if np.count_nonzero(red[i]<=slack)>1]
            if not choices:return False
            choices.sort(key=lambda arc: np.count_nonzero(red[arc[0]]<=slack))
            options.append(choices)
        bad=min(options,key=len) if options else []
        if not bad:
            if witness is not None:witness.extend(map(int,z))
            return True
        # Partition by first omitted arc. Before that position, force the
        # preceding incumbent arcs by barring all competing row successors.
        made=[]
        for i,j in bad:
            old=int(c[i,j]);c[i,j]=inf
            result=visit()
            c[i,j]=old
            if result is not False:return result
            original=c[i].copy();made.append((i,original))
            c[i,:]=inf;c[i,j]=old
        for i,row in reversed(made):c[i,:]=row
        return False
    return visit(),visited

def brute(c):
    n=len(c);best=10**9
    for p in permutations(range(2,n)):
        for k in range(n-1):
            a=(0,*p[:k],0);b=(1,*p[k:],1)
            cost=sum(int(c[i,j]) for path in (a,b) for i,j in zip(path,path[1:]))
            best=min(best,cost)
    return best

def controls():
    rng=np.random.default_rng(863)
    for n in range(2,8):
        for _ in range(20):
            c=rng.integers(0,8,(n,n));c[range(2,n),range(2,n)]=10000
            v=brute(c)
            assert solve(c,v-1)[0] is False
            assert solve(c,v)[0] is True

def weight(a,b):
    return next(t for t in range(8) if a[t:]==b[:7-t])
def missing(total,left,right):
    return sorted(w for w in left.keys()|right.keys() if left[w]+right[w]==total[w])

def distances():
    # Fill exact maximum overlaps last, for all ordered pairs at once.
    orders=[''.join(p) for p in permutations('1234567')]
    dst=np.full((len(orders),len(orders)),7,dtype=np.int8)
    for k in range(1,8):
        pre={};suf={}
        for j,p in enumerate(orders):
            pre.setdefault(p[:k],[]).append(j)
            suf.setdefault(p[-k:],[]).append(j)
        for key,left in suf.items():
            dst[np.ix_(left,pre[key])]=7-k
    return {p:i for i,p in enumerate(orders)},dst,orders

def proof_word(word,idx,perm,orders,endpoints,m,z):
    l,a,r,b=endpoints
    def path(start,start_code,end_code):
        row=start; codes=[start_code]
        while z[row]>=2:
            row=z[row];codes.append(m[row-2])
        assert z[row]==start
        codes.append(end_code)
        return ''.join(orders[q][7-weight(orders[p],orders[q]):]
                       for p,q in zip(codes,codes[1:]))
    result=(word[:idx[l]+7]+path(0,perm[l],perm[a])+
            word[idx[a]+7:idx[r]+7]+path(1,perm[r],perm[b])+word[idx[b]+7:])
    assert len(result)<len(word)
    assert len({result[j:j+7] for j in range(len(result)-6)
                if len(set(result[j:j+7]))==7}) == 5040
    return result

def candidates(loc,g,n):
    # Strictly separated starts for the two inner anchors. The unchanged
    # anchors may share plays; their union stays fixed verbatim.
    x,y=loc
    for a in range(x+1,min(y-1,x+g,n-1)+1):
        for r in range(a+1,y):
            for l in range(max(0,a-g),x):
                for b in range(y+1,min(n-1,r+g)+1):
                    yield l,a,r,b

def record(word,g,index,dst,orders,rng,spread,node_cap):
    assert len(word)==5905
    p=[(i,index[word[i:i+7]]) for i in range(len(word)-6)
       if word[i:i+7] in index]
    idx,perm=zip(*p)
    locs={}
    for i,w in enumerate(perm):locs.setdefault(w,[]).append(i)
    assert len(locs)==5040
    repeats=[x for x in locs.values() if len(x)>1]
    assert all(len(x)==2 for x in repeats)
    split={t for loc in repeats for t in candidates(loc,g,len(p)) if t[3]-t[0]>57}
    far=set()
    while len(far)<spread:
        l,r=sorted(rng.sample(range(len(p)-g),2))
        a,b=l+rng.randint(12,g),r+rng.randint(12,g)
        if idx[r]-idx[a]>=384 and (l,a,r,b) not in split:
            far.add((l,a,r,b))
    if g>30:
        # A stable, bounded sample of split-repeat pairs outside the single-splice scope.
        bank=sorted(split)
        split=set(rng.sample(bank,min(len(bank),spread)))
    cand=split|far
    h=Counter(pairs=len(cand),repeats=len(repeats),split=len(split),far=len(far))
    for l,a,r,b in sorted(cand):
        removed=Counter(perm[l+1:a]+perm[r+1:b])
        m=sorted(w for w,count in removed.items() if count==len(locs[w]))
        cap=idx[a]-idx[l]+idx[b]-idx[r]-1
        c=dst[np.ix_([perm[l],perm[r],*m],[perm[a],perm[b],*m])].astype(np.int64)
        np.fill_diagonal(c[2:,2:],cap+1)
        if max(c.min(axis=1).sum(),c.min(axis=0).sum())>cap:
            h['minima']+=1;continue
        z=[]
        ans,n=solve(c,cap,cap=node_cap,witness=z)
        if ans:
            w=proof_word(word,idx,perm,orders,(l,a,r,b),m,z)
            raise SystemExit('VERIFIED WITNESS '+str(len(w))+' '+w)
        h['unknown' if ans is None else ('assignment' if n==1 else 'branch')]+=1
        if ans is None:h['split_unknown' if (l,a,r,b) in split else 'far_unknown']+=1
        h['nodes']+=n
    return h

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('manifest',type=Path);ap.add_argument('seeds',type=Path)
    ap.add_argument('--gap',type=int,default=30)
    ap.add_argument('--spread',type=int,default=96)
    ap.add_argument('--node-cap',type=int,default=128)
    ap.add_argument('--limit',type=int,default=85)
    a=ap.parse_args()
    controls()
    # Synthetic split repeat: occurrence-count subtraction, not set union.
    assert missing(Counter({1:2,2:3}),Counter({1:1,2:1}),Counter({1:1,2:1}))==[1]
    for n in range(6,12):
        for g in range(2,5):
            for x,y in permutations(range(n),2):
                if x>=y:continue
                from itertools import combinations
                assert set(candidates((x,y),g,n))=={(l,a,r,b)
                    for l,a,r,b in combinations(range(n),4)
                    if l<x<a<r<y<b and a-l<=g and b-r<=g}
    i,d,p=distances()
    with a.manifest.open() as f: files=list(csv.DictReader(f,delimiter='\t'))
    assert len(files)==85
    keys='repeats split far pairs minima assignment branch nodes unknown split_unknown far_unknown'.split()
    rng=random.Random(7329)
    print('\t'.join(['file',*keys]),flush=True)
    for f in files[:a.limit]:
        w=(a.seeds/f['file']).read_text().strip()
        assert hashlib.sha256(w.encode()).hexdigest()==f['sha256_without_newline']
        h=record(w,a.gap,i,d,p,rng,a.spread,a.node_cap)
        assert sum(h[k] for k in ('minima','assignment','branch','unknown'))==h['pairs']
        print('\t'.join([f['file'],*(str(h[k]) for k in keys)]),flush=True)

if __name__=='__main__':main()
