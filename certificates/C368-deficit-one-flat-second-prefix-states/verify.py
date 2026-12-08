#!/usr/bin/env python3
from itertools import product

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

# Loss = 4 + 2*deficit - number of A steps.
words = ["5"*i + "4" + "5"*(4-i) for i in range(5)]
ts = list(targets())
assert len(ts) == 8
counts = {}
states = {}
for word in words:
    first = list(walk(word, START))
    assert len(first) == 29
    counts[word] = []
    for j, t in enumerate(ts):
        head = "".join(first[-1][i] for i in t)
        head += next(c for c in START if c not in head)
        second = list(walk("55555", head))
        assert len(second) == 30
        whole = first + second
        visited = set(map(rotation_class, whole))
        counts[word].append(len(visited))
        if len(visited) != len(whole):
            continue
        relabel = str.maketrans(whole[-1], START)
        key = frozenset(rotation_class(s.translate(relabel)) for s in whole)
        states.setdefault(key, []).append((word, j))
assert counts == {
    "45555": [59, 30, 53, 53, 53, 53, 59, 30],
    "54555": [53, 30, 49, 48, 49, 48, 53, 30],
    "55455": [53, 36, 50, 53, 50, 53, 53, 36],
    "55545": [53, 42, 51, 53, 51, 53, 53, 42],
    "55554": [53, 48, 53, 59, 53, 59, 53, 48],
}, counts
assert list(states.values()) == [
    [("45555", 0), ("55554", 5)],
    [("45555", 6), ("55554", 3)],
], list(states.values())
print("C368 verified: 36 of 40 prefixes repeat a class; the four survivors give two states.")
