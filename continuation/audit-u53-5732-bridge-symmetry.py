#!/usr/bin/env python3
"""Check root 5732's post-first-bridge relabeling symmetry (U53 two-T4).
Usage: python3 audit-u53-5732-bridge-symmetry.py census.txt first-coverage.tsv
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
T={j:bridges(p,j) for j in (3,4)}
require([len(T[j]) for j in (3,4)]==[8,44], "bridge counts")
# For two post-bridge states of the same bridge weight, the unique symbol
# permutation mapping one ordered tuple to the other is admissible iff it
# fixes the occupied rotation-class set. Residual resources are identical.
# Future bridge legality and fixed block spellings are symbol-equivariant:
# equality/distinctness, position permutations, rotation classes and
# class disjointness all commute with label permutations. Profile ranks
# depend on spelling resources, not symbols. Thus this is a bijection of
# every post-bridge continuation, preserving depth counts and terminals.
pairs=[]
for j, states in T.items():
    unseen=set(range(len(states)))
    while unseen:
        i=min(unseen)
        group=[]
        for k in sorted(unseen):
            f=dict(zip(states[i],states[k]))
            if {cls(tuple(f[x] for x in q)) for q in M}==M:
                group.append(k)
        require(len(group)==2, "expected size-two orbit")
        pairs.append((j,*group))
        unseen.difference_update(group)
require(len(pairs)==26, "wrong pair count")
rows={}
with open(ledger) as f:
    for row in csv.DictReader(f,delimiter="\t"):
        require((row["pattern"],row["root"],row["bank_offset"])==("two-t4","5732","19139041"), "wrong ledger root")
        j,k=int(row["bridge_weight"]),int(row["bridge_index"])
        require((j,k) not in rows and int(row["target"])==I[T[j][k]], "invalid key or target")
        v=tuple(int(row[f"depth{i}"]) for i in range(1,8))
        require(v[0]==1 and v[-1]==0, "not an exact exclusion")
        rows[j,k]=v
needed=[]
for j,i,k in pairs:
    a,b=rows.get((j,i)),rows.get((j,k))
    if a is not None and b is not None:
        require(a==b, f"pair {j}:{i}/{k} disagrees")
    if a is None and b is None:
        needed.append((j,i))
    print(j,i,k,I[T[j][i]],I[T[j][k]],"replay" if a is None and b is None else "covered",sep="\t")
print("remaining representative keys:", " ".join(f"{j}:{k}" for j,k in needed))

if outpath:
    require(not needed, "cannot produce full coverage while representatives remain")
    header=["pattern","root","bank_offset","bridge_weight","bridge_index","target"]+[f"depth{i}" for i in range(1,8)]+["evidence","representative_weight","representative_index"]
    output=[]
    for j,i,k in pairs:
        for key,mate in ((i,k),(k,i)):
            actual=(j,key) in rows
            rep=key if actual else mate
            v=rows[j,rep]
            output.append((j,key,["two-t4",5732,19139041,j,key,I[T[j][key]],*v,"exact" if actual else "symmetry",j,rep]))
    require(len(output)==52 and len({(j,k) for j,k,_ in output})==52,"incomplete symmetry coverage")
    with open(outpath,"w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header)
        for _,_,row in sorted(output): w.writerow(row)
    print("full coverage:",len(rows),"actual,",52-len(rows),"by symmetry")
