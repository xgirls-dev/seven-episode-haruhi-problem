"""Independently check W7/D4/U58 oriented root order by endpoint/profile convolution."""
from collections import Counter
from pathlib import Path
import sys
bank=Path(sys.argv[1])
census=Path(sys.argv[2])
p=Counter()
for l in bank.open():
 d,e,q,r,c,w=l.split();d,e,q,r=map(int,(d,e,q,r))
 if d<=58 and e<=13 and q<=2 and r==0:p[d,e,q]+=1
s={(0,0,0)}
for k in range(4):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in p if a+d<=58 and b+e<=13 and c+q<=2}
eligible={x for x in p if any((58-x[0],13-x[1],k) in s for k in range(3-x[2]))}
assert len(eligible)==255 and sum(p[x] for x in eligible)==72773
rank={x:i for i,x in enumerate(sorted(eligible,key=lambda x:(p[x],x)),1)}
s={(0,0,0)}
for k in range(3):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in eligible if a+d<=58 and b+e<=13 and c+q<=2}
allowed={a for a in eligible if any(rank[a]<=rank[b] and any((58-a[0]-b[0],13-a[1]-b[1],k) in s for k in range(3-a[2]-b[2])) for b in eligible)}
rows=[];offset=-1
for l in bank.open():
 d,e,q,r,c,w=l.split();d,e,q,r=map(int,(d,e,q,r))
 x=d,e,q
 if r or x not in eligible:continue
 offset+=1
 if x in allowed: rows.append(f"root {len(rows)} {offset} {d} {e} {q} {rank[x]} {w}")
assert offset+1==72773
lines=census.read_text().splitlines()
assert lines[:6]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312","bank 72773","root census 72773 1327"]
assert rows==lines[6:] and len(rows)==1327
print("Independent ordered census matches all 1327 roots.")
