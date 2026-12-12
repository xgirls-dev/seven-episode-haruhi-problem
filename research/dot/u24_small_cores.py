"""Direct census and repeat-cut tests for the last small marked U=24 cores."""

from collections import Counter
from functools import cache
from itertools import permutations
from typing import NamedTuple

from u24_chain_bank import require

BASE = "1234567"
INDEX = {"1" + "".join(p): i for i, p in enumerate(permutations(BASE[1:]))}


@cache
def bit(s):
    j = s.index("1")
    return 1 << INDEX[s[j:] + s[:j]]


def ordinary(s):
    return s[1:6] + s[0] + s[6]


def a_move(s):
    return s[2:6] + s[1] + s[0] + s[6]


def special(s, q):
    return s[1:] + s[0] if q else s[2:6] + s[1] + s[6] + s[0]


def backwards(s):
    return s[:6][::-1] + s[6]


FLIP = tuple(bit(backwards(s)) for s in INDEX)


def reverse_mask(mask):
    flipped = 0
    while mask:
        b = mask & -mask
        flipped |= FLIP[b.bit_length() - 1]
        mask ^= b
    return flipped


def normalized(p):
    relabel = str.maketrans(p.start, BASE)
    mask = sum(bit(s.translate(relabel)) for s, i in INDEX.items() if p.mask >> i & 1)
    return Piece(p.d, p.loss, mask, BASE, p.end.translate(relabel))


def check_reversal(items):
    canon = {(normalized(z), x) for z, x in items}
    require(canon == {(normalized(z.reverse()), x) for z, x in items},
            "body bank not closed under reversal")


class Piece(NamedTuple):
    d: int
    loss: int
    mask: int
    start: str
    end: str

    def reverse(self):
        return Piece(self.d, self.loss, reverse_mask(self.mask),
                     backwards(self.end), backwards(self.start))


def small_chains(s=BASE, used=0, d=0, prefix=""):
    """All simple A-chains of deficit at most two, without a loss filter."""
    for length in range(6):
        if bit(s) & used:
            break
        used |= bit(s)
        total = d + 5 - length
        if total <= 2:
            word = prefix + str(length)
            yield total, 5 + 2*total - len(word), word
            yield from small_chains(a_move(s), used, total, word)
        s = ordinary(s)


@cache
def spell(start, word):
    s = start
    mask = 0
    for k, x in enumerate(word):
        if k:
            s = a_move(s)
        mask |= bit(s)
        for _ in range(int(x)):
            s = ordinary(s)
            mask |= bit(s)
    return mask, s


def cores():
    """Continue until blocked, without assuming a minimum for partial charges."""
    chains = list(small_chains())
    require(Counter(d for d, _, _ in chains) == {0: 5, 1: 9, 2: 29}, "small chains")

    def extend(p, trace):
        for q in [False, True]:
            s = special(p.end, q)
            for d, loss, word in chains:
                if p.d + d > 2:
                    continue
                mask, t = spell(s, word)
                if p.mask & mask != (bit(s) if q else 0):
                    continue
                z = Piece(p.d + d, p.loss + loss - (4 if q else 5),
                          p.mask | mask, BASE, t)
                path = trace + f"{1788 if q else 1789},{word};"
                if z.loss <= 9:
                    yield z, path
                yield from extend(z, path)

    for d, loss, word in chains:
        mask, t = spell(BASE, word)
        yield from extend(Piece(d, loss, mask, BASE, t), f"-1,{word};")


def can_close(p):
    return p.start in (a_move(p.end), special(p.end, False))


def feasible(d, remaining):
    return d <= 24 and remaining >= 2*(d % 2)


def extensions(p, remaining, wings):
    """An accounted repeat at the right end. A q merge is free of overlap."""
    for q in [False, True]:
        s = special(p.end, q)
        for d, loss, word in wings:
            cost = loss + 1 + int(q)
            if cost > remaining or p.d + d > 24:
                continue
            mask, t = spell(s, word)
            common = p.mask & mask
            if q:
                require(common & bit(s), "q merge")
                common ^= bit(s)
            if common.bit_count() == 1:
                yield Piece(d, cost, mask, s, t)


