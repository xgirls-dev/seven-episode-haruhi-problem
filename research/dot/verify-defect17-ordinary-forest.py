"""Phase-aware exact cover for ordinary cost-137 complements of weight at most six."""
import itertools
import json
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import random
import runpy

src = Path(__file__).with_name("verify-defect17-complement.py")
base = runpy.run_path(str(src))
CANON, cls, rot = (base[name] for name in ("CANON", "cls", "rot"))

@cache
def index():
    # Independently construct the six-class insertion/deletion fibers.
    groups = defaultdict(set)
    for tail in itertools.permutations(CANON[1:]):
        c = (0,) + tail
        for i, x in enumerate(c):
            without = c[:i] + c[i+1:]
            groups[x, cls_at_min(without)].add(c)
    masks, by_class = {}, defaultdict(list)
    for (x, _), fiber in groups.items():
        assert len(fiber) == 6
        for root in fiber:
            i = root.index(x)
            slot = root[i:] + root[:i]
            # The normalized weight-two attachment visits the five non-slot
            # orders of the first six symbols with slot[0] held at the end.
            e = slot[2:] + (slot[1], slot[0])
            ep = []
            for _ in range(5):
                ep.append(e)
                e = e[1:-1] + e[:1] + e[-1:]
            owned = frozenset(map(cls, ep))
            assert owned == fiber - {root} and owned not in masks
            masks[owned] = (root, slot, dict(zip(map(cls, ep), ep)))
            for c in owned:
                by_class[c].append(owned)
    return groups, masks, by_class

def cls_at_min(t):
    i = t.index(min(t))
    return t[i:] + t[:i]

def forest_possible(root_entries, missing, budget):
    """Equivalent to the existing promoted-root test for weight 0..6."""
    roots = {cls(e): e for e in root_entries}
    missing = frozenset(missing)
    if len(roots) != len(root_entries) or roots.keys() & missing or not all(cls(c) == c for c in missing):
        raise ValueError("malformed class partition")
    if not 0 <= budget <= 6:
        raise ValueError("ordinary-only scope")
    if len(missing) != 5*budget:
        return False
    _, masks, by_class = index()
    allow = {
        c: [m for m in by_class.get(c, ()) if m <= missing and
            (masks[m][0] in missing or
             (masks[m][0] in roots and roots[masks[m][0]] != rot(masks[m][1])))]
        for c in missing
    }

    def forest(chosen):
        owner = {c: j for j, m in enumerate(chosen) for c in m}
        parents = []
        for m in chosen:
            c, p, _ = masks[m]
            j = owner.get(c)
            if j is not None and masks[chosen[j]][2][c] == rot(p):
                return False
            parents.append(j)
        reached = set()
        for i in range(len(parents)):
            on_path = set()
            while i is not None and i not in reached:
                if i in on_path:
                    return False
                on_path.add(i)
                i = parents[i]
            reached.update(on_path)
        return True

    def pack(remaining, chosen):
        if not remaining:
            return forest(chosen)
        choices = min(([m for m in allow[c] if m <= remaining] for c in sorted(remaining)), key=len)
        return any(pack(remaining-m, chosen+(m,)) for m in choices)
    return pack(missing, ())

def main():
    fibers, masks, by_class = index()
    assert (len(fibers), len(masks), len(by_class)) == (840, 5040, 720)
    assert {len(x) for x in by_class.values()} == {35}
    cat = base["catalogue"]()
    (c, ordinary), = [(c, ee) for c,ee in cat if 6*c-len(ee) <= 6]
    assert c == 1
    for owned, (_, slot, ep) in masks.items():
        assert ep == {cls(e): e for p in ordinary for e in [tuple(slot[i] for i in p)]}
    incidence = defaultdict(list)
    for i, fiber in enumerate(fibers.values()):
        for c in fiber:
            incidence[c].append(i)
    pairs = Counter(pair for ids in incidence.values() for pair in itertools.combinations(ids, 2))
    assert set(pairs.values()) == {1, 2}
    fs = list(fibers.values())
    (i, j) = next(pair for pair, n in pairs.items() if n == 2)
    a,b = sorted(fs[i] & fs[j])
    loop1, loop2 = frozenset(fs[i]-{a}), frozenset(fs[j]-{b})
    assert not loop1 & loop2
    loop = loop1 | loop2
    in_loop={m for c in loop for m in by_class[c] if m<=loop}
    assert len(in_loop)==12 and {masks[m][0] for m in in_loop}==loop
    # Every prospective parent lies inside the missing set, even if
    # all other 710 classes are made available as roots.
    all_roots=tuple(sorted(by_class.keys()-loop))
    assert not forest_possible(all_roots,loop,2)
    assert base["complete"](all_roots,loop,2,cat) is None
    assert not forest_possible((),loop,2)
    assert base["complete"]((),loop,2,cat) is None
    first = next(m for m,(_,p,_) in masks.items() if p == CANON)
    assert forest_possible((CANON,),first,1)
    assert not forest_possible((rot(CANON),),first,1)

    # Make real growth trees, plus perturbations and competing support covers.
    rng = random.Random(925)
    universe = sorted(by_class)
    slots = [(m,*masks[m]) for m in sorted(masks,key=lambda m:tuple(sorted(m)))]
    positives=0
    negatives=0
    def compare(rt, missing, b):
        nonlocal positives,negatives
        # Irrelevant roots cannot serve as an attachment parent in either test.
        keys={masks[m][0] for c in missing for m in by_class[c] if m<=missing}
        rr=tuple(e for c,e in rt.items() if c in keys)
        f=forest_possible(rr,missing,b)
        oracle=base["complete"](rr,missing,b,cat) is not None
        assert f==oracle
        positives+=f
        negatives+=not f
        return f
    for budget in range(1,7):
        for i in range(12):
            # Slots are relabeled through the whole catalogue.
            m,c,slot,ep=rng.choice(slots)
            rt={c:slot}
            missing=set(m)
            entries={**rt,**ep}
            for _ in range(budget-1):
                options=[(mm,dd) for mm,pc,pp,dd in slots if pc in entries and
                         entries[pc]!=rot(pp) and not (mm & entries.keys())]
                mm,dd=rng.choice(options)
                entries.update(dd)
                missing.update(mm)
            assert compare(rt,frozenset(missing),budget)
            swap=rng.choice(sorted(missing))
            replace=rng.choice([u for u in universe if u not in entries])
            compare(rt,frozenset(missing-{swap}|{replace}),budget)
            random_missing=frozenset(rng.sample(universe,5*budget))
            synthetic_roots={t:t for t in universe if t not in random_missing}
            compare(synthetic_roots,random_missing,budget)
    assert positives>=72 and negatives>=72
    out={"fibers":len(fibers),"supports":len(masks),"fiberIntersectionHistogram":dict(sorted(Counter(pairs.values()).items())),"matchedPositive":positives,"matchedNegative":negatives,"forcedTwoCycleRejected":True}
    print(json.dumps(out,sort_keys=True))

if __name__ == "__main__":
    main()
