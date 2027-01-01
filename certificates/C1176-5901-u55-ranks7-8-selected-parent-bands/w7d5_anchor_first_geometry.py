"""Literal anchor first-join equivalence, retaining the other endpoint."""
from functools import lru_cache
from pathlib import Path
from w7d5_54_first_geometry import P,index,relative,cl
from hashlib import sha256
def rev(s):return s[:6][::-1]+s[6:]
@lru_cache(None)
def census(path):
 b=Path(path).read_bytes();ls=b.decode().splitlines()
 assert ls[4].startswith('bank ') and len(ls)==6+int(ls[5].split()[-1])
 return ls[6:]
@lru_cache(maxsize=512)
def geometry(path,p,pos,i):
 r=census(path)[i].split();assert r[0]=='root' and int(r[1])==i
 k,d,e,q,rank=map(int,r[2:7]);w=r[7];s=tuple(range(7));m={cl(s)}
 def add(s):
  t=cl(s);assert t not in m;m.add(t)
 for c in w:
  if c=='A':s=tuple(s[j] for j in (2,3,4,5,1,0,6));add(s)
  elif c=='B':s=tuple(s[j] for j in (2,3,4,5,1,6,0));add(s)
  elif c=='q':s=s[1:]+s[:1];assert cl(s) in m
  else:
   n=int(c);assert 0<=n<=5
   for _ in range(n):s=s[1:6]+s[:1]+s[6:];add(s)
 assert len(m)==30+11*d-6*e+5*q
 endpoint=rev(s) if pos else None
 if pos:s=rev(tuple(range(7)));m={cl(rev(c)) for c in m}
 choices=[];blocked=[];groups={}
 for j in (3,5 if p==0 else 4):
  for t in sorted(index[tuple(s[x] for x in b)] for b in relative(j)):
   b=P[t];z=len(choices);choices.append((j,t))
   if cl(b) in m:blocked.append(z);continue
   inv=tuple(b.index(x) for x in range(7))
   norm=tuple(sorted(cl(tuple(inv[x] for x in c)) for c in m))
   ep=tuple(inv[x] for x in endpoint) if endpoint is not None else None
   groups.setdefault((j,norm,ep),[]).append(z)
 assert len(choices)==(304 if p==0 else 52) and len(blocked)+sum(map(len,groups.values()))==len(choices)
 return k,choices,blocked,list(groups.values())
