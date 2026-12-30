#!/usr/bin/env python3
"""Cross-check exact second-target equivalence against independent literal replays."""
from collections import defaultdict
from pathlib import Path
import sys
from w7d5_third_equiv import groups
census,bank,selected,ledger=sys.argv[1:5]
rows=defaultdict(list)
for l in Path(ledger).read_text().splitlines()[1:]:
    x=list(map(int,l.split()));assert len(x)==19 and x[-1]==0
    p,r,_,z,_,_,a,z2=x[:8];rows[p,r,z,a,z2].append(x)
def exact(key):
    rr=sorted(rows[key],key=lambda x:x[11]);cur=0
    v=[0]*4
    for x in rr:
        if x[11]!=cur:return None
        assert x[12]>cur and x[13:15]==[1,1]
        cur=x[12]
        for i in range(4):v[i]+=x[15+i]
    return tuple(v) if cur==2116749 else None
counters=[0,0,0,0,0]
for l in Path(selected).read_text().splitlines():
    p,r,z,a=map(int,l.split());key=(p,r,z,a)
    blocked,g=groups(census,bank,p,r,z,a)
    counters[0]+=len(blocked)+sum(map(len,g))
    counters[1]+=len(blocked);counters[2]+=len(g)
    for i in blocked:
        v=exact(key+(i,))
        if v is None:continue
        assert v==(0,0,0,0);counters[3]+=1
    for group in g:
        known=[v for i in group if (v:=exact(key+(i,))) is not None]
        if known:
            assert all(v==known[0] for v in known)
            counters[4]+=len(known)-1
print('literal targets',counters[0],'blocked',counters[1],'representatives',counters[2],'audited blocked controls',counters[3],'audited equivalent controls',counters[4])
