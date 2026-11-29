"""Permissive exact-mask completion for cost 137 and retained W=87 or 88."""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import subprocess
import sys
from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location('old', Path(__file__).with_name('verify-defect17-complement.py'))
old = module_from_spec(spec)
spec.loader.exec_module(old)
P = tuple(permutations(old.CANON))
CLASSES = frozenset(map(old.cls, P))

def catalogue(exe, flag):
    output = subprocess.check_output([str(Path(exe).resolve()),flag],text=True)
    return tuple((int(c),tuple(tuple(map(int,e)) for e in es))
                 for c,*es in (line.split() for line in output.splitlines()))

def placements(missing, entries):
    """All relabelings of a normalized first entry into missing."""
    inverse=tuple(entries[0].index(i) for i in old.CANON)
    canon=tuple(map(old.cls,entries))
    for c in sorted(missing):
        for p in phases(c):
            rename=tuple(p[i] for i in inverse)
            # A letter relabel commutes with class membership after normalizing
            # the circular word again. Stop on the first occupied class.
            classes=[c]
            for e in canon[1:]:
                m=old.cls(tuple(rename[i] for i in e))
                if m not in missing:break
                classes.append(m)
            else:
                yield rename,tuple(tuple(rename[i] for i in e) for e in entries),frozenset(classes)

def forest(roots,missing,cost,whole):
    if not missing:return () if cost==0 else None
    masks={}
    loss=5*cost-len(missing)
    for k,es in whole:
        if k>cost or 5*k-len(es)>loss:continue
        for slot,ep,mask in placements(missing,es):
            if old.cls(slot) in mask:raise AssertionError('catalogue slot collision')
            opt=(slot,k,ep,mask)
            for p in mask:masks.setdefault(p,[]).append(opt)
    start=frozenset(roots)
    def attach(selected):
        known=set(start); left=list(selected)
        while left:
            allowed=[x for x in left if any(s in known and s!=old.rot(x[0])
                                          for s in phases(old.cls(x[0])))]
            if not allowed:return False
            for row in allowed:
                known.update(row[2]);left.remove(row)
        return True
    def search(rem,b,chosen,slots):
        if not rem:return chosen if b==0 and attach(chosen) else None
        if b<=0 or len(rem)>5*b:return None
        def eligible(p):
            return [x for x in masks.get(p,()) if x[1]<=b and x[3]<=rem and x[0] not in slots]
        options=min((eligible(p) for p in sorted(rem)),key=len)
        for row in options:
            sol=search(rem-row[3],b-row[1],chosen+(row,),slots|{row[0]})
            if sol is not None:return sol
        return None
    return search(missing,cost,(),frozenset())

@cache
def phases(p):
    return tuple(p[i:]+p[:i] for i in range(7))

def solve(roots, missing, budget, excess, whole, dear):
    w=6*budget-len(missing)
    loss=5*budget-len(missing)
    if w not in (14,15) or not 0<=excess<=3:
        raise ValueError('outside proved scope')
    if loss not in range(5):return None
    if loss<=2:
        result=forest(roots,missing,budget,whole)
        return ((),result) if result is not None else None
    if excess==3:return None # one additional dear seam would exceed the global cap
    for c,es in dear:
        rest_weight=w-(6*c-len(es))
        if rest_weight not in (0,1) or loss!=5*c-len(es):
            continue
        # Promote omitted dear entries to roots: no boundary-seam claim.
        for _,ep,mask in placements(missing,es):
            part=forest((*roots,*ep),missing-mask,budget-c,
                        tuple((k,e) for k,e in whole if k==1))
            if part is not None:return (ep,part)
    return None

def check_cost137(roots,value,weight,excess,whole,dear):
    if weight not in (87,88):raise ValueError('outside proved retained range')
    if any(tuple(sorted(e))!=old.CANON for e in roots):raise ValueError('invalid entry')
    present=frozenset(map(old.cls,roots))
    if len(present)!=len(roots):raise ValueError('duplicate retained class')
    if value not in range(35,40) or len(present)!=6*value+5*weight:return None
    return solve(roots,CLASSES-present,137-value-weight,excess,whole,dear)

def main():
    whole=catalogue(sys.argv[1],'--entries')
    dear=catalogue(sys.argv[1],'--dear-entries')
    assert Counter((c,len(e)) for c,e in whole)=={(1,5):1,(6,29):6,(11,53):81,(13,63):16}
    assert Counter((c,len(e)) for c,e in dear)=={(10,46):2,(11,52):1,(11,51):3}
    # Full-class-mask controls for all normalized templates in the proved range.
    tests=Counter()
    for is_dear,cat in ((False,whole),(True,dear)):
        for c,ep in cat:
            w=6*c-len(ep)
            if w<13:continue
            for target in (14,15):
                if target<w or (is_dear and target-w>1):continue
                extra=target-w; owned=tuple(ep); slots={old.CANON}
                fill=whole[0][1]
                for _ in range(extra):
                    # Attach at any free, phase-eligible known or outside class.
                    ee=frozenset(map(old.cls,owned))
                    for slot in P:
                        if slot in slots or old.rot(slot)==old.cls(slot) or old.cls(slot) in ee:continue
                        out=tuple(tuple(slot[i] for i in e) for e in fill)
                        if not ee.intersection(map(old.cls,out)):
                            owned+=out;slots.add(slot);break
                    else:raise AssertionError('no fixture extension')
                missing=frozenset(map(old.cls,owned))
                roots=tuple(sorted(CLASSES-missing))
                assert check_cost137(roots,35+5*c-len(ep),102-target,0,whole,dear) is not None
                if is_dear:
                    assert check_cost137(roots,35+5*c-len(ep),102-target,3,whole,dear) is None
                tests['dear' if is_dear else 'whole']+=1
    assert tests=={'dear':9,'whole':178}
    # Check internal seams and rows directly, without the enumerator's indices.
    for cost,es in dear:
        sizes=[1]
        for e,f in zip(es,es[1:]):
            if old.tau(e)==f:sizes[-1]+=1
            else:
                assert old.ew(old.inv(e),f)==3
                sizes.append(1)
        assert all(1<=b<=6 for b in sizes) and len(sizes)==cost-2
        assert len(set(map(old.cls,es)))==len(es)

    # Two weight-7 attachments, disjoint and on distinct eligible slots.
    c,ep=next((c,e) for c,e in whole if c==6)
    owned=frozenset(map(old.cls,ep))
    for slot in P:
        if old.cls(slot) in owned or slot==old.CANON or old.rot(slot)==old.cls(slot):continue
        ep2=tuple(tuple(slot[i] for i in e) for e in ep)
        mask2=frozenset(map(old.cls,ep2))
        if not mask2 & (owned|{old.CANON}):break
    else:raise AssertionError('no two-large-component control')
    mask=owned|mask2
    assert check_cost137(tuple(sorted(CLASSES-mask)),37,88,0,whole,dear) is not None

    # Mutate one owned class from the sole weight-14, loss-3 template.
    # Independently enumerate all literal renamings for this negative.
    c,ep=next((c,e) for c,e in dear if len(e)==52)
    owned=frozenset(map(old.cls,ep))
    wrong=(owned-{min(owned)})|{min(CLASSES-owned)}
    assert all(frozenset(old.cls(tuple(p[i] for i in e)) for e in ep)!=wrong for p in P)
    assert check_cost137(tuple(sorted(CLASSES-wrong)),38,88,0,whole,dear) is None
    print('positive replay controls:',dict(tests),'; 9 excess-cap negatives, plus two-component and literal-mask controls')

if __name__=='__main__':main()
