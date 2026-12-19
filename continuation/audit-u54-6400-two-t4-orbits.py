#!/usr/bin/env python3
"""Check orbit coverage and sum the exact two-T4 replay vectors at U54 root 6400."""
import argparse
import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("census", type=Path)
parser.add_argument("ledger", type=Path)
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
for jump, count in ((3, 8), (4, 44)):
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
need(seen == expected, f"uncovered bridge keys: {sorted(expected - seen)}")
print("two-t4", 6400, 19697574, *total, sep="\t")
