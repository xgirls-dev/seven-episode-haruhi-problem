from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
bank,observed=sys.argv[1:]
U,E,Q=55,15,5
p=Counter()
with open(bank) as f:
 for line in f:
  d,e,q,r,c,w=line.split();assert int(r)==0
  p[int(d),int(e),int(q)]+=1
ranked=sorted(p,key=lambda k:(p[k],k));rank={k:i+1 for i,k in enumerate(ranked)}
assert ranked[0]==(0,0,0) and p[0,0,0]==1
mask=(1<<(U+1))-1
dp=[[[0]*(Q+1) for e in range(E+1)] for n in range(6)];dp[0][0][0]=1
eligible={}
for a,b,c in reversed(ranked[1:]):
 for n in range(1,6):
  for e in range(b,E+1):
   for q in range(c,Q+1):
    dp[n][e][q]|=(dp[n-1][e-b][q-c]<<a)&mask
 ns=[n for n in range(5) if any(dp[n][E-b][q]>>(U-a)&1 for q in range(Q-c+1))]
 if ns:eligible[a,b,c]=ns
rows=[]
with open(bank) as f:
 for i,line in enumerate(f):
  d,e,q,r,c,w=line.split();k=int(d),int(e),int(q)
  if k in eligible:rows.append(f'root {len(rows)} {i} {d} {e} {q} {rank[k]} {w}')
actual=Path(observed).read_text().splitlines()
assert len(rows)==374 and len(eligible)==97
assert actual[:6]==['joins 3 8','joins 4 44','joins 5 296','joins 6 2312',f'bank {sum(p.values())}',f'root census {sum(p.values())} {len(rows)}']
assert actual[6:]==rows
words={r.split()[7]:r.split()[3:7] for r in rows}
assert len(words)==len(rows)
assert all(w[::-1] in words and words[w[::-1]]==profile for w,profile in words.items())
print('independent positive-anchor census matches exactly:',len(eligible),'profiles',len(rows),'words')
print('sha256',sha256(Path(observed).read_bytes()).hexdigest())
