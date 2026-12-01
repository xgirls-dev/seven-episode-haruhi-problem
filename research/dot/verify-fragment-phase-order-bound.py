#!/usr/bin/env python3
"""Independent forward relaxation in literal seven-character phases."""
from functools import lru_cache
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys

PIN="05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718"

def blocks(w):
    seen=set()
    visits=[]
    centers=[]
    previous=None
    for i in range(len(w)-6):
        u=w[i:i+7]
        if len(set(u))!=7 or u in seen:continue
        seen.add(u)
        if previous is None or previous[1:]+previous[0]!=u:
            k=u.index("1")
            centers.append(u[k:]+u[:k])
            visits.append(1)
        else:
            visits[-1]+=1
        previous=u
    assert len(seen)==5040
    mult=Counter(centers)
    assert set(mult.values())<={1,2} and len(mult)==720
    count=Counter()
    for u,l in zip(centers,visits):
        count[u]+=l
        assert (l==7)==(mult[u]==1)
    assert set(count.values())=={7}
    return [(u,mult[u]==1) for u in centers]

def rotations(w):return [w[k:]+w[:k] for k in range(7)]
@lru_cache(None)
def distance(u,v):
    # Literal overlap over complete character strings, independently of the
    # native integer encoder and its suffix recurrence. First-occurrence
    # choices are always disjoint, so a zero-length transition is not legal.
    for k in range(6,0,-1):
        if u.endswith(v[:k]):return 7-k
    return 7
@lru_cache(None)
def matrix(a,b):
    return [[distance(u,v) for u in rotations(a)] for v in rotations(b)]

def lower(w):
    g=blocks(w)
    price=[0]*7
    for (left,_),(right,whole) in zip(g,g[1:]):
        starts=[min(x+y for x,y in zip(price,row)) for row in matrix(left,right)]
        nex=[]
        for last in range(7):
            impossible_or_forced=(last+1)%7
            if whole:nex.append(starts[impossible_or_forced])
            else:nex.append(min(v for start,v in enumerate(starts) if start!=impossible_or_forced))
        price=nex
    return 5047-len(g)+min(price),len(g)

def canonical(w):
    def f(s): return s.translate(str.maketrans(s[:7],"1234567"))
    return min(f(w),f(w[::-1]))

def main():
    if len(sys.argv) not in (2,3):
        raise SystemExit("usage: verify-fragment-phase-order-bound.py CATALOGUE [RECONSTRUCTED_WORDS_DIR]")
    data=Path(sys.argv[1]).read_bytes()
    assert sha256(data).hexdigest()==PIN
    words=data.decode("ascii").splitlines()
    known={canonical(w) for w in words}
    assert len(words)==len(known)==98
    out=Counter()
    for w in words:
        assert len(w)==5905 and set(w)==set("1234567")
        v,n=lower(w)
        assert v==5905,(v,n)
        out[n]+=1
    if len(sys.argv)==3:
        got=[]
        for p in Path(sys.argv[2]).glob("winner-*.txt"):
            w=p.read_text().strip()
            assert len(w)==5905 and canonical(w) in known
            blocks(w)
            got.append(canonical(w))
        assert len(got)==len(set(got))==98
    print(json.dumps({"catalogue":98,"relaxed_minimum_5905":98,"visit_count_histogram":dict(sorted(out.items()))},
                     sort_keys=True))
if __name__=="__main__":main()
