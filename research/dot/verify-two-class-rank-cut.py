#!/usr/bin/env python3
"""Necessary two-class separator condition for an ordinary-loop completion."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from random import Random
import sys

from importlib import import_module
rank = import_module("verify-loop-rank-budget")


def incidence(n, edges):
    adj = [[] for _ in range(n)] + [list(line) for _, line in edges]
    for idx, (_, line) in enumerate(edges, n):
        for v in line:
            adj[v].append(idx)
    return adj


def rounded(z):
    return (z + 4) // 5


def find_two_class_cut(n, edges, slots):
    """Return (a,b,slot lower bound) or None. Classes include contracted anchors."""
    if n < 3:
        return None
    adj = incidence(n, edges)
    sys.setrecursionlimit(max(3000, len(adj) + 50))
    for a in range(n):
        seen = [-1] * len(adj)
        clock = 0
        parts = [0] * n
        costs = [0] * n
        components = []
        marks = []
        cc_of = [-1] * n

        def dfs(u, parent):
            nonlocal clock
            sub = int(u < n)
            low = seen[u] = clock
            clock += 1
            if u < n:
                marks.append(u)
            for v in adj[u]:
                if v == a or v == parent:
                    continue
                if seen[v] >= 0:
                    low = min(low, seen[v])
                else:
                    ret, size = dfs(v, u)
                    low = min(low, ret)
                    if u < n and ret >= seen[u]:
                        parts[u] += size
                        costs[u] += rounded(size)
                    sub += size
            return low, sub

        for v in range(len(adj)):
            if v == a or seen[v] >= 0:
                continue
            marks = []
            _, z = dfs(v, -1)
            for b in marks:
                cc_of[b] = len(components)
            components.append(z)
        total = sum(map(rounded, components))
        for b in range(a + 1, n):
            size = components[cc_of[b]]
            lower = total - rounded(size) + costs[b] + rounded(size - parts[b] - 1)
            if lower > slots:
                return a, b, lower
    return None


def literal_parts(adj, n, a, b):
    seen = {a, b}
    out = []
    for v in range(len(adj)):
        if v in seen:
            continue
        seen.add(v)
        todo = [v]
        for x in todo:
            for u in adj[x]:
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
        out.append(sum(u < n for u in todo))
    return sorted(out)


def count_parts(adj, n, a, b):
    owners = {a: -1, b: -1}
    data = []
    for v in range(len(adj)):
        if v in owners:
            continue
        k = len(data)
        nodes = [v]
        owners[v] = k
        for x in nodes:
            for u in adj[x]:
                if u not in owners:
                    owners[u] = k
                    nodes.append(u)
        data.append(nodes)
    return data


def min_slots(ranks, required, impossible):
    if required <= 0:
        return 0
    for i, value in enumerate(sorted(ranks, reverse=True), 1):
        required -= value
        if required <= 0:
            return i
    return impossible


def pair_capacity_bound(adj, n, slots, a, b):
    """Bound slots in the distinct-line (rank slack at most four) regime."""
    impossible = slots + 1
    total = 0
    best_extra = impossible
    for nodes in count_parts(adj, n, a, b):
        z = sum(u < n for u in nodes)
        lines = [adj[u] for u in nodes if u >= n]
        capacities = [len(line) - 1 - (a in line and b in line) for line in lines]
        base = min_slots(capacities, z, impossible)
        total += base
        if total > slots:
            return impossible
        if any(a in line for line in lines) and any(b in line for line in lines):
            local_connect = min_slots([len(line) - 1 for line in lines], z + 1, impossible)
            # The base bound and the connector bound both apply in this branch.
            best_extra = min(best_extra, max(0, local_connect - base))
    return min(impossible, total + best_extra)


def find_capacity_cut(n, edges, slots, max_first=None):
    adj = incidence(n, edges)
    for a in range(n if max_first is None else min(n, max_first)):
        for b in range(a + 1, n):
            bounded = pair_capacity_bound(adj, n, slots, a, b)
            if bounded > slots:
                return a, b, bounded
    return None


def find_one_class_cut(n, edges, slots):
    adj = incidence(n, edges)
    for a in range(n):
        lower = sum(map(rounded, literal_parts(adj, n, a, a)))
        if lower > slots:
            return a, lower
    return None


def literal_cut(n, edges, slots):
    adj = incidence(n, edges)
    for a, b in combinations(range(n), 2):
        lower = sum(map(rounded, literal_parts(adj, n, a, b)))
        if lower > slots:
            return a, b, lower
    return None


def run_controls():
    # Dense overlapping lines hide every articulation of the original graph.
    # After removing the two boundary vertices, branch sizes are six and eight.
    n, slots = 16, 3
    rows = [line for interior in (list(range(2, 8)), list(range(8, 16)))
            for line in combinations([0, 1, *interior], 6)]
    E = list(enumerate(rows))
    adj = incidence(n, E)
    assert all(len([z for z in literal_parts(adj, n, node, node) if z]) == 1
               for node in range(len(adj)))
    assert not find_one_class_cut(n, E, slots)
    assert find_two_class_cut(n, E, slots) == literal_cut(n, E, slots) == (0, 1, 4)
    assert not rank.brute(n, E, slots)
    # Only the capacity relaxation rejects this second fixture. The
    # five-vertex branch needs two lines: each line touches both anchors
    # and so has projected rank four after the anchors are identified.
    rows = [(0, 1, 2, 3, 4, 5), (0, 1, 2, 4, 5, 6),
            (0, 1, 7, 11, 12, 14), (0, 8, 11, 12, 14, 15),
            (9, 10, 12, 13, 14, 15)]
    E = list(enumerate(rows))
    assert literal_parts(incidence(n, E), n, 0, 1) == [5, 9]
    assert not find_one_class_cut(n, E, slots) and not find_two_class_cut(n, E, slots)
    assert find_capacity_cut(n, E, slots) == (0, 1, 4) and not rank.brute(n, E, slots)
    rng = Random(6478660)
    hist = Counter()
    for _ in range(960):
        slots = rng.randint(2, 3)
        slack = rng.randint(0, 4)
        n = 5 * slots + 1 - slack
        if rng.randrange(3) == 0:
            split = rng.randrange(2, n - 1)
            groups = [[0, 1, *range(2, split)], [0, 1, *range(split, n)]]
        else:
            groups = [list(range(n))]
        rows = set()
        for _ in range(rng.randint(3, 17)):
            group = rng.choice(groups)
            rows.add(tuple(sorted(rng.sample(group, rng.randint(min(len(group), 6 - slack),
                                                                min(len(group), 6))))))
        E = list(enumerate(sorted(rows)))
        c = find_two_class_cut(n, E, slots)
        assert c == literal_cut(n, E, slots), (n, E, slots, c)
        feasible = rank.brute(n, E, slots)
        assert not c or not feasible
        hist['tested'] += 1
        hist['literal_feasible'] += feasible
        hist['cut'] += bool(c)
        hist['pair_only'] += bool(c and not find_one_class_cut(n, E, slots))
        strengthened = find_capacity_cut(n, E, slots)
        assert not c or strengthened
        assert not strengthened or not feasible
        hist['capacity_cut'] += bool(strengthened)
        hist['capacity_only'] += bool(strengthened and not c)
    return dict(hist)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="*", type=Path)
    p.add_argument("--limit", type=int, default=40, help="maximum cases per file")
    p.add_argument('--capacity-first', type=int, default=0, help='boundary vertices used in capacity pilot')
    args = p.parse_args()
    print(json.dumps({'controls': run_controls()}), flush=True)
    for f in args.files:
        hist = Counter()
        for ix, s in enumerate(f.read_text().splitlines()[:args.limit]):
            d = json.loads(s)
            if 'path' not in d:
                continue
            circles = d.get('circles', [d['circle']] if 'circle' in d else [])
            slots = d['ordinarySlots']
            n, E, k, a, slack = rank.root_problem(d['path'], circles, slots)
            if not 0 <= slack - k + 1 <= 4:
                hist['unsupported'] += 1
                continue
            hist['tested'] += 1
            if find_one_class_cut(n, E, slots):
                hist['single_cut'] += 1
                continue
            c = find_two_class_cut(n, E, slots)
            if c:
                # Verify the reported split with a separate incident-graph traversal.
                z = literal_parts(incidence(n, E), n, *c[:2])
                assert c[2] == sum(map(rounded, z)) > slots
                hist['cut'] += 1
                print(json.dumps({'case': ix + 1, 'pair': c[:2], 'requiredSlots': c[2],
                                  'availableSlots': slots, 'interiorParts': [size for size in z if size]}), flush=True)
            elif args.capacity_first:
                strong = find_capacity_cut(n, E, slots, args.capacity_first)
                if strong:
                    hist['capacity_cut_after_pair'] += 1
                    print(json.dumps({'case': ix + 1, 'capacityPair': strong[:2], 'availableSlots': slots}), flush=True)
        print(json.dumps({'file': str(f), 'metrics': hist}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
