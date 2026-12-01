#!/usr/bin/env python3
"""Exact integer row lattice and binary short-hole quotient for 7 symbols."""
from collections import Counter
from itertools import combinations, permutations
import json

N = 7
V = [(0,) + p for p in permutations(range(1, N))]
J = {v: i for i, v in enumerate(V)}

def circle(p):
    j = p.index(min(p))
    return p[j:] + p[:j]

def deletion_lines():
    out = {}
    for i, p in enumerate(V):
        for a in range(N):
            k = a, circle(tuple(x for x in p if x != a))
            out.setdefault(k, []).append(i)
    return {tuple(v) for v in out.values()}, list(out.values())

def insertion_lines():
    out = set()
    for a in range(N):
        other = tuple(x for x in range(N) if x != a)
        for tail in permutations(other[1:]):
            p = (other[0],) + tail
            out.add(tuple(sorted(J[circle(p[:j]+(a,)+p[j:])] for j in range(1,N))))
    return out

def integral_pivots(lines):
    piv = {}
    size = 0
    for src in lines:
        v = {j: 1 for j in src}
        while v:
            k = max(v)
            p = piv.get(k)
            if p is None:
                assert abs(v[k]) == 1, (k, v[k])
                # Negation, not Euclidean division or rational scaling.
                if v[k] < 0:
                    v = {j: -c for j,c in v.items()}
                piv[k] = v
                size = max(size,max(map(abs,v.values())))
                break
            a = v[k]
            for j,c in p.items():
                z = v.get(j,0) - a*c
                if z:
                    v[j] = z
                elif j in v:
                    del v[j]
    assert len(piv) == 493 and size == 2
    return piv

def integer_quotient(piv):
    # Pivot k expresses e_k in terms of earlier e_j and all pivots are +1.
    free = [j for j in range(len(V)) if j not in piv]
    assert len(free)==227
    ix = {i:k for k,i in enumerate(free)}
    Q = []
    for i in range(len(V)):
        if i in ix:
            c = [0]*len(free)
            c[ix[i]]=1
        else:
            c = [0]*len(free)
            for j,y in piv[i].items():
                if j==i:
                    continue
                assert j<i
                for k,x in enumerate(Q[j]):
                    c[k]-=x*y
        Q.append(c)
    return Q

def independent_binary(lines):
    # Reverse the pivot direction and use newly generated insertion lines.
    piv={}
    for line in sorted(lines):
        r=sum(1<<i for i in line)
        while r:
            k=(r&-r).bit_length()-1
            if k not in piv:
                piv[k]=r
                break
            r^=piv[k]
    free=[i for i in range(len(V)) if i not in piv]
    ids={i:j for j,i in enumerate(free)}
    v=[0]*len(V)
    for i in range(len(V)-1,-1,-1):
        if i in ids:
            v[i]=1<<ids[i]
        else:
            m=piv[i]^(1<<i)
            while m:
                x=m&-m
                v[i]^=v[x.bit_length()-1]
                m^=x
    for a in lines:
        x=0
        for i in a:x^=v[i]
        assert x==0
    assert len(piv)==493 and len(set(v))==720 and 0 not in v
    pair={a^b for a,b in combinations(v,2)}
    assert len(pair)==258840 and 0 not in pair
    return v,pair

def edge_vector(p):
    g=[0]*21
    pair={x:i for i,x in enumerate(combinations(range(N),2))}
    for a,b in zip(p,p[1:]+p[:1]):
        g[pair[min(a,b),max(a,b)]]+=1 if a<b else -1
    return g

def main():
    ds, rows=deletion_lines()
    ins=insertion_lines()
    assert ds==ins and len(ds)==840 and all(len(l)==6 for l in ds)
    piv=integral_pivots(rows)
    Q=integer_quotient(piv)
    for r in ins:
        assert all(sum(Q[i][j] for i in r)==0 for j in range(227))
    # Over Z the displayed quotient is the actual quotient, not just a
    # relaxation: the triangular integral relations have pivots +1.
    # Over GF(2) independently check the same column/pair uniqueness.
    v,pairs=independent_binary(ins)
    indr={sum((x&1)<<j for j,x in enumerate(row)) for row in Q}
    assert len(indr)==720 and 0 not in indr
    assert len({a^b for a,b in combinations(indr,2)})==258840
    W=[edge_vector(p) for p in V]
    for r in ins:
        assert all(sum(W[i][j] for i in r)%5==0 for j in range(21))
    reverse={i:J[circle(V[i][::-1])] for i in range(len(V))}
    assert all(reverse[i]!=i and reverse[reverse[i]]==i and
               all(a==-b for a,b in zip(W[i],W[reverse[i]])) for i in range(len(V)))
    print(json.dumps({"lines":len(ins),"classes":len(V),"integer_unit_pivots":len(piv),
        "integer_quotient":227,"binary_nonzero_singles":len(set(v)),"binary_nonzero_pairs":len(pairs),
        "adjacency_mod5_checks":len(ins)*21,
        "max_entry":max(abs(c) for q in Q for c in q)},sort_keys=True))
if __name__=="__main__":
    main()
