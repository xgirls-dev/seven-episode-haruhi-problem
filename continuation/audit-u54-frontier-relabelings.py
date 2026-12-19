#!/usr/bin/env python3
"""Enumerate root-fixed global symbol relabelings of the U54 first-bridge sets."""
import csv
from itertools import permutations
from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
arg=ArgumentParser(description=__doc__)
arg.add_argument("census",type=Path)
arg.add_argument("frontier",type=Path)
ns=arg.parse_args()
census=ns.census.read_bytes()
assert sha256(census).hexdigest()=='7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189'
census=census.decode().splitlines()
states=list(permutations(range(7)))
def cls(w):
    l=w.index(0)
    return w[l:]+w[:l]
def rec(spell):
    end=tuple(range(7)); mask={cls(end)}
    for c in spell:
        if c=='A':
            end=end[2:6]+(end[1],end[0],end[6])
            mask.add(cls(end))
        elif c=='B':
            end=end[2:6]+(end[1],end[6],end[0])
            mask.add(cls(end))
        elif c.isdecimal():
            for _ in range(int(c)):
                end=end[1:6]+(end[0],end[6])
                mask.add(cls(end))
        else: raise ValueError(c)
    return end,mask
def targets(end,j):
    a=set()
    for t in states:
        if t[:6-j]!=end[j:6]: continue
        w=end[:6]+t[6-j:6]
        if all(len(set(w[k:k+6]))<6 for k in range(1,j)):
            a.add(t)
    return a
def pass_scan(root,pat,spell,d,e,q):
    end,mask=rec(spell)
    assert q==0 and len(mask)==30+11*d-6*e
    a=[targets(end,j) for j in ((3,4) if pat=='two-t4' else (3,5))]
    assert [len(t) for t in a]==([8,44] if pat=='two-t4' else [8,296])
    # Every weight-3 successor starts with end[3:6]. Preserving the
    # nonempty weight-3 target set fixes those symbols pointwise.
    free=[i for i in range(7) if i not in end[3:6]]
    for im in permutations(free):
        if tuple(free)==im: continue
        relabel=dict(zip(free,im))
        vals=tuple(relabel.get(x,x) for x in range(7))
        def sw(w):return tuple(vals[x] for x in w)
        if {cls(sw(x)) for x in mask}!=mask:continue
        if not all({sw(x) for x in t}==t for t in a):continue
        assert all(sw(x)!=x for t in a for x in t)
        print(pat,root,''.join(map(str,vals)),len(mask),spell,sep='\t')
checked={"two-t4":0,"one-t5":0}
seen=set()
for r in csv.DictReader(ns.frontier.open(),delimiter='\t'):
    root=int(r['start_ordinal']); pat=r['pattern']; spell=r['first_block_spelling']
    if pat not in checked or not 0<=root<6511 or (pat,root) in seen:
        raise ValueError("invalid or duplicate normalized start")
    checked[pat]+=1; seen.add((pat,root))
    row=census[5+root].split()
    assert row[:3]==['root',str(root),r['first_word_bank_offset']] and row[-1]==spell
    pass_scan(root,pat,spell,*map(int,row[3:6]))

print("frontier-counts",checked["two-t4"],checked["one-t5"],sep="\t")
for pat in ("one-t5","two-t4"): pass_scan(6400,pat,"5A5A5A5A5",0,0,0)

# A pure relabeling between different roots must carry the full ending
# permutation to the other ending permutation. Relabeling each ending
# to identity is a canonical choice; compare masks and the search profile.
canonical = {}
for line in census[5:]:
    tag, root, offset, d, e, q, rank, spell = line.split()
    if tag != "root" or int(q) != 0:
        raise ValueError("unexpected census root")
    end, mask = rec(spell)
    inverse = {symbol: i for i, symbol in enumerate(end)}
    normalized = frozenset(cls(tuple(inverse[x] for x in w)) for w in mask)
    if len(normalized) != len(mask) or len(mask) != 30 + 11*int(d) - 6*int(e):
        raise ValueError("invalid census geometry")
    canonical.setdefault((d, e, q, rank, normalized), []).append(int(root))
duplicates = [v for v in canonical.values() if len(v) > 1]
print("canonical-census-profiles", sum(map(len, canonical.values())), len(canonical),
      len(duplicates), sep="\t")
for group in duplicates:
    print("canonical-profile-duplicates", *group, sep="\t")
