#!/usr/bin/env python3
"""Directly price concrete insertion-route controls using literal phase endpoints."""
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys,json

def rot(w,n=1):return w[n:]+w[:n]
def anchor(w):return rot(w,w.index('1'))
def tau(w):return w[1:6]+w[0]+w[6]
def blocks(w):
    seen=set();out=[];last=""
    for i in range(len(w)-6):
        u=w[i:i+7]
        if len(set(u))!=7 or u in seen:continue
        seen.add(u)
        if not out or rot(last)!=u:out.append([])
        out[-1].append(u);last=u
    assert len(seen)==5040
    return out
@lru_cache(None)
def cost(a,b):
    return 7-next((k for k in range(6,0,-1) if a[-k:]==b[:k]),0)
@lru_cache(None)
def lines():
    out=[]
    for a in '1234567':
        g=tuple(c for c in '1234567' if c!=a)
        for suf in permutations(g[1:]):
            u=g[0]+''.join(suf)+a;x=[]
            for i in range(6):x.append(u);u=tau(u)
            out.append(x)
    return out
def score(w,line,offset,pos,route):
    n=len(route)
    assert sorted(x//7 for x in route)==list(range(n))
    sample=lines()[line]
    where=[sample[(offset+x)%6] for x in range(n)]
    classes={anchor(s) for s in where}
    left=[g for g in blocks(w) if anchor(g[0]) not in classes]
    assert 0<=pos<=len(left)
    pinned=[rot(where[x//7],x%7) for x in route]
    actual=[(g[0],len(g),False) for g in left[:pos]]
    actual +=[(u,7,True) for u in pinned]
    actual +=[(g[0],len(g),False) for g in left[pos:]]
    d={}
    for i,(p,sz,fixed) in enumerate(actual):
        s=[p] if fixed else [rot(p,x) for x in range(7)]
        next={}
        for t in s:
            c=0 if i==0 else min(v+cost(old,t) for old,v in d.items())
            for l in ([7] if sz==7 else range(1,7)):
                e=rot(t,l-1);next[e]=min(next.get(e,10000),c)
        d=next
    return 5047-len(actual)+min(d.values())
def main():
    got=0;groups={}
    for arg in sys.argv[1:]:
        path=Path(arg);n=0
        for r in path.read_text().splitlines():
            if not r.startswith('RELAX_CASE '):continue
            _,f,l,o,p,b,*seq=r.split()
            w=''.join(Path(f).read_text().split())
            assert score(w,int(l),int(o),int(p),list(map(int,seq)))==int(b),r
            n+=1
        assert n>0,path
        groups[path.stem]=n;got+=n
    print(json.dumps({'literal_controls':got,'groups':groups},sort_keys=True))
if __name__=="__main__":main()
