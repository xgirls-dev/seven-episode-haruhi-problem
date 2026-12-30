"""Independent literal third-stage geometry for a compatible singleton first block."""
from pathlib import Path
from functools import lru_cache
from itertools import islice
from w7d5_54_first_geometry import P,index,relative,cl
def literal(s,w):
 m={cl(s)}
 def add(t):
  c=cl(t);assert c not in m;m.add(c)
 for c in w:
  if c=='A':s=tuple(s[j] for j in (2,3,4,5,1,0,6));add(s)
  elif c=='B':s=tuple(s[j] for j in (2,3,4,5,1,6,0));add(s)
  elif c=='q':s=s[1:]+s[:1];assert cl(s) in m
  else:
   n=int(c);assert 0<=n<=5
   for _ in range(n):s=s[1:6]+s[:1]+s[6:];add(s)
 return s,m
@lru_cache(None)
def census(path):
 ls=Path(path).read_text().splitlines();assert int(ls[5].split()[-1])==len(ls)-6;return ls[6:]
@lru_cache(maxsize=256)
def bankrow(path,offset):
 with open(path) as f:
  d,e,q,r,c,w=next(islice(f,offset,offset+1)).split()
 assert int(r)==0
 return int(d),int(e),int(q),w
@lru_cache(maxsize=256)
def geometry(censuspath,bankpath,p,i,z,k2):
 t=census(censuspath)[i].split();assert t[0]=='root' and int(t[1])==i
 k,d,e,q,rank=map(int,t[2:7]);s,m=literal(tuple(range(7)),t[7]);assert len(m)==30+11*d-6*e+5*q
 jcounts={3:4,5:1} if p==0 else {3:3,4:2}
 first=[(j,t) for j in sorted(jcounts) for t in sorted(index[tuple(s[x] for x in b)] for b in relative(j))]
 assert 0<=z<len(first);j,t=first[z]
 d2,e2,q2,w=bankrow(bankpath,k2)
 end,m2=literal(P[t],w);assert not m&m2 and len(m2)==30+11*d2-6*e2+5*q2
 jcounts[j]-=1
 second=[(j,t) for j in sorted(jcounts) if jcounts[j] for t in sorted(index[tuple(end[x] for x in b)] for b in relative(j))]
 return k,j,t,second
