"""Independent profile eligibility and endpoint orientation using the full profile census."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
bank,profilefile,census=map(Path,sys.argv[1:4])
assert sha256(profilefile.read_bytes()).hexdigest()=="a98bbcc9174a16671ded8cc00b9bc1bab8e0b30f226c627808825730f0b0d65a"
p={}
for l in profilefile.read_text().splitlines():
 d,e,q,n=map(int,l.split());assert (d,e,q) not in p and n>0
 if d<=59 and e<=14 and q<=1:p[d,e,q]=n
assert len(p)==623 and sum(p.values())==55458988
s={(0,0,0)}
for _ in range(4):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in p if a+d<=59 and b+e<=14 and c+q<=1}
eligible={a for a in p if any((59-a[0],14-a[1],k) in s for k in range(2-a[2]))}
assert len(eligible)==246 and sum(p[x] for x in eligible)==181547
rank={a:i for i,a in enumerate(sorted(eligible,key=lambda x:(p[x],x)),1)}
s={(0,0,0)}
for _ in range(3):
 s={(a+d,b+e,c+q) for a,b,c in s for d,e,q in eligible if a+d<=59 and b+e<=14 and c+q<=1}
allowed={a for a in eligible if any(rank[a]<=rank[b] and any((59-a[0]-b[0],14-a[1]-b[1],k) in s for k in range(2-a[2]-b[2])) for b in eligible)}
rows=[];counts=Counter()
for i,l in enumerate(bank.open()):
 d,e,q,r,c,w=l.split();d,e,q,r=map(int,(d,e,q,r));x=d,e,q
 assert not r and x in eligible
 counts[x]+=1
 if x in allowed:rows.append(f"root {len(rows)} {i} {d} {e} {q} {rank[x]} {w}")
assert counts==Counter({x:p[x] for x in eligible})
lines=census.read_text().splitlines()
assert rows==lines[6:] and len(rows)==2093
assert lines[:6]==["joins 3 8","joins 4 44","joins 5 296","joins 6 2312","bank 181547","root census 181547 2093"]
print("Independent ordered U59 census matches all 2093 roots.")
