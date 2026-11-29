"""Relaxed phase-aware completion for actual cost-137 core entries, W >= 89."""
import importlib.util
import subprocess
import sys
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("old", here/"verify-defect17-complement.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

def catalogue(exe):
    rows = subprocess.check_output([str(Path(exe).resolve()), "--entries"], text=True)
    ans = []
    for row in rows.splitlines():
        c, *ep = row.split()
        ep = tuple(tuple(map(int,p)) for p in ep)
        ans.append((int(c),ep))
    assert Counter((c,len(e)) for c,e in ans) == {
        (1,5):1,(2,4):5,(3,9):25,(6,29):6,(6,23):22,(7,29):80,(11,53):81}
    return tuple((c,e) for c,e in ans if (c,len(e)) in {(1,5),(6,29),(11,53)})

def complete(roots, missing, budget, cat):
    """Recognize the rooted-forest relaxation, not the retained geometry."""
    known = frozenset(roots)
    missing = frozenset(missing)
    assert len(known) == len({old.cls(e) for e in known}) == len(roots)
    assert not {old.cls(e) for e in known} & missing
    w = 6*budget-len(missing)
    loss = 5*budget-len(missing)
    if not 0 <= w <= 13:
        raise ValueError("outside proved residual range")
    if not (loss == 0 or (loss == 1 and w >= 7) or (loss == 2 and w == 13)):
        return None
    index = old.candidates(missing,budget,tuple((c,e) for c,e in cat if 6*c-len(e)<=w))
    @cache
    def search(entries, left, used, c):
        if not left:
            return () if c == 0 else None
        for e in entries:
            for slot, cost, ep, mask in index.get(old.cls(e),()):
                if old.rot(slot) == e or slot in used or cost > c or not mask <= left:
                    continue
                rest = search(entries.union(ep),left-mask,used|{slot},c-cost)
                if rest is not None:
                    return ((slot,cost,ep),)+rest
        return None
    return search(known,missing,frozenset(),budget)

def check_cost137(roots, value, weight, cat):
    if not 89 <= weight <= 102:
        raise ValueError("outside proved retained weight range")
    if not all(tuple(sorted(e)) == old.CANON for e in roots):
        raise ValueError("invalid physical entry")
    owners = {old.cls(e) for e in roots}
    if not owners or len(owners) != len(roots):
        raise ValueError("empty or duplicate retained class")
    if len(owners) != 6*value+5*weight or value < 35:
        return None
    missing = {old.cls(e) for e in permutations(old.CANON)}-owners
    return complete(roots,missing,137-value-weight,cat)

def main():
    cat = catalogue(sys.argv[1])
    for typ in [(1,5),(6,29),(11,53)]:
        c, ep = next((c,e) for c,e in cat if (c,len(e)) == typ)
        missing = set(map(old.cls, ep))
        assert len(missing) == typ[1]
        assert complete((old.CANON,),missing,c,cat) is not None
        roots = tuple(sorted({old.cls(e) for e in permutations(old.CANON)}-missing))
        assert check_cost137(roots,35+5*c-len(missing),102-6*c+len(missing),cat) is not None
    c, ep = cat[0]
    assert (c,len(ep)) == (1,5)
    assert complete((old.rot(old.CANON),),set(map(old.cls, ep)),c,cat) is None
    print("controls: three synthetic positives and one slot-phase negative")

if __name__ == "__main__":
    main()
