"""Check the marked case where every special seam disappears at a cut."""

from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, rebuild, require
from u24_small_cores import (BASE, Piece, backwards, bit, can_close,
                             check_reversal, normalized, read_wings,
                             reverse_mask, special, spell)


def cuts(bank):
    # Relabel the last state of the first chain to BASE, independently of
    # the outer endpoints. Build that chain backwards, keeping its phase.
    left, right = defaultdict(list), defaultdict(list)
    for d, l, w in read_wings(bank, 24, 8):
        m, t = spell(backwards(BASE), w[::-1])
        left[l].append(Piece(d, l, m, backwards(BASE), t).reverse())
        for q in range(2):
            if l + q > 8:
                continue
            start = special(BASE, q)
            m, t = spell(start, w)
            right[q, l].append(Piece(d, l, m, start, t))

    kept = []
    for q in range(2):
        stats = []
        for loss in range(9-q):
            tests, minimum, single = 0, 720, 0
            for l in range(loss+1):
                for x, y in product(left[l], right[q, loss-l]):
                    d = x.d + y.d
                    if d > 24:
                        continue
                    tests += 1
                    common = x.mask & y.mask
                    if q:
                        require(common & bit(BASE), "missing q endpoint")
                        common ^= bit(BASE)
                    n = common.bit_count()
                    minimum = min(minimum, n)
                    if n != 1:
                        continue
                    single += 1
                    require(loss >= 7-q, "cheaper singleton")
                    if loss == 7 and not q:
                        require(min(x.loss, y.loss) > 0, "adjacent B cuts")
                    if d % 2:
                        continue
                    z = Piece(d, 8-loss-q, x.mask | y.mask, x.start, y.end)
                    require(not z.loss or not can_close(z), "possible mixed cycle")
                    kept.append((z, 1))
            stats.append((tests, minimum, single))
        require([a for a, _, _ in stats] ==
                [9, 90, 507, 2166, 8038, 27712, 89839, 278586, 774164][:9-q], "pair counts")
        require([n for _, n, _ in stats] ==
                ([27, 21, 10, 8, 3, 2, 1, 0] if q else [27, 22, 11, 9, 4, 3, 2, 1, 0]),
                "minimum overlaps")
        require([n for _, _, n in stats] ==
                ([0]*6 + [16, 88] if q else [0]*7 + [4, 39]), "singleton overlaps")
        print("Bq"[q], stats, flush=True)
    check_reversal(kept)
    bodies = sorted(set(normalized(z) for z, _ in kept))
    print(len(kept), "even pairs", len(bodies), "normalized bodies",
          sorted(Counter((z.d, z.loss) for z in bodies).items()), flush=True)
    require(len(kept) == len(bodies) == 71, "unexpected number of pairs")
    require(Counter((z.d, z.loss) for z in bodies) == {
        (0, 0): 1, (2, 0): 6, (2, 1): 4, (4, 0): 12, (4, 1): 4,
        (6, 0): 18, (8, 0): 18, (10, 0): 8}, "unexpected body distribution")
    return bodies


@cache
def bridges(s):
    start = s[:6]
    targets = []
    for p in permutations(s[:3] + s[6], 3):
        word = start + "".join(p)
        if any(len(set(word[i:i+6])) == 6 or start[i:] == word[3:9-i]
               for i in (1, 2)):
            continue
        targets.append(word[3:] + next(x for x in BASE if x not in word[3:]))
    require(len(targets) == 8, "T3 count")
    return targets


def exterior(start, fixed, limit, shapes):
    # Use a literal walk without normalizing wing endpoints. Each layer
    # spends six or more fresh classes even if it has zero numeric cost.
    def extend(s, d, loss, mask):
        yield d, loss, mask
        used = fixed | mask
        for t in bridges(s):
            if used & bit(t):
                continue
            for dd, ll, w in shapes:
                if dd + d > limit or ll + loss > 1:
                    continue
                m, end = spell(t, w)
                if not m & used:
                    yield from extend(end, d+dd, loss+ll, mask | m)
    yield from extend(start, 0, 0, 0)


def complete(bank, bodies):
    wings = read_wings(bank, 24, 1)
    require(len(wings) == 18, "loss-one bank")
    totals = Counter()
    distinct = set()
    for z in bodies:
        choices = [w for w in wings if w[1] <= z.loss]
        limit = 24 - z.d
        # Test BOTH directions without an ordering condition on wing loss.
        left = defaultdict(list)
        for d, l, m in exterior(backwards(z.start), reverse_mask(z.mask), limit, choices):
            left[d, l].append(reverse_mask(m))
        for d, l, m in exterior(z.end, z.mask, limit, choices):
            for a in range(z.loss-l+1):
                k = z.loss-l-a
                for n in left[limit-d, a]:
                    totals['matches', k] += 1
                    if not m & n:
                        totals['physical', k] += 1
                        distinct.add((k, m | n | z.mask))
    print("Exterior", totals, "distinct", len(distinct), flush=True)
    require(totals == {('matches', 0): 17819678, ('matches', 1): 214584,
                       ('physical', 0): 8}, "wing census")
    return distinct


def verify(bank):
    # The only winding-free O/q cycle candidates below the available cap
    # have deficit one. The strand of length four can be placed first.
    for words in [("4",), ("4", "5")]:
        s = BASE
        for w in words:
            s = special(spell(s, w)[1], True)
        require(s != BASE, "possible q cycle")

    profiles = sorted(complete(bank, cuts(bank)))
    data = "".join(f"{k}:{m:x}\n" for k, m in profiles).encode()
    require(len(profiles) == 2 and hashlib.sha256(data).hexdigest() ==
            "85459e07540cd4b37681f427fcfd3a577b18b2be2aea7b62576e712e3310bdb5",
            "unexpected path masks")
    rings = {spell("".join(p), "5")[0] for p in permutations(BASE)}
    require(len(rings) == 840, "ordinary ring count")
    for k, m in profiles:
        require(k == 0 and m.bit_count() == 515, "unexpected class budget")
        covered = m
        for r in rings:
            if (r & m).bit_count() <= 1:
                covered |= r
        missing = 720 - covered.bit_count()
        require(missing == 17, "eligible-ring union")
        print(f"Path {m.bit_count()} classes, {missing} missing after ring union.")
    print("Discarded special seams excluded.")


if __name__ == "__main__":
    for row in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = row.split()
        require(hashlib.sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")
    with TemporaryDirectory(prefix="haruhi-seams-") as tmp:
        verify(rebuild(Path(tmp)))
