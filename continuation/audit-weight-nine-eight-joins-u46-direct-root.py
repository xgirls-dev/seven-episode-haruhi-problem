#!/usr/bin/env python3
"""Check exact first-bridge coverage and assemble a normalized U46 root row."""
import argparse
from hashlib import sha256
from itertools import permutations
import csv
from pathlib import Path
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("root", type=int)
p.add_argument("census", type=Path)
p.add_argument("ledger", type=Path)
p.add_argument("--second", type=Path, action="append", default=[])
p.add_argument("--diagnose", action="store_true")
a = p.parse_args()

def need(ok, message):
    if not ok:
        raise SystemExit(message)

raw = a.census.read_bytes()
need(sha256(raw).hexdigest() ==
     "67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c",
     "unexpected census")
census = raw.decode().splitlines()
need(0 <= a.root < 4673, "root outside pinned census")
row = census[5+a.root].split()
need(row[0:2] == ["root", str(a.root)] and row[5] in ("0", "1", "2"), "wrong normalized root")
offset = row[2]

def rotation_class(t):
    z = t.index(0)
    return t[z:] + t[:z]

end = tuple(range(7))
occupied = {rotation_class(end)}
for op in row[-1]:
    if op == "A":
        end = end[2:6] + (end[1], end[0], end[6])
        occupied.add(rotation_class(end))
    elif op == "B":
        end = end[2:6] + (end[1], end[6], end[0])
        occupied.add(rotation_class(end))
    elif op == "q":
        end = end[1:] + end[:1]
    else:
        need(op in "012345", "invalid normalized spelling")
        for _ in range(int(op)):
            end = end[1:6] + (end[0], end[6])
            occupied.add(rotation_class(end))
need(len(occupied) == 30 + 11*int(row[3]) - 6*int(row[4]) + 5*int(row[5]), "wrong mask geometry")
states = list(permutations(range(7)))
ids = {t:i for i,t in enumerate(states)}
targets = {}
for j in (3, 4):
    arr = []
    for t in states:
        if t[:6-j] != end[j:6]:
            continue
        w = end[:6] + t[6-j:6]
        if all(len(set(w[i:i+6]))<6 for i in range(1,j)):
            arr.append(t)
    need(len(arr)=={3:8,4:44,5:296}[j], "bridge count differs")
    targets[j] = arr
depths=[f"depth_{i}" for i in range(1,10)]
base=["root","bank_offset","bridge_weight","bridge_index","target"]
expected={(j,k) for j,arr in targets.items() for k in range(len(arr))}
visit={}
def key_and_values(r):
    need(int(r["bank_offset"])==int(offset), "wrong bank offset")
    j,k,t=(int(r[f]) for f in base[2:])
    need((j,k) in expected and ids[targets[j][k]]==t, "wrong bridge key or target")
    v=[int(r[f]) for f in depths]
    need(v[0]==1 and min(v)>=0 and v[-1]==0, "invalid visit vector")
    return (j,k),v
with a.ledger.open(newline="") as fh:
    reader=csv.DictReader(fh,delimiter="\t")
    need(reader.fieldnames==base+depths,"wrong first-bridge ledger columns")
    for r in reader:
        need(int(r["root"])==a.root,"wrong root")
        key,v=key_and_values(r)
        need(key not in visit,"duplicate first bridge")
        visit[key]=v
seen_second=set()
for pth in a.second:
    end=0; key=None; summed=[1]+[0]*8
    with pth.open(newline="") as fh:
        reader=csv.DictReader(fh,delimiter="\t")
        need(reader.fieldnames==base+["second_lo","second_hi"]+depths,"wrong second-index columns")
        for r in reader:
            need(int(r["root"])==a.root,"wrong second-index root")
            k,v=key_and_values(r)
            if key is None:key=k
            need(k==key,"mixed keys in second-index ledger")
            l,h=int(r["second_lo"]),int(r["second_hi"])
            need(l==end and l<h<=3389801,"gap, overlap, or out-of-range second interval")
            end=h
            for i in range(1,9):summed[i]+=v[i]
    need(key is not None and end==3389801 and key not in seen_second,"incomplete or duplicate second partition")
    seen_second.add(key)
    if key in visit:
        need(visit[key]==summed,"partition and first bridge totals differ")
    else:
        visit[key]=summed
        print("credited first bridge",a.root,offset,*key,ids[targets[key[0]][key[1]]],*summed,file=sys.stderr,sep="\t")
left=sorted(expected-visit.keys())
if left and a.diagnose:
    print("uncovered bridge keys",left)
    raise SystemExit(0)
need(not left,f"uncovered bridge keys: {left}")
total=[1]+[sum(v[i] for v in visit.values()) for i in range(1,9)]
print(a.root,offset,*total,sep="\t")
