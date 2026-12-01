#!/usr/bin/env python3
"""All nontrivial one-line subtractions from three ordinary insertion lines."""
from itertools import combinations,permutations
from collections import Counter,defaultdict
import json

alphabet=tuple(range(7))
def circ(p):
    i=p.index(min(p))
    return p[i:]+p[:i]
def incidence():
    v={}
    for a in alphabet:
        others=tuple(b for b in alphabet if b!=a)
        for suffix in permutations(others[1:]):
            p=(others[0],)+suffix
            key=(a,p)
            v[key]=tuple(circ(p[:i]+(a,)+p[i:]) for i in range(1,7))
    return v

def validate_cover(seq,known,goal):
    """Check ownership from the ordered row slots, without using line equations."""
    own=Counter()
    holes=Counter()
    for key,row in seq:
        full=known[key]
        assert 1<=len(row)<=6 and any(tuple(full[(i+j)%6] for j in range(len(row)))==row for i in range(6))
        own.update(row)
        holes.update(set(full)-set(row))
    assert len(seq)==122 and len(own)==720 and set(own.values())=={1}
    assert holes==goal

def main():
    lines=incidence()
    assert len(lines)==840 and len({frozenset(l) for l in lines.values()})==840
    per_class=defaultdict(list)
    per_pair=defaultdict(list)
    for key,row in lines.items():
        for c in row:per_class[c].append(key)
        for a,b in combinations(row,2):per_pair[tuple(sorted((a,b)))].append(key)
    assert len(per_class)==720 and {len(v) for v in per_class.values()}=={7}
    adj=[]
    paircount=Counter()
    for key,row in lines.items():
        rowset=set(row)
        other=set(k for c in row for k in per_class[c])-{key}
        expected={tuple(sorted((row[i],row[(i+1)%6]))) for i in range(6)}
        pairs=set()
        for q in other:
            overlap=tuple(sorted(rowset.intersection(lines[q])))
            assert len(overlap) in (1,2)
            paircount[len(overlap)]+=1
            if len(overlap)==2:pairs.add(overlap)
        assert pairs==expected and all(len(per_pair[p])==2 for p in pairs)
    canonical={a:[(k,v) for k,v in lines.items() if k[0]==a] for a in alphabet}
    assert all(len(v)==120 for v in canonical.values())
    tradeCount=0
    types=Counter()
    distinct=set()
    for key,line in lines.items():
        for shift in (0,1):
            match=[tuple(sorted((line[(i+shift)%6],line[(i+shift+1)%6]))) for i in (0,2,4)]
            ext=[next(x for x in per_pair[p] if x!=key) for p in match]
            assert len(set(ext))==3
            g=Counter()
            cover=[(k,v) for k,v in canonical[key[0]] if k!=key]
            for p,k in zip(match,ext):
                c=lines[k];ix=next(i for i in range(6) if set(p)=={c[i],c[(i+1)%6]})
                cover.append((k,(c[ix],c[(ix+1)%6])))
                g.update(c)
            g.subtract(line)
            assert min(g.values())>=0 and g.total()==12
            g=+g
            # No full insertion line can be subtracted with coefficients >=0.
            assert not any(all(g[x] for x in l) for l in lines.values())
            validate_cover(cover,lines,g)
            tradeCount+=1
            types[tuple(sorted(g.values()))]+=1
            distinct.add(tuple(sorted(g.items())))
    assert tradeCount==1680
    print(json.dumps({"lines":len(lines),"ordered_line_intersections":list(sorted(paircount.items())),
       "trades":tradeCount,"distinct_hole_multisets":len(distinct),"multiplicity_types":list(sorted(types.items()))},sort_keys=True))
if __name__=="__main__":main()
