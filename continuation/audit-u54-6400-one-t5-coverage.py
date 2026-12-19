#!/usr/bin/env python3
"""Check orbit coverage and sum the exact one-T5 replay vectors at U54 root 6400."""
import argparse
import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("census", type=Path)
parser.add_argument("ledger", type=Path)
parser.add_argument("second", type=Path)
parser.add_argument("--diagnose", action="store_true", help="report gaps without emitting a root row")
args = parser.parse_args()

def need(ok, message):
    if not ok:
        raise SystemExit(message)

source = args.census.read_bytes()
need(sha256(source).hexdigest() ==
     "7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189",
     "unexpected ordered census")
root = source.decode().splitlines()[6405].split()
need(root[:6] == ["root", "6400", "19697574", "0", "0", "0"]
     and root[-1] == "5A5A5A5A5", "wrong normalized root")
def rotation_class(word):
    z = word.index(0)
    return word[z:] + word[:z]

def swap(word):
    return tuple(11 - x if x in (5, 6) else x for x in word)

end = tuple(range(7))
occupied = {rotation_class(end)}
for op in root[-1]:
    if op == "A":
        end = end[2:6] + (end[1], end[0], end[6])
        occupied.add(rotation_class(end))
    else:
        for _ in range(int(op)):
            end = end[1:6] + (end[0], end[6])
            occupied.add(rotation_class(end))
need(len(occupied) == 30
     and occupied == {rotation_class(swap(x)) for x in occupied},
     "occupied classes not invariant under relabeling")
states = list(permutations(range(7)))
ids = {word: i for i, word in enumerate(states)}
targets = {}
for jump, count in ((3, 8), (5, 296)):
    targets[jump] = []
    for t in states:
        if t[:6-jump] != end[jump:6]:
            continue
        w = end[:6] + t[6-jump:6]
        if all(len(set(w[k:k+6])) < 6 for k in range(1, jump)):
            targets[jump].append(t)
    need(len(targets[jump]) == count, "bridge census differs")
expected = {(j, k) for j, words in targets.items() for k in range(len(words))}
seen = set()
total = [1, 0, 0, 0, 0, 0, 0]
fields = ["bridge_weight", "representative", "target", "mate"] + [
    f"depth{i}" for i in range(1, 8)
]
with args.ledger.open(newline="") as data:
    reader = csv.DictReader(data, delimiter="\t")
    need(reader.fieldnames == fields, "unexpected ledger columns")
    for row in reader:
        j, k, t, m, *visits = (int(row[f]) for f in fields)
        need((j, k) in expected and (j, m) in expected and k < m, "invalid orbit indices")
        need((j, k) not in seen and (j, m) not in seen, "overlapping orbits")
        need(ids[targets[j][k]] == t and swap(targets[j][k]) == targets[j][m],
             "ledger targets disagree with checked relabeling")
        need(visits[0] == 1 and visits[6] == 0 and min(visits) >= 0,
             "invalid visits or surviving terminal")
        seen.update(((j, k), (j, m)))
        for i in range(1, 7):
            total[i] += 2 * visits[i]
def partition(path, required_fields, limit, fixed=None):
    cursor = 0
    gaps = []
    totals = [1, 1, 0, 0, 0, 0, 0] if fixed is not None else [1, 0, 0, 0, 0, 0, 0]
    with path.open(newline="") as data:
        reader = csv.DictReader(data, delimiter="\t")
        need(reader.fieldnames == required_fields, "unexpected split ledger columns")
        for row in reader:
            lo, hi = [int(row[f]) for f in required_fields[:2]]
            need(cursor <= lo < hi <= limit, "overlapping, unordered, or out-of-range split")
            if lo > cursor:
                gaps.append((cursor, lo))
            cursor = hi
            v = [int(row[f]) for f in required_fields[3:]]
            need(len(v) == 7 and v[0] == 1 and v[-1] == 0 and min(v) >= 0,
                 "invalid split visit vector")
            if fixed is not None:
                need(v[1] == 1 and int(row["fixed_second_index"]) == fixed,
                     "wrong fixed second index")
                depth = 2
            else:
                depth = 1
                mode = row["replay"]
                need(mode in {"second-series", "third-partition"}, "unknown replay mode")
                if mode == "third-partition":
                    need(hi == lo + 1, "non-singleton third partition")
                    suffix = "-third-coverage.tsv" if lo == 19697574 else f"-third-{lo}-coverage.tsv"
                    title = path.name.removesuffix("-second-coverage.tsv")
                    p = path.with_name(title + suffix)
                    tv, tg = partition(p, ["third_lo", "third_hi", "fixed_second_index"] +
                                       [f"depth{i}" for i in range(1, 8)], limit, lo)
                    need(not tg and tv == v, "third partition does not prove the stored vector")
            for i in range(depth, 7):
                totals[i] += v[i]
    if cursor < limit:
        gaps.append((cursor, limit))
    return totals, gaps

need(expected - seen == {(3, 0), (3, 1)}, "orbit ledger must leave precisely bridge pair 3:0/1")
need(ids[targets[3][0]] == 864 and swap(targets[3][0]) == targets[3][1],
     "bad checked target or mate for the second-index partition")
last, gaps = partition(args.second, ["second_lo", "second_hi", "replay"] +
                       [f"depth{i}" for i in range(1, 8)], 20671735)
if gaps and args.diagnose:
    print("open second-index intervals:", gaps)
    print("credited representative visits:", last)
    raise SystemExit(0)
need(not gaps, f"uncovered second-index intervals: {gaps}")
for i in range(1, 7):
    total[i] += 2 * last[i]
print("one-t5", 6400, 19697574, *total, sep="\t")
