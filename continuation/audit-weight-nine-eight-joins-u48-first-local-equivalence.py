#!/usr/bin/env python3
"""Audit same-root first-bridge transfers from independently replayed exact rows.

Usage: python3 audit-local-equivalence.py census48.txt direct-first.tsv ROOT
The source ledger must only contain exact independently audited direct rows.
Equal profiles, first join types, and target-normalized occupied class sets
induce a bijection of suffix searches under consistent symbol relabeling.
Outputs only missing blocked or symmetry-equivalent rows; never overwrites
source rows. Direct pairs, when present, must have identical depth counters.
"""
import csv
import hashlib
import itertools
import sys
from pathlib import Path

census, source, dest = sys.argv[1:]
dest = int(dest)
raw = Path(census).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc"
roots = {}
for ln in raw.decode().splitlines():
    if ln.startswith("root ") and ln.split()[1].isdigit():
        _, r, off, d, e, q, rank, spelling = ln.split()
        assert int(r) == len(roots)
        roots[int(r)] = (int(off), tuple(map(int,(d,e,q,rank))), spelling)
assert len(roots) == 7233
states = list(itertools.permutations(range(7)))
def cyc(t):
    i=t.index(0)
    return t[i:]+t[:i]
def keys(root):
    off, profile, spelling = roots[root]
    s=tuple(range(7)); occupied={cyc(s)}
    for op in spelling:
        if op=="A": seq=[s[2:6]+(s[1],s[0],s[6])]
        elif op=="B": seq=[s[2:6]+(s[1],s[6],s[0])]
        elif op=="q":
            s=s[1:]+s[:1]; continue
        else:
            seq=[]; t=s
            for _ in range(int(op)):
                t=t[1:6]+(t[0],t[6]); seq.append(t)
        for s in seq:
            c=cyc(s); assert c not in occupied; occupied.add(c)
    d,e,q,rank=profile
    assert len(occupied)==30+11*d-6*e+5*q
    out={}
    for j in (3,4):
        k=0
        for i,t in enumerate(states):
            if t[:6-j]!=s[j:6]: continue
            w=s[:6]+t[6-j:6]
            if any(len(set(w[a:a+6]))==6 for a in range(1,j)):continue
            sig=None
            if cyc(t) not in occupied:
                inv={v:k for k,v in enumerate(t)}
                sig=(profile,j,tuple(sorted(cyc(tuple(inv[v] for v in c)) for c in occupied)))
            out[j,k]=(i,sig); k+=1
        assert k=={3:8,4:44}[j]
    return off,out
with open(source) as f:
    reader=csv.reader(f,delimiter="\t")
    header=next(reader); rows=[list(map(int,row)) for row in reader]
assert header==["root","bank_offset","bridge_weight","bridge_index","target"]+[f"depth_{i}" for i in range(1,10)]
assert 0<len(rows)<=52
off, dk=keys(dest)
by_sig={}
seen=set()
for r in rows:
    root,offset,j,k,target,*v=r
    assert root==dest and offset==off and (j,k) not in seen
    seen.add((j,k)); i,sig=dk[j,k]
    assert i==target and len(v)==9 and v[0]==1 and min(v)>=0 and v[-1]==0
    if sig is None: assert v==[1]+[0]*8
    else:
        if sig in by_sig: assert by_sig[sig][0]==v
        by_sig[sig]=(v,j,k,target)
print("\t".join(header))
blocked=matched=0
for (j,k),(target,sig) in sorted(dk.items()):
    if (j,k) in seen:continue
    if sig is None:
        v=[1]+[0]*8; blocked+=1
        print(f"blocked {j} {k} {target}",file=sys.stderr)
    elif sig in by_sig:
        v,sj,sk,st=by_sig[sig]; matched+=1
        print(f"equivalent {j} {k} {target} from {dest} {sj} {sk} {st}",file=sys.stderr)
    else:continue
    print(dest,off,j,k,target,*v,sep="\t")
print(f"direct={len(seen)} blocked={blocked} matched={matched} remaining={52-len(seen)-blocked-matched}",file=sys.stderr)
