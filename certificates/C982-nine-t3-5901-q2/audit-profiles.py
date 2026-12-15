#!/usr/bin/env python3
"""Recompute eligible profiles, orientation roots, and the bulk shard census."""
import bisect
import collections
import csv
import sys

LIMIT = (42, 12, 2)
HOLES = [138039, 318857, 579697, 654292, 929236, 984843, 1230147,
         1338021, 1539711, 1539729]

def split(total, p):
    return tuple(a-b for a, b in zip(total, p))

def feasible_layers(profiles, height):
    layers = [{(0, 0, 0)}]
    for _ in range(height):
        layers.append({
            (d+a, e+b, q+c)
            for d, e, q in layers[-1] for a, b, c in profiles
            if d+a <= LIMIT[0] and e+b <= LIMIT[1] and q+c <= LIMIT[2]
        })
    return layers

profiles = {}
with open(sys.argv[1]) as source:
    for line in source:
        token = line.split()
        if token and token[0] == "P":
            d,e,q,n = map(int, token[1:])
            assert (d,e,q) not in profiles and n > 0
            profiles[d,e,q] = n
assert len(profiles) == 683
layers = feasible_layers(profiles, 9)
allowed = {p for p in profiles if split(LIMIT,p) in layers[9]}
assert len(allowed) == 423
with open(sys.argv[2]) as source:
    actual = [tuple(map(int, line.split())) for line in source]
assert actual == sorted(allowed)
rank = {p:i for i,p in enumerate(sorted(allowed, key=lambda p:(profiles[p],p)))}
# Pick the two endpoints and look up the sum of the eight interior profiles
# independently of the searcher's maximum-final-rank dynamic program.
admissible = {
    p for p in allowed
    if any(rank[p] <= rank[r] and split(split(LIMIT,p),r) in layers[8]
           for r in allowed)
}
assert len(admissible) == 210
roots = []
observed = collections.Counter()
with open(sys.argv[3]) as source:
    for i,line in enumerate(source):
        d,e,q,_ = line.split()
        p = (int(d),int(e),int(q))
        assert p in allowed
        observed[p] += 1
        if p in admissible:
            roots.append(i)
assert observed == {p:profiles[p] for p in allowed}
assert sum(observed.values()) == 1658213 and len(roots) == 7513
with open(sys.argv[4]) as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
assert len(rows) == 31
spans = [(h,h+1) for h in HOLES]
for h in HOLES:
    assert h in roots
for row in rows:
    lo,hi = int(row["lo"]),int(row["hi"])
    assert lo < hi and bisect.bisect_left(roots, hi)-bisect.bisect_left(roots, lo) == int(row["visit9"])
    spans.append((lo,hi))
stop = 0
for lo,hi in sorted(spans):
    assert lo == stop
    stop = hi
assert stop == 1658213
print("683 raw profiles, 423 eligible, 210 oriented; 7513 roots. Bulk shards cover 7503 with exactly 10 singleton holes.")
