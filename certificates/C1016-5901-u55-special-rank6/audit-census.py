from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
bank,observed,S=sys.argv[1:];S=int(S)
U,E,Q=55,15,5
p=Counter()
with open(bank) as f:
 for line in f:
  d,e,q,r,c,w=line.split();assert int(r)==0
  p[int(d),int(e),int(q)]+=1
ranked=sorted(p,key=lambda k:(p[k],k));rank={k:i+1 for i,k in enumerate(ranked)}
a0,b0,c0=ranked[S-1]
assert 6*a0!=U or 6*b0!=E or 6*c0>Q
mask=(1<<(U+1))-1
dp=[[[0]*(Q+1) for e in range(E+1)] for n in range(6)];dp[0][0][0]=1
eligible={}
for a,b,c in reversed(ranked[S:]):
 for n in range(1,6):
  for e in range(b,E+1):
   for q in range(c,Q+1):
    dp[n][e][q]|=(dp[n-1][e-b][q-c]<<a)&mask
 zs=[]
 for z in range(1,6):
  d=U-a-z*a0;e=E-b-z*b0;q=Q-c-z*c0;n=5-z
  if min(d,e,q)<0:continue
  if any(dp[n][e][qq]>>d&1 for qq in range(q+1)):zs.append(z)
 if zs:eligible[a,b,c]=zs
rows=[]
with open(bank) as f:
 for i,line in enumerate(f):
  d,e,q,r,c,w=line.split();k=int(d),int(e),int(q)
  if k in eligible:rows.append(f'root {len(rows)} {i} {d} {e} {q} {rank[k]} {w}')
actual=Path(observed).read_text().splitlines()
assert actual[:6]==['joins 3 8','joins 4 44','joins 5 296','joins 6 2312',f'bank {sum(p.values())}',f'root census {sum(p.values())} {len(rows)}']
assert actual[6:]==rows
words={r.split()[7]:r.split()[3:7] for r in rows}
assert len(words)==len(rows)
assert all(w[::-1] in words and words[w[::-1]]==profile for w,profile in words.items())
print('rank',S,'profile',(a0,b0,c0),'independent ordered census matches:',len(eligible),'profiles',len(rows),'words')
print('sha256',sha256(Path(observed).read_bytes()).hexdigest())
