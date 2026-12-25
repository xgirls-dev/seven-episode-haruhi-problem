#!/usr/bin/env python3
"""Derive U47 first-bridge replay rows by relabeling exact source subtrees.

Usage: python3 audit-transfer.py census47.txt ledger.tsv source-first.tsv DEST
All output rows have either a blocked first target or an exact matched
source signature. Source full first ledger must reconcile to the whole ledger.
"""
import csv
import hashlib
import itertools
import sys
from pathlib import Path

census, ledger, source, dest = sys.argv[1:]
dest = int(dest)
raw = Path(census).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1"
roots = {}
for ln in raw.decode().splitlines():
    if ln.startswith("root ") and ln.split()[1].isdigit():
        _, r, off, d, e, q, rank, spelling = ln.split()
        assert int(r) == len(roots)
        roots[int(r)] = (int(off), tuple(map(int,(d,e,q,rank))), spelling)
assert len(roots) == 9444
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
assert len(rows)==52
src=rows[0][0]
off, sk=keys(src)
tot=[1]+[sum(r[i] for r in rows) for i in range(6,14)]
with open(ledger) as f:
    reader=csv.reader(f,delimiter="\t"); next(reader)
    whole={int(r[0]):list(map(int,r)) for r in reader}
assert whole[src]==[src,off]+tot
by_sig={}
seen=set()
for r in rows:
    root,offset,j,k,target,*v=r
    assert root==src and offset==off and (j,k) not in seen
    seen.add((j,k)); i,sig=sk[j,k]
    assert i==target and v[0]==1 and min(v)>=0 and v[-1]==0
    if sig is None: assert v==[1]+[0]*8
    else:
        if sig in by_sig: assert by_sig[sig][0]==v
        by_sig[sig]=(v,j,k,target)
assert seen==set(sk)
off, dk=keys(dest)
print("\t".join(header))
blocked=matched=0
for (j,k),(target,sig) in sorted(dk.items()):
    if sig is None:
        v=[1]+[0]*8; blocked+=1
        print(f"blocked {j} {k} {target}",file=sys.stderr)
    elif sig in by_sig:
        v,sj,sk,st=by_sig[sig]; matched+=1
        print(f"equivalent {j} {k} {target} from {src} {sj} {sk} {st}",file=sys.stderr)
    else: continue
    print(dest,off,j,k,target,*v,sep="\t")
print(f"blocked={blocked} matched={matched} remaining={52-blocked-matched}",file=sys.stderr)
