"""Independent profile eligibility and endpoint orientation using the full profile census."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
bank,profilefile,census=map(Path,sys.argv[1:4])
assert sha256(profilefile.read_bytes()).hexdigest()=="7580ee436e613b7b6ac0127eb01c57f0165bd3f6b5190b882b82eb92ba4c12b7"
p={}
for l in profilefile.read_text().splitlines():
 d,e,q,n=map(int,l.split());assert (d,e,q) not in p and n>0
 if d<=60 and e<=15 and q<=0:p[d,e,q]=n
assert len(p)==376 and sum(p.values())==52824123
s={(0,0,0)}
for _ in range(4):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in p if a+d<=60 and b+e<=15 and c+q<=0}
eligible={a for a in p if any((60-a[0],15-a[1],k) in s for k in range(1-a[2]))}
assert len(eligible)==180 and sum(p[x] for x in eligible)==289315
rank={a:i for i,a in enumerate(sorted(eligible,key=lambda x:(p[x],x)),1)}
s={(0,0,0)}
for _ in range(3):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in eligible if a+d<=60 and b+e<=15 and c+q<=0}
allowed={a for a in eligible if any(rank[a]<=rank[b] and any((60-a[0]-b[0],15-a[1]-b[1],k) in s for k in range(1-a[2]-b[2])) for b in eligible)}
rows=[];counts=Counter()
for i,l in enumerate(bank.open()):
 d,e,q,r,c,w=l.split();d,e,q,r=map(int,(d,e,q,r));x=d,e,q
 assert not r and x in eligible
 counts[x]+=1
 if x in allowed:rows.append(f"root {len(rows)} {i} {d} {e} {q} {rank[x]} {w}")
assert counts==Counter({x:p[x] for x in eligible})
lines=census.read_text().splitlines()
assert rows==lines[6:] and len(rows)==2392
assert lines[:6]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312","bank 289315","root census 289315 2392"]
print("Independent ordered U60 census matches all 2392 roots.")
