"""Exact index for the zero-retained-excess dear tail, for known block entries."""
from collections import Counter, defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

spec = spec_from_file_location(
    "boundary", Path(__file__).with_name("verify-residual15-join.py")
)
boundary = module_from_spec(spec)
spec.loader.exec_module(boundary)
r, old = boundary.r, boundary.old


def rename(es, p):
    return tuple(tuple(p[x] for x in e) for e in es)


class TailIndex:
    def __init__(self, dear):
        self.rank = {c: i for i, c in enumerate(sorted(r.CLASSES))}
        self.tails = defaultdict(list)
        self.ordinary = {}
        slot = old.CANON
        q, = [e for e in old.succ(slot, 2) if old.cls(e) != old.cls(slot)]
        row = [q]
        for _ in range(4):
            row.append(old.tau(row[-1]))
        assert old.ew(old.inv(row[-1]), old.rot(slot)) == 2
        for p in r.P:
            entries = rename(row, p)
            bits = self.mask(entries)
            assert bits.bit_count() == 5 and not (bits & self.mask((p,)))
            assert bits not in self.ordinary, (p, bits)
            self.ordinary[bits] = p, entries
        for cost, normalization in dear:
            n = len(normalization)
            for p in r.P:
                entries = rename(normalization, p)
                self.tails[6 * cost - n, 5 * cost - n, entries[0][:2]].append(
                    (self.mask(entries), entries)
                )
        assert len(self.ordinary) == 5040
        assert max(map(len, self.tails.values())) == 360

    def mask(self, es):
        return self.class_mask(old.cls(e) for e in es)

    def class_mask(self, classes):
        bits = 0
        for c in classes:
            bits |= 1 << self.rank[c]
        return bits

    def complete(self, roots, last, value, weight, reserved_slots=()):
        """Return (suffix, optional ordinary attachment), or None.

        Scope: the dear branch at W=87/88 and zero retained excess.
        Roots are physical entries, one per retained class; last is the
        final retained block of the kernel. Supply any exact slots
        already used by retained attachments for the optional slot check.
        This is a completion filter, not a validation of retained geometry.
        """
        if weight not in (87, 88) or value not in (38, 39):
            raise ValueError("outside the indexed dear-tail scope")
        if any(tuple(sorted(e)) != old.CANON for e in roots) or last not in roots:
            raise ValueError("invalid roots or terminal block")
        retained = {old.cls(e): e for e in roots}
        if len(retained) != len(roots):
            raise ValueError("duplicate retained class")
        if len(roots) != 6 * value + 5 * weight:
            return None
        missing = ((1 << 720) - 1) ^ self.class_mask(retained)
        residual = 102 - weight
        tail = old.inv(last)
        for w in (15, 14):  # Prefer the single suffix when both forms work.
            extra = residual - w
            if extra not in (0, 1):
                continue
            for mask, es in self.tails.get((w, value - 35, tail[-2:]), ()):
                if mask & missing != mask or old.ew(tail, es[0]) != 5:
                    continue
                left = missing ^ mask
                if not extra:
                    assert not left
                    return es, None
                opt = self.ordinary.get(left)
                if opt is None:
                    continue
                slot, _ = opt
                if slot in reserved_slots:
                    continue
                c = old.cls(slot)
                parent = retained.get(c)
                if parent is None:
                    parent = next((e for e in es if old.cls(e) == c), None)
                if parent is not None and parent != old.rot(slot):
                    return es, opt
        return None


