"""Exact low-weight completion of a fixed physical class mask (Python stdlib)."""
from collections import Counter
from functools import cache
from itertools import permutations

N = 7
CANON = tuple(range(N))

def rot(p):
    return p[1:] + p[:1]

def inv(p):
    return p[-1:] + p[:-1]

def tau(p):
    return p[1:-1] + p[:1] + p[-1:]

def cls(p):
    i = p.index(0)
    return p[i:] + p[:i]

def ew(p, q):
    return next(w for w in range(1, N+1) if p[w:] == q[:N-w])

def succ(p, w):
    return tuple(q for tail in permutations(p[:w])
                 if ew(p, q := p[w:] + tail) == w)

@cache
def catalogue():
    """Normalize the hanging slot to 0123456; return (cost, entries) tuples."""
    slot = CANON
    ans = set()
    # G4/G5 and TR(0..4) <= 5 bound row counts by (6,5).
    for a, maxrows in ((0, 6), (1, 5)):
        for w1 in range(2, 3+a):
            w0 = a+4-w1
            def walk(start, entries, used, rows, holes):
                e = start
                more = []
                uu = set(used)
                for length in range(1, 7):
                    c = cls(e)
                    if c in uu:
                        break
                    uu.add(c)
                    more.append(e)
                    h = holes+6-length
                    if h+6*a <= 11:
                        ee = entries+tuple(more)
                        if len(ee) <= 5*(rows+a) and ew(inv(e), rot(slot)) == w0:
                            ans.add((rows+a, ee))
                        if rows < maxrows:
                            for nxt in succ(inv(e), 3):
                                walk(nxt, ee, uu, rows+1, h)
                    e = tau(e)
            for q in succ(slot, w1):
                walk(q, (), {cls(slot)}, 1, 0)
    return tuple(sorted(ans))

def candidates(missing, budget, cat):
    index = {}
    for cost, ee in cat:
        if cost > budget:
            continue
        pivot = tuple(ee[0].index(i) for i in CANON)
        for c in sorted(missing):
            phase = c
            for _ in CANON:
                slot = tuple(phase[i] for i in pivot)
                phase = rot(phase)
                ep = tuple(tuple(slot[i] for i in e) for e in ee)
                mask = frozenset(map(cls, ep))
                if mask <= missing:
                    index.setdefault(cls(slot), []).append((slot, cost, ep, mask))
    return index

def complete(root_entries, missing, budget, cat):
    """Allow all fixed classes as roots, retaining exact slot eligibility.

    missing can be smaller than the entire complement in synthetic tests.
    Returns a witness or None; raises rather than deciding above weight 11.
    """
    root = {cls(e): e for e in root_entries}
    assert len(root) == len(root_entries)
    missing = frozenset(missing)
    assert not root.keys() & missing and all(cls(p) == p for p in missing)
    weight = 6*budget-len(missing)
    if len(missing) > 5*budget or budget < 0:
        return None
    if weight > 11:
        raise ValueError("outside the proved catalogue")
    # Each exception has weight >= 7, so there can be at most one.
    # D = 5*cost - owned classes is additive. Ordinary rows have D=0.
    loss = 5*budget-len(missing)
    if loss not in {0, 1, 6} or (loss == 1 and weight < 7) or (loss == 6 and weight < 8):
        return None
    index = candidates(missing, budget, cat)

    @cache
    def search(known, remaining, used, b):
        if not remaining:
            return () if b == 0 else None
        if b <= 0 or len(remaining) > 5*b or 6*b-len(remaining) > 11:
            return None
        for e in known:
            for slot, cost, ep, mask in index.get(cls(e), ()):
                if rot(slot) == e or slot in used or cost > b or not mask <= remaining:
                    continue
                sol = search(known.union(ep), remaining-mask, used | {slot}, b-cost)
                if sol is not None:
                    return ((slot, cost, ep),)+sol
        return None
    return search(frozenset(root.values()), missing, frozenset(), budget)

def check_cost137(root_entries, value, weight):
    """Return a relaxed complement witness, or None for a conclusive rejection.

    The caller must supply actual retained items, excluding borrowed entries.
    This function does not test the geometry of those retained items.
    """
    if not 91 <= weight <= 102:
        raise ValueError("retained weight outside the proved range")
    if not all(tuple(sorted(e)) == CANON for e in root_entries):
        raise ValueError("invalid block entry")
    owned = set(map(cls, root_entries))
    if not owned or len(owned) != len(root_entries):
        raise ValueError("duplicate or empty retained entries")
    if len(owned) != 6*(value+weight)-weight:
        return None
    missing = {cls(e) for e in permutations(CANON)} - owned
    return complete(root_entries, missing, 137-value-weight, catalogue())

def main():
    cat = catalogue()
    stats = Counter((c,len(e)) for c,e in cat)
    assert stats == {(1, 5): 1, (2, 4): 5, (3, 9): 25, (6, 29): 6}
    print("normalized options by (cost, owned classes):", sorted(stats.items()))
    cheap = [(c, ee) for c,ee in cat if 6*c-len(ee) <= 6]
    assert len(cheap) == 1 and (cheap[0][0],len(cheap[0][1])) == (1,5)
    # One representative of every exact support and cost admits a witness
    # with the allowed phase; prohibit the original slot in a five-class test.
    root = (CANON,)
    for c,ee in cat:
        assert complete(root, frozenset(map(cls,ee)), c, cat) is not None
    c,ee = cheap[0]
    missing = frozenset(map(cls,ee))
    assert complete((rot(CANON),), missing, c, cat) is None
    # Build a test that needs a nonordinary component plus ordinary fillers.
    # Starting at the same fixed root, grow two more components constructively.
    c, ee = next((c, ee) for c, ee in cat if (c,len(ee)) == (6,29))
    for _ in range(2):
        occupied = set(map(cls, root+ee))
        for e in root+ee:
            for slot in (e[i:]+e[:i] for i in range(N)):
                if rot(slot) == e:
                    continue
                fill = tuple(tuple(slot[i] for i in p) for p in cheap[0][1])
                if not occupied.intersection(map(cls, fill)):
                    break
            else:
                continue
            break
        else:
            raise AssertionError("no ordinary extension for fixture")
        ee += fill
        c += 1
    assert complete(root, frozenset(map(cls,ee)), c, cat) is not None
    # A single exceptional type must account for the entire nonzero loss.
    assert complete(root, frozenset(map(cls,ee[:-1])), c, cat) is None
    # Promote every other class to a synthetic root to test the cost-137 API.
    missing = frozenset(map(cls, ee))
    normalized_roots = {cls(p) for p in permutations(CANON)} - missing
    roots = tuple(sorted(normalized_roots))
    assert CANON in roots
    assert check_cost137(roots, 36, 93) is not None
    assert check_cost137(roots, 37, 93) is None
    print(f"{len(cat)} single-component controls and one mixed control completed; "
          "phase-forbidden and impossible-loss controls rejected")

if __name__ == "__main__":
    main()
