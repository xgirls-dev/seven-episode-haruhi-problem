#!/usr/bin/env python3
"""Check target-filter output against all known low-profile multiplicities."""
from collections import Counter
from pathlib import Path
import sys
known={tuple(map(int,l.split()[:3])):int(l.split()[3]) for l in Path(sys.argv[1]).read_text().splitlines()}
eligible={tuple(map(int,l.split())) for l in Path(sys.argv[2]).read_text().splitlines()}
assert len(known)==1223 and sum(known.values())==32660085
assert len(eligible)==780 and sum(k[1]>13 for k in eligible)==77
c=Counter()
for l in Path(sys.argv[3]).open():
 d,e,q,r,cl,w=l.split();k=tuple(map(int,(d,e,q)))
 assert int(r)==0 and k in eligible
 c[k]+=1
assert {k:n for k,n in c.items() if k[1]<=13}=={k:known[k] for k in eligible if k[1]<=13}
assert len(c)==719 and sum(k[1]==14 for k in c)==16
assert sum(n for k,n in c.items() if k[1]==14)==11185 and sum(c.values())==2116749
print("U54 low profiles exact; 16 high profiles, 11,185 high words; filtered total 2,116,749.")
