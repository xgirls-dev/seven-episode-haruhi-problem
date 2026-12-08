#!/usr/bin/env python3
from itertools import combinations, product

START = "1234567"
RAW = START[:6]

def rotation_class(s):
    i = s.index("1")
    return s[i:] + s[:i]

def walk(word, s):
    yield s
    for i, run in enumerate(word):
        for _ in range(int(run)):
            s = s[1:6] + s[0] + s[6]
            yield s
        if i + 1 < len(word):
            s = s[2:6] + s[1] + s[0] + s[6]
            yield s

def targets():
    # Least-significant appended digit first matches the pinned enumerator.
    for rev in product(range(7), repeat=3):
        w = RAW + "".join(str(j + 1) for j in rev[::-1])
        t = w[3:]
        if len(set(t)) != 6:
            continue
        if any(len(set(w[i:i+6])) == 6 or RAW[i:] == t[:6-i]
               for i in (1, 2)):
            continue
        yield tuple(int(c) - 1 for c in t)

# Loss = 4 + 2*deficit - number of A steps; deficit = sum(5-run).
words = ["5"*i + "3" + "5"*(8-i) for i in range(9)]
for i, j in combinations(range(9), 2):
    words.append("".join("4" if k in (i, j) else "5" for k in range(9)))
assert len(words) == len(set(words)) == 45
valid = []
for word in words:
    path = list(walk(word, START))
    if len({rotation_class(s) for s in path}) == len(path):
        valid.append(word)
assert valid == ["555535555"]
first = list(walk(valid[0], START))
assert len(first) == 52
flat = "55555"
assert len({rotation_class(s) for s in walk(flat, START)}) == 30
ts = list(targets())
assert len(ts) == 8
counts = []
for t in ts:
    head = "".join(first[-1][i] for i in t)
    head += next(c for c in START if c not in head)
    whole = first + list(walk(flat, head))
    assert len(whole) == 82
    counts.append(len(set(map(rotation_class, whole))))
assert counts == [82, 54, 77, 76, 77, 76, 82, 54], counts
print("C360 verified: only first corridor indices 0 and 6 are class-disjoint.")
