#!/usr/bin/env python3
"""Check root 5732's post-first-bridge relabeling symmetry (U53 one-T5).
Usage: python3 audit-u53-5732-one-t5-symmetry.py census.txt first-coverage.tsv
Reports each pair and which keys still require an actual replay.
No rows are added to the exact-run ledger by this checker.
"""
import csv
import itertools
import sys

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

P = list(itertools.permutations(range(7)))
I = {p: i for i, p in enumerate(P)}
def cls(p):
    i = p.index(0)
    return p[i:] + p[:i]

def O(p): return p[1:6] + p[:1] + p[6:]
def A(p): return (p[2], p[3], p[4], p[5], p[1], p[0], p[6])
def good(a): return len(set(a)) == 6

def bridges(p, j):
    out = []
    for a in itertools.product(range(7), repeat=j):
        w = p[:6] + a
        if good(w[j:j+6]) and not any(good(w[k:k+6]) for k in range(1,j)):
            t = w[j:j+6]
            out.append(t + (next(iter(set(range(7))-set(t))),))
    require(len(set(out))==len(out), "duplicate bridge")
    return sorted(out)

census, ledger = sys.argv[1:3]
outpath = sys.argv[3] if len(sys.argv) == 4 else None
root = [l.split() for l in open(census) if l.startswith("root 5732 ")]
require(root == [["root","5732","19139041","0","0","0","1","5A5A5A5A5"]], "wrong root")
p=P[0]
M={cls(p)}
for c in root[0][-1]:
    if c == "A":
        p=A(p)
        M.add(cls(p))
    else:
        for _ in range(int(c)):
            p=O(p)
            M.add(cls(p))
require(len(M)==30, "wrong mask")
T={j:bridges(p,j) for j in (3,5)}
require([len(T[j]) for j in (3,5)]==[8,296], "bridge counts")
# For two post-bridge states of the same bridge weight, the unique symbol
# permutation mapping one ordered tuple to the other is admissible iff it
# fixes the occupied rotation-class set. Residual resources are identical.
# Future bridge legality and fixed block spellings are symbol-equivariant:
# equality/distinctness, position permutations, rotation classes and
# class disjointness all commute with label permutations. Profile ranks
# depend on spelling resources, not symbols. Thus this is a bijection of
# every post-bridge continuation, preserving depth counts and terminals.
groups=[]
for j, states in T.items():
    remaining=set(range(len(states)))
    while remaining:
        i=min(remaining)
        group=[]
        for k in range(len(states)):
            f=dict(zip(states[i],states[k]))
            if {cls(tuple(f[x] for x in q)) for q in M}==M:
                group.append(k)
        require(i in group and set(group)<=remaining, "invalid orbit partition")
        groups.append((j,group))
        remaining.difference_update(group)
require(sum(len(g) for _,g in groups)==304,"wrong coverage count")
rows={}
with open(ledger) as f:
    for row in csv.DictReader(f,delimiter="\t"):
        require((row["pattern"],row["root"],row["bank_offset"])==("one-t5","5732","19139041"), "wrong ledger root")
        j,k=int(row["bridge_weight"]),int(row["bridge_index"])
        require(j in T and 0<=k<len(T[j]) and (j,k) not in rows and int(row["target"])==I[T[j][k]],"invalid key or target")
        v=tuple(int(row[f"depth{i}"]) for i in range(1,8))
        require(v[0]==1 and v[-1]==0 and min(v)>=0,"not an exact exclusion")
        rows[j,k]=v
needed=[]
for j,g in groups:
    actual=[k for k in g if (j,k) in rows]
    require(len({rows[j,k] for k in actual})<=1,"orbit disagrees")
    if not actual: needed.append((j,g[0]))
    print(j,",".join(map(str,g)),"replay" if not actual else "covered",sep="\t")
print("remaining representative keys:", " ".join(f"{j}:{k}" for j,k in needed))
print("orbit histogram:",{n:sum(len(g)==n for _,g in groups) for n in sorted({len(g) for _,g in groups})})
if outpath:
    require(not needed,"cannot produce full coverage while representatives remain")
    header=["pattern","root","bank_offset","bridge_weight","bridge_index","target"]+[f"depth{i}" for i in range(1,8)]+["evidence","representative_weight","representative_index"]
    output=[]
    for j,g in groups:
        actual=[k for k in g if (j,k) in rows]
        for k in g:
            rep=k if (j,k) in rows else min(actual)
            v=rows[j,rep]
            output.append((j,k,["one-t5",5732,19139041,j,k,I[T[j][k]],*v,"exact" if (j,k) in rows else "symmetry",j,rep]))
    require(len(output)==304 and len({(j,k) for j,k,_ in output})==304,"incomplete symmetry coverage")
    with open(outpath,"w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header)
        for _,_,row in sorted(output): w.writerow(row)
    print("full coverage:",len(rows),"actual,",304-len(rows),"by symmetry")
