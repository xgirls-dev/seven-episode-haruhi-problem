"""Single/double ordinary attachment checks and the internal-slot phase lemma."""
from collections import Counter
import json
from pathlib import Path
import runpy

fg = runpy.run_path(str(Path(__file__).with_name("verify-defect17-ordinary-forest.py")))
cls,rot,index = (fg[k] for k in ("cls", "rot", "index"))

def pair_partitions(missing):
    """All unordered disjoint covers of ten classes by two ordinary supports."""
    if len(missing)!=10:
        raise ValueError("the two-attachment proof requires ten missing classes")
    _,masks,by_class=index()
    return [(a,missing-a) for a in by_class.get(min(missing), ()) if a<=missing and missing-a in masks]

def root_obligations(missing):
    """None if no cover can be rooted, else the unique external slot obligations."""
    _, masks, _=index()
    if len(missing)==5:
        a=masks.get(missing)
        return None if a is None else ((a[0],a[1]),)
    pairs=pair_partitions(missing)
    if not pairs:
        return None
    if len(pairs)>1:
        # The only ambiguity is the intersection-two case, and both are cycles.
        assert len(pairs)==2
        assert all(masks[a][0] in b and masks[b][0] in a for a,b in pairs)
        return None
    a,b=pairs[0]
    ar,ap,_=masks[a]
    br,bp,_=masks[b]
    if ar in b and br in a:
        return None
    return tuple((r,p) for r,p in ((ar,ap),(br,bp)) if r not in missing)

def possible(root_entries, missing):
    missing=frozenset(missing)
    roots={cls(e):e for e in root_entries}
    if len(roots)!=len(root_entries) or roots.keys() & missing:
        raise ValueError("malformed class partition")
    req=root_obligations(missing)
    return req is not None and all(c in roots and roots[c]!=rot(p) for c,p in req)

def main():
    _, masks, _ = index()
    a=next(m for m,(_,p,_) in masks.items() if p==(0,1,2,3,4,5,6))
    ar,ap,ae=masks[a]
    counts=Counter()
    distinct=set()
    for b,(br,bp,be) in masks.items():
        if a & b:
            continue
        m=a|b
        assert m not in distinct
        distinct.add(m)
        fs=a|{ar}
        gs=b|{br}
        hits=len(fs & gs)
        covers=pair_partitions(m)
        both=ar in b and br in a
        assert len(covers)==(2 if both else 1)
        assert both==(hits==2)
        if both:
            assert root_obligations(m) is None
            cat="cycle"
        else:
            if ar in b:
                assert be[ar][-1]==bp[0]!=ap[0]==rot(ap)[-1]
            if br in a:
                assert ae[br][-1]==ap[0]!=bp[0]==rot(bp)[-1]
            req=root_obligations(m)
            assert set(req)=={(r,p) for r,p in ((ar,ap),(br,bp)) if r not in m}
            if ar in b or br in a:
                cat="child"
            elif ar==br:
                cat="shared_root_class"
            else:
                cat="distinct_roots"
            # Check the actual previous forest predicate on both legal and
            # phase-blocked orientations in a deterministic stratified slice.
            if sum(counts.values())%29==0 or cat!="distinct_roots":
                d={}
                for rr,_ in req:
                    p=rr
                    for _ in rr:
                        p=rot(p)
                        if all(pr!=rr or p!=rot(pp) for pr,pp in req):
                            d[rr]=p
                            break
                    assert rr in d
                assert possible(tuple(d.values()),m)
                assert fg["forest_possible"](tuple(d.values()),m,2)
                rr,p=req[0]
                d[rr]=rot(p)
                assert not possible(tuple(d.values()),m)
                assert not fg["forest_possible"](tuple(d.values()),m,2)
        counts[cat]+=1
    assert counts=={"cycle":2,"child":40,"shared_root_class":4,"distinct_roots":4854}
    assert len(distinct)==4900
    assert possible((ap,),a) and not possible((rot(ap),),a)
    print(json.dumps(counts,sort_keys=True))

if __name__=="__main__":
    main()
