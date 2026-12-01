#!/usr/bin/env python3
from collections import Counter,defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sys

INF=10000
def phases(u):
    return [u[k:]+u[:k] for k in range(7)]

@lru_cache(None)
def matrix(a,b):
    def seam(u,v):
        for k in range(6,0,-1):
            if u.endswith(v[:k]):return 7-k
        return 7
    return tuple(tuple(seam(u,v) for v in phases(b)) for u in phases(a))

def minima(prices,whole,direction=1):
    if whole:return [prices[(k+direction)%7] for k in range(7)]
    return [min(prices[j] for j in range(7) if j!=(k+direction)%7) for k in range(7)]

def forward(v,a,b,whole):
    m=matrix(a,b)
    return minima([min(v[e]+m[e][s] for e in range(7)) for s in range(7)],whole)

def relaxed(q,one):
    pre=[[0]*7]
    for a,b in zip(q,q[1:]):
        pre.append(forward(pre[-1],a,b,b in one))
    post=[[0]*7 for _ in q]
    for j in range(len(q)-2,-1,-1):
        m=matrix(q[j],q[j+1]);t=minima(post[j+1],q[j+1] in one,-1)
        post[j]=[min(m[e][s]+t[s] for s in range(7)) for e in range(7)]
    assert min(pre[-1])==min(post[0])
    return pre,post

def pair_bound(q,one,pre,post,a,b):
    assert q[a]==q[b] and q[a] not in one and a<b
    if a==0:opening=[0]*7
    else:
        m=matrix(q[a-1],q[a])
        opening=[min(pre[a-1][e]+m[e][s] for e in range(7)) for s in range(7)]
    close=matrix(q[b-1],q[b])
    inter=[]
    for e in range(7):
        v=[INF]*7;v[e]=0
        for i in range(a+1,b):
            v=forward(v,q[i-1],q[i],q[i] in one)
        inter.append([min(v[e]+close[e][s] for e in range(7)) for s in range(7)])
    return 5047-len(q)+min(opening[s]+inter[(s+k-1)%7][(s+k)%7]+post[b][(s+6)%7]
                               for s in range(7) for k in range(1,7))

def main():
    f=Path(sys.argv[1])
    hist=Counter()
    for row in f.read_text().splitlines():
        z=row.split()
        assert z[0]=="FRONTIER"
        q=Path(z[1]).read_text().splitlines()
        cost,cap,base,j=map(int,z[-4:])
        assert (cost,cap,base)==(16000,-1,5904)
        counts=Counter(q)
        assert len(counts)==720 and set(counts.values())<={1,2}
        one={a for a,c in counts.items() if c==1}
        pre,post=relaxed(q,one)
        assert 5047-len(q)+min(pre[-1])==5904
        aa=[i for i,c in enumerate(q) if c==q[j]]
        assert len(aa)==2 and aa[1]==j
        bound=pair_bound(q,one,pre,post,*aa)
        hist[bound]+=1
    print(json.dumps({"single_split_bounds":dict(hist),"total":sum(hist.values())},sort_keys=True))
if __name__=="__main__":main()
