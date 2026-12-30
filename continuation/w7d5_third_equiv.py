#!/usr/bin/env python3
"""Exact second-target symmetry for a fixed first-block singleton.

Input selected rows: pattern root first_shard first_block.
The output is scheduling/certificate support only; no exclusion is credited
until every representative interval is verified. The equivalence key is join
length and the complete prior class mask in the new target coordinates.
"""
from pathlib import Path
from collections import defaultdict
import sys
from w7d5_third_geometry import P,cl,literal,census,bankrow,geometry
def groups(censuspath, bankpath, p, r, z, a):
    row=census(censuspath)[r].split()
    assert row[0]=='root' and int(row[1])==r
    _,m=literal(tuple(range(7)),row[7])
    _,j,t,sec=geometry(censuspath,bankpath,p,r,z,a)
    _,_,_,w=bankrow(bankpath,a)
    _,m2=literal(P[t],w)
    assert not m&m2
    union=m|m2
    blocked=[];g=defaultdict(list)
    for i,(j2,t2) in enumerate(sec):
        b=P[t2]
        if cl(b) in union:
            blocked.append(i);continue
        inv=tuple(b.index(x) for x in range(7))
        norm=tuple(sorted(cl(tuple(inv[x] for x in c)) for c in union))
        g[j2,norm].append(i)
    result=list(g.values())
    assert sorted(blocked+[x for group in result for x in group])==list(range(len(sec)))
    return blocked,result
if __name__=='__main__':
    censuspath,bankpath,selected=sys.argv[1:4]
    for l in Path(selected).read_text().splitlines():
        p,r,z,a=map(int,l.split())
        blocked,g=groups(censuspath,bankpath,p,r,z,a)
        for i in blocked:print(p,r,z,a,i,-1)
        for group in g:
            for i in group: print(p,r,z,a,i,group[0])
