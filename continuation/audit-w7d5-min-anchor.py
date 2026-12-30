#!/usr/bin/env python3
"""Independent minimum-profile anchor census; no path exclusion is inferred."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
U=int(sys.argv[1]);bank=Path(sys.argv[2]);E=U-40;Q=60-U
expected={
 54:(2116749,59,165,"8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156"),
 55:(6016133,66,191,"b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c")
}
count,profiles,anchors,digest=expected[U]
h=sha256()
with bank.open("rb") as f:
 for chunk in iter(lambda:f.read(1048576),b""):h.update(chunk)
assert h.hexdigest()==digest
p=Counter()
for l in bank.open():
 d,e,q,r,cl,w=l.split();d,e,q,r=map(int,(d,e,q,r))
 assert r==0 and 0<=d<=U and 0<=e<=E and 0<=q<=Q
 p[d,e,q]+=1
assert sum(p.values())==count
# Add whole profiles in descending rank. For each profile, update block
# count in increasing order so arbitrary multiplicity of that profile is allowed.
# Bits are exact total deficits, indexed by exact excess and q use.
mask=(1<<(U+1))-1
dp=[[[0]*(Q+1) for e in range(E+1)] for n in range(6)]
dp[0][0][0]=1
eligible=set()
ranked=sorted(p,key=lambda k:(p[k],k))
rank={k:i+1 for i,k in enumerate(ranked)}
for a,b,c in reversed(ranked):
 for n in range(1,6):
  for e in range(b,E+1):
   for q in range(c,Q+1):
    dp[n][e][q]|=(dp[n-1][e-b][q-c]<<a)&mask
 if any(dp[5][E-b][q]>>(U-a)&1 for q in range(Q-c+1)):
  eligible.add((a,b,c))
assert len(eligible)==profiles and sum(p[k] for k in eligible)==anchors
rows=[]
for i,l in enumerate(bank.open()):
 d,e,q,r,cl,w=l.split();key=tuple(map(int,(d,e,q)))
 if key in eligible:rows.append(f"root {len(rows)} {i} {d} {e} {q} {rank[key]} {w}")
assert len(rows)==anchors
if len(sys.argv)>3:
 c=Path(sys.argv[3]).read_text().splitlines()
 assert c[4:6]==[f"bank {count}",f"root census {count} {anchors}"] and c[6:]==rows
print("\n".join(rows))
print(f"U{U}: {profiles} minimum anchor profiles, {anchors} words; three possible left lengths; no path search",file=sys.stderr)