def audit_cross_weight(idx, dear):
    """Find all ambiguities between the two ways to fill a 51-class mask."""
    short = [(i, p, idx.mask(rename(es, p)))
             for i, (c, es) in enumerate(dear) if c == 10 and len(es) == 46
             for p in r.P]
    found = []
    for i, (cost, long) in enumerate(dear):
        if 6 * cost - len(long) != 15:
            continue
        large = idx.mask(long)
        for j, p, small in short:
            if small & large != small:
                continue
            opt = idx.ordinary.get(large ^ small)
            assert opt is not None
            slot, ordinary = opt
            es = rename(dear[j][1], p)
            # This checks all concrete phases, not just occupied class masks.
            assert set(long) == set(es + ordinary)
            assert old.cls(slot) not in {old.cls(e) for e in long}
            seam = lambda tail: {e for e in r.P
                                 if not (idx.mask((e,)) & large)
                                 and old.ew(old.inv(e), tail[0]) == 5}
            allowed = seam(long)
            assert allowed == seam(es)
            last = next(e for e in sorted(allowed) if old.cls(e) != old.cls(slot))
            roots = {c: c for c in r.CLASSES - set(map(old.cls, long))}
            roots[old.cls(last)] = last
            roots[old.cls(slot)] = slot
            # Both choices are compatible with these retained entries.
            assert boundary.allow_kernel_suffix(last, es)
            assert set(idx.ordinary[large ^ small][1]) == set(ordinary)
            assert roots[old.cls(slot)] != old.rot(slot)
            assert idx.complete(tuple(roots.values()), last, 39, 87) == (long, None)
            # The long form does not consume or depend on the ordinary slot.
            assert idx.complete(tuple(roots.values()), last, 39, 87, (slot,)) == (long, None)
            found.append((i, j, p, len(allowed)))
    assert found == [
        (3, 2, (0, 1, 2, 3, 5, 4, 6), 103),
        (4, 0, old.CANON, 87),
    ], found
    print("normalized dual decompositions (long, short, relabeling, seam phases):", found)


def audit(dear):
    idx = TailIndex(dear)
    audit_cross_weight(idx, dear)
    root = idx.ordinary[next(iter(idx.ordinary))][1][0]
    assert root == (2, 3, 4, 5, 6, 1, 0)
    # Compare with the old filter on labeled complete tails and simple
    # phase and mask near-misses. The old filter omits reserved slots.
    tests = Counter()
    normal_ord = idx.ordinary[next(iter(idx.ordinary))][1]
    tiny = ((1, normal_ord),)
    for n, (cost, norm) in enumerate(dear):
        permutations = (r.P[0], r.P[260 + n * 97])
        for p in permutations:
            es = rename(norm, p)
            mask = idx.mask(es)
            slots = [None]
            if 6 * cost - len(es) == 14:
                tail_phase = {old.cls(e): e for e in es}
                for where in ("retained", "suffix"):
                    found = next((s for bits, (s, _) in idx.ordinary.items()
                                  if not (bits & mask)
                                  and ((old.cls(s) in tail_phase) == (where == "suffix"))
                                  and tail_phase.get(old.cls(s)) != old.rot(s)), None)
                    if found is not None:
                        slots.append(found)
            ordmap = {s: ee for s, ee in idx.ordinary.values()}
            for s in slots:
                left = ordmap[s] if s is not None else ()
                occupied = set(map(old.cls, (*es, *left)))
                w, v = 102 - (6 * cost - len(es)) - bool(left), 35 + 5 * cost - len(es)
                pre = [e for e in r.P if old.cls(e) not in occupied
                       and old.ew(old.inv(e), es[0]) == 5]
                for good in (True, False):
                    last = next(e for e in (pre if good else r.P)
                                if old.cls(e) not in occupied
                                and (s is None or old.cls(e) != old.cls(s))
                                and (good or old.ew(old.inv(e), es[0]) != 5))
                    roots = {c: c for c in r.CLASSES - occupied}
                    roots[old.cls(last)] = last
                    if s is not None and old.cls(s) in roots:
                        roots[old.cls(s)] = s
                    entries = tuple(roots.values())
                    expected = boundary.check_zero_excess(entries, last, v, w, tiny, dear)
                    result = idx.complete(entries, last, v, w)
                    assert bool(result) == bool(expected) == good
                    if good and s is not None:
                        assert idx.complete(entries, last, v, w, (s,)) is None
                        tests["reserved-slot negative"] += 1
                        if old.cls(s) in roots:
                            roots[old.cls(s)] = old.rot(s)
                            assert idx.complete(tuple(roots.values()), last, v, w) is None
                            tests["parent-phase negative"] += 1
                    tests["join positive" if good else "join negative"] += 1
    print(len(idx.ordinary), "unique ordinary footprints; checks:", dict(tests))


if __name__ == "__main__":
    audit(r.catalogue(sys.argv[1], "--dear-entries"))
