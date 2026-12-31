#!/usr/bin/env python3
"""Independent resource census for an anchor in required interval A and a second required interval B."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import sys
bank,observed,alo,ahi,blo,bhi=sys.argv[1:];alo,ahi,blo,bhi=map(int,(alo,ahi,blo,bhi));assert 1<=alo<=ahi<blo<=bhi
U,E,Q=55,15,5;mask=(1<<(U+1))-1
p=Counter()
for line in open(bank):
 d,e,q,r,c,w=line.split();assert int(r)==0;p[int(d),int(e),int(q)]+=1
ranked=sorted(p,key=lambda k:(p[k],k));rank={k:i+1 for i,k in enumerate(ranked)};assert bhi<=len(ranked)
allowed=[(d,e,q,int(blo<=r<=bhi)) for (d,e,q),r in rank.items() if alo<=r<=ahi or blo<=r<=bhi or r>bhi]
dp=[[[[0,0] for _ in range(Q+1)]for _ in range(E+1)]for _ in range(6)];dp[0][0][0][0]=1
for n in range(1,6):
 for d,e,q,b in allowed:
  for ee in range(e,E+1):
   for qq in range(q,Q+1):
    dp[n][ee][qq][b]|=(dp[n-1][ee-e][qq-q][0]<<d)&mask
    dp[n][ee][qq][1]|=(dp[n-1][ee-e][qq-q][1]<<d)&mask
eligible={k for k,r in rank.items() if alo<=r<=ahi and any(dp[5][E-k[1]][q][1]>>(U-k[0])&1 for q in range(Q-k[2]+1))}
rows=[]
for i,line in enumerate(open(bank)):
 d,e,q,r,c,w=line.split();k=int(d),int(e),int(q)
 if k in eligible:rows.append(f'root {len(rows)} {i} {d} {e} {q} {rank[k]} {w}')
header=['joins 3 8','joins 4 44','joins 5 296','joins 6 2312','bank 6016133',f'root census 6016133 {len(rows)}']
expect=('\n'.join(header+rows)+'\n').encode();actual=Path(observed).read_bytes();assert expect==actual
print(f'A {alo}..{ahi}, B {blo}..{bhi}: independent census {len(eligible)} profiles {len(rows)} words, SHA256 {sha256(actual).hexdigest()}')
