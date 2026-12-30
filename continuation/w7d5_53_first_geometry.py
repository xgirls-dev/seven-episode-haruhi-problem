"""Independent literal root and long-join reconstruction (7 symbols)."""
from pathlib import Path
from itertools import permutations
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def cl(a):
 i=a.index(0);return a[i:]+a[:i]
def geometry(s,p,root,census):
 lines=Path(census).read_text().splitlines()
 need(s in (0,1) and p in (0,1),"case")
 need(lines[4]==f"bank {660263 if s==0 else 74481}","kept count")
 count=5188 if s==0 else 1142
 need(len(lines)==count+6 and 0<=root<count,"root count")
 tag,i,k,d,e,q,rank,w=lines[root+6].split()
 k,d,e,q,rank=map(int,(k,d,e,q,rank));need(tag=="root" and int(i)==root,"root")
 a=tuple(range(7));m={cl(a)}
 def add(a):
  c=cl(a);need(c not in m,"repeat-free root");m.add(c)
 for c in w:
  if c=="A":a=(a[2],a[3],a[4],a[5],a[1],a[0],a[6]);add(a)
  elif c=="B":a=(a[2],a[3],a[4],a[5],a[1],a[6],a[0]);add(a)
  elif c=="q":a=a[1:]+a[:1];need(cl(a) in m,"q endpoint merge")
  else:
   n=int(c);need(0<=n<=5,"digit")
   for _ in range(n):a=a[1:6]+a[:1]+a[6:];add(a)
 need(len(m)==30+11*d-6*e+5*q,"mask count")
 choices=[];groups={}
 for j in (3,5 if p==0 else 4):
  for t,b in enumerate(permutations(range(7))):
   if b[:6-j]!=a[j:6]:continue
   word=a[:6]+b[6-j:6]
   if any(len(set(word[cut:cut+6]))==6 for cut in range(1,j)):continue
   inv={x:i for i,x in enumerate(b)}
   norm=tuple(sorted(cl(tuple(inv[x] for x in c)) for c in m))
   key=(j,norm)
   z=len(choices);choices.append((j,t));groups.setdefault(key,[]).append(z)
 need(len(choices)==(304 if p==0 else 52) and len(set(choices))==len(choices),"choice census")
 return k,choices,groups
