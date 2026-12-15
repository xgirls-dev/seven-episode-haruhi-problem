#!/usr/bin/env python3
"""Audit the coverage of the original bounded replay, without rerunning jobs."""
import collections
import csv
from pathlib import Path

D = Path(__file__).resolve().parent
N = 1658213
S = 1539729
ROOTS = (138039,318857,579697,654292,929236,984843,1230147,1338021,1539711,1539729)

def pairs(file):
    return [set(line.split()) for line in (D/file).read_text().splitlines()[1:]]

first_pairs = pairs("first-keys-ten-verified.tsv")
second_pairs = pairs("second-bridge-keys-ten-verified.tsv")
aliases = {(1539711,k):(138039,b) for k,b in ((3,5),(5,2),(1,1),(2,0),(7,4),(4,6))}
aliases.update({(1539729,k):(1539729,b) for k,b in ((1,0),(5,2),(6,3),(7,4))})
for (a,b),(c,d) in aliases.items():
    assert any({f"{a}:-1:{b}",f"{c}:-1:{d}"} <= p for p in first_pairs)

bulk=collections.defaultdict(list)
nested=collections.defaultdict(list)
names=set()
with (D/"bounded.tsv").open() as source:
    for row in csv.DictReader(source,delimiter="\t"):
        root,b,s,sb,m,r,lo,hi = (int(row[k]) for k in
            ("root","first","second","second_bridge","modulus","residue","lo","hi"))
        assert root in ROOTS and 0<=b<8 and 0<=lo<hi<=N
        assert row["log"] not in names
        names.add(row["log"])
        visits=[int(x) for x in row["visits"].split()]
        assert len(visits)==10 and visits[0]==0 and visits[-1]==1 and min(visits)>=0
        if s<0:
            assert s==sb==-1 and (root,b) not in aliases
            assert m==(4 if root==138039 and b in (2,5) else 1) and 0<=r<m
            bulk[root,b,m,r].append((lo,hi))
        else:
            assert 0<=s<N and 0<=sb<8 and (m,r)==(1,0) and (root,b) not in aliases
            nested[root,b,s,sb].append((lo,hi))

def covers(spans):
    end=0
    for lo,hi in sorted(spans):
        assert end==lo,(end,lo,hi)
        end=hi
    assert end==N,end

assert len(names)==329
for root,b,s in sorted({k[:3] for k in nested}):
    for bb in range(8):
        covers(nested[root,b,s,bb])
    bulk[root,b,1,0].append((s,s+1))
for sb in range(8):
    assert any({f"1338021:{S}:2:{sb}",f"1338021:{S}:5:{sb}"} <= p for p in second_pairs)
bulk[1338021,2,1,0].append((S,S+1))
for root in ROOTS:
    for b in range(8):
        if (root,b) in aliases:
            assert aliases[root,b] not in aliases
            continue
        modulus=4 if root==138039 and b in (2,5) else 1
        for residue in range(modulus):
            covers(bulk[root,b,modulus,residue])
print("329 nonoverlapping pieces and verified alias classes cover the ten deferred roots.")