def bodies(p, remaining, wings):
    """Try neither, either, or both end cuts before spending the wing budget."""
    left = [None] + [x.reverse() for x in extensions(p.reverse(), remaining, wings)]
    right = [None] + list(extensions(p, remaining, wings))
    for a in left:
        for b in right:
            if a and b and a.mask & b.mask & ~p.mask:
                continue
            cuts = [x for x in (a, b) if x]
            d = p.d + sum(x.d for x in cuts)
            m = remaining - sum(x.loss for x in cuts)
            if not feasible(d, m):
                continue
            z = Piece(d, m, p.mask | (a.mask if a else 0) | (b.mask if b else 0),
                      a.start if a else p.start, b.end if b else p.end)
            require(not (feasible(d, m-1) and can_close(z)), f"mixed closure: {z}")
            yield z, len(cuts)


def write_bodies(path, items):
    with path.open("w", encoding="ascii", newline="\n") as out:
        for z, x in sorted(set(items)):
            print(z.d, z.loss, x, f"{z.mask:x}", z.start, z.end, file=out)


def read_wings(bank, max_d, max_loss):
    return [(int(d), int(l), w) for d, l, w in map(str.split, bank.read_text().splitlines())
            if int(d) <= max_d and int(l) <= max_loss]


def check_plain_cuts(wings):
    """A repeat between two unmarked chains cannot spend more than five."""
    tests = 0
    for d, loss, word in wings:
        if loss > 4:
            continue
        mask, end = spell(BASE, word)
        for q in [False, True]:
            s = special(end, q)
            for e, other, steps in wings:
                if d+e > 23 or loss+other+1+int(q) > 5:
                    continue
                paired, _ = spell(s, steps)
                common = mask & paired
                if q:
                    require(common & bit(s), "missing trivial merge")
                    common ^= bit(s)
                tests += 1
                require(common.bit_count() != 1, "plain repeat cut fits")
    print(f"Plain repeat-cut tests: {tests}", flush=True)


def prepare(directory, bank):
    seen = list(cores())
    counts = Counter((p.d, p.loss) for p, _ in seen)
    require(counts == {(1, 6): 2, (2, 3): 4, (2, 4): 6, (2, 5): 6, (2, 6): 7,
                       (2, 7): 6, (2, 8): 6}, "small marked core counts")
    print("Small marked cores by (deficit, excess)", dict(sorted(counts.items())), flush=True)
    require(len({p for p, _ in seen}) == len(seen), "duplicate bodies")
    wings = read_wings(bank, 23, 5)
    require(len(wings) == 1502, "wing count")
    require(set(wings) == {(d, l, w[::-1]) for d, l, w in wings}, "wing reversal")
    check_plain_cuts(wings)
    for d in (1, 2):
        rows = [(z, x) for p, _ in seen if p.d == d and p.loss >= 4
                for z, x in bodies(p, 9-p.loss, wings)]
        summary = Counter((x, z.loss) for z, x in rows)
        expected = {(0, 3): 2} if d == 1 else {
            (0, 1): 6, (0, 2): 6, (0, 3): 7, (0, 4): 6, (0, 5): 6, (1, 0): 6}
        require(summary == expected, "exterior repeat-cut counts")
        check_reversal(rows)
        print(f"Single core d={d}, bodies by (cuts, remaining)", dict(sorted(summary.items())))
        write_bodies(directory / f"one{d}.tsv", rows)
    pair = [p for p, _ in seen if p.d == 2 and p.loss <= 6]
    require(len(pair) == 23, "pair count")
    check_reversal([(p, 0) for p in pair])
    for p in pair:
        require([x for _, x in bodies(p, 6-p.loss, wings)] == [0], "paired end cut")
    write_bodies(directory / "pair.tsv", [(p, 0) for p in pair])
    for limit in (3, 5):
        items = read_wings(bank, 20 if limit == 3 else 23, limit)
        with (directory / f"w{limit}.tsv").open("w", encoding="ascii", newline="\n") as out:
            for row in items:
                print(*row, file=out)
    return seen
