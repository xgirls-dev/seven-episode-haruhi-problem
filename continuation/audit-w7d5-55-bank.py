#!/usr/bin/env python3
"""Check target-filter output against every known low-profile multiplicity."""
from collections import Counter
from pathlib import Path
import sys
known={tuple(map(int,l.split()[:3])):int(l.split()[3]) for l in Path(sys.argv[1]).read_text().splitlines()}
eligible={tuple(map(int,l.split())) for l in Path(sys.argv[2]).read_text().splitlines()}
assert len(known)==1223 and sum(known.values())==32660085
assert len(eligible)==965 and sum(k[1]>13 for k in eligible)==150
c=Counter()
for l in Path(sys.argv[3]).open():
 d,e,q,r,cl,w=l.split();k=tuple(map(int,(d,e,q)))
 assert int(r)==0 and k in eligible
 c[k]+=1
assert {k:n for k,n in c.items() if k[1]<=13}=={k:known[k] for k in eligible if k[1]<=13}
assert len(c)==863 and sum(c.values())==6016133
assert sum(k[1]==14 for k in c)==32 and sum(n for k,n in c.items() if k[1]==14)==314174
assert sum(k[1]==15 for k in c)==16 and sum(n for k,n in c.items() if k[1]==15)==21266
print("U55 low profiles exact:",sum(n for k,n in c.items() if k[1]<=13),"words;",
      len(c),"actual profiles,",sum(c.values()),"total words")
for e in (14,15):
 print("high excess",e,"profiles",sum(k[1]==e for k in c),"words",sum(n for k,n in c.items() if k[1]==e))
