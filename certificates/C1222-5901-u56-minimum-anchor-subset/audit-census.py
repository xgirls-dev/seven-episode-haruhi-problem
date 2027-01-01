#!/usr/bin/env python3
"""Independently reconcile target-bank low-profile counts and compute ordered min-rank anchor census."""
import sys,hashlib
from pathlib import Path
from collections import Counter
U,E,Q=56,16,4
known,eligible,bank,out=map(Path,sys.argv[1:5])
assert hashlib.sha256(known.read_bytes()).hexdigest()=="3c1ceea74c201bbf4bc6ff23f38af931137b6a7de96e3ce46c4a11a4615db93a"
k={tuple(map(int,l.split()[:3])):int(l.split()[3]) for l in known.read_text().splitlines()}
a={tuple(map(int,l.split())) for l in eligible.read_text().splitlines()}
p=Counter()
for l in bank.open():
 d,e,q,r,c,w=l.split();x=tuple(map(int,(d,e,q)))
 assert r=='0' and x in a
 assert 0<=x[0]<=U and 0<=x[1]<=E and 0<=x[2]<=Q
 p[x]+=1
assert {x:n for x,n in p.items() if x[1]<=13}=={x:k[x] for x in a if x[1]<=13}
print("Known low profile counts all match:",sum(n for x,n in p.items() if x[1]<=13),flush=True)
for e in (14,15,16):print("High excess",e,"profiles",sum(x[1]==e for x in p),"words",sum(n for x,n in p.items() if x[1]==e),flush=True)
print("Actual profiles",len(p),"words",sum(p.values()),flush=True)
# Recompute actual five-block profile feasibility; the relaxed generation table
# can admit profiles whose complement does not exist in the completed bank.
mask=(1<<(U+1))-1
by={}
for d,e,q in p:by.setdefault((e,q),[]).append(d)
cur={(0,0):1}
for _ in range(5):
 nxt={}
 for (e,q),bits in cur.items():
  for (a,b),ds in by.items():
   if e+a>E or q+b>Q:continue
   v=0
   for d in ds:v|=bits<<d
   key=e+a,q+b;nxt[key]=nxt.get(key,0)|(v&mask)
 cur=nxt
kept={x for x in p if any(cur.get((E-x[1],q),0)>>(U-x[0])&1 for q in range(Q-x[2]+1))}
kept_count=sum(p[x] for x in kept)
print("Actual feasible bank",kept_count,"of",sum(p.values()),"words;",len(kept),"profiles",flush=True)
ranked=sorted(kept,key=lambda x:(p[x],x));rank={x:i+1 for i,x in enumerate(ranked)}
dp=[[[0]*(Q+1) for e in range(E+1)] for n in range(6)];dp[0][0][0]=1
allowed=set()
for d,e,q in reversed(ranked):
 for n in range(1,6):
  for j in range(e,E+1):
   for h in range(q,Q+1):dp[n][j][h]|=(dp[n-1][j-e][h-q]<<d)&mask
 if any((dp[5][E-e][h]>>(U-d))&1 for h in range(Q-q+1)):allowed.add((d,e,q))
rows=[]
i=0
for l in bank.open():
 d,e,q,r,c,w=l.split();x=tuple(map(int,(d,e,q)))
 if x not in kept:continue
 if x in allowed:rows.append(f'root {len(rows)} {i} {d} {e} {q} {rank[x]} {w}')
 i+=1
assert i==kept_count
m={l.split()[7]:tuple(l.split()[3:7]) for l in rows}
assert len(m)==len(rows)==sum(p[x] for x in allowed)
assert all(w[::-1] in m and m[w[::-1]]==x for w,x in m.items())
out.write_text('\n'.join(['joins 3 8','joins 4 44','joins 5 296','joins 6 2312',f'bank {kept_count}',f'root census {kept_count} {len(rows)}',*rows])+'\n')
print('Minimum-rank anchor profiles',len(allowed),'words',len(rows),'hypotheses',6*len(rows),flush=True)
print('Census SHA256',hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
