"""Replay with literal tuples, canonical rotations, and no C++ geometry table."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import sys

root = tuple(range(7))
blocks = []
for line in open(sys.argv[1]):
    d, e, q, r, closure, spelling = line.split()
    assert q == r == "0"
    blocks.append((int(d), int(e), spelling))
assert len(blocks) == 65

def mask_class(s):
    k = s.index(0)
    return s[k:]+s[:k]

classes = {s: 1 << i for i, s in enumerate(
    (0,) + p for p in permutations(range(1, 7)))}

@lru_cache(None)
def literal(s, spelling):
    seen = classes[mask_class(s)]
    for c in spelling:
        if c == "A":
            s = s[2:6] + (s[1], s[0], s[6])
            bit = classes[mask_class(s)]
            assert not seen & bit
            seen |= bit
        else:
            for _ in range(int(c)):
                s = s[1:6] + (s[0], s[6])
                bit = classes[mask_class(s)]
                assert not seen & bit
                seen |= bit
    return s, seen

@lru_cache(None)
def tails(s, j):
    prefix = s[j:6]
    return [(prefix + p, classes[mask_class(prefix + p)])
            for p in permutations(tuple(x for x in root if x not in prefix))]

weights = [Counter({(0, 0): 1})]
for _ in range(9):
    nxt = Counter()
    for (d, e), count in weights[-1].items():
        for dd, ee, _ in blocks:
            if d + dd <= 42 and e + ee <= 2:
                nxt[d+dd, e+ee] += count
    weights.append(nxt)
assert weights[9][42, 2] == 32175

@lru_cache(None)
def options(k, d, e):
    return [(dd, ee, word) for dd, ee, word in blocks
            if weights[k-1][d-dd, e-ee] > 0]

def replay(d, e, n, signature):
    visits = [0]*n
    matches = set()
    def extend(s, used, k, deficit, excess, joins, trace):
        visits[k] += 1
        if k == 0:
            assert deficit == excess == sum(joins) == 0
            matches.add(trace)
            return
        opts = options(k, deficit, excess)
        for i, count in enumerate(joins):
            if count == 0:
                continue
            j = i+3
            rem = joins[:i]+(count-1,)+joins[i+1:]
            for t, bit in tails(s, j):
                if used & bit:
                    continue
                for dd, ee, word in opts:
                    end, m = literal(t, word)
                    if not used & m:
                        extend(end, used|m, k-1, deficit-dd, excess-ee,
                               rem, trace+((j,t,word),))
    for dd, ee, word in options(n, d, e):
        end, m = literal(root, word)
        extend(end, m, n-1, d-dd, e-ee, signature, ((0,root,word),))
    print("run", d, e, n, *signature, "visits", *reversed(visits),
          "survivors", len(matches))

assert [len(tails(root,j)) for j in (3,4,5)] == [24,120,720]
for sig in ((1,0,0),(0,1,0),(0,0,1)):
    replay(0,0,2,sig)
for sig in ((6,2,0),(7,0,1)):
    replay(42,2,9,sig)
for sig in ((5,2,0),(6,0,1)):
    replay(42,2,8,sig)
