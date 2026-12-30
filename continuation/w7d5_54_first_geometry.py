"""Independent literal root/first-join census and exact symmetry groups."""
from pathlib import Path
from itertools import permutations
from hashlib import sha256
from functools import lru_cache
P=list(permutations(range(7)));index={x:i for i,x in enumerate(P)}
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def cl(a):
 i=a.index(0);return a[i:]+a[:i]
@lru_cache(None)
def load(path):
 b=Path(path).read_bytes()
 need(sha256(b).hexdigest()=="7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d","census hash")
 lines=b.decode().splitlines();need(lines[4]=="bank 2116749" and len(lines)==8913,"census length")
 return lines[6:]
@lru_cache(None)
def relative(j):
 a=tuple(range(7));out=[]
 for b in P:
  if b[:6-j]!=a[j:6]:continue
  word=a[:6]+b[6-j:6]
  if any(len(set(word[cut:cut+6]))==6 for cut in range(1,j)):continue
  out.append(b)
 need(len(out)=={3:8,4:44,5:296}[j],"relative bridge count")
 return out
@lru_cache(maxsize=1024)
def geometry(p,root,census):
 lines=load(str(census))
 need(p in (0,1) and 0<=root<len(lines),"case")
 tag,i,k,d,e,q,rank,w=lines[root].split();k,d,e,q,rank=map(int,(k,d,e,q,rank));need(tag=="root" and int(i)==root,"root")
 a=tuple(range(7));m={cl(a)}
 def add(a):
  c=cl(a);need(c not in m,"repeat-free root");m.add(c)
 for c in w:
  if c=="A":a=(a[2],a[3],a[4],a[5],a[1],a[0],a[6]);add(a)
  elif c=="B":a=(a[2],a[3],a[4],a[5],a[1],a[6],a[0]);add(a)
  elif c=="q":a=a[1:]+a[:1];need(cl(a) in m,"q endpoint")
  else:
   n=int(c);need(0<=n<=5,"digit")
   for _ in range(n):a=a[1:6]+a[:1]+a[6:];add(a)
 need(len(m)==30+11*d-6*e+5*q,"mask size")
 choices=[];blocked=[];groups={}
 for j in (3,5 if p==0 else 4):
  targets=sorted(index[tuple(a[x] for x in b)] for b in relative(j))
  for t in targets:
   b=P[t];z=len(choices);choices.append((j,t))
   if cl(b) in m:
    blocked.append(z);continue
   inv=tuple(b.index(x) for x in range(7))
   norm=tuple(sorted(cl(tuple(inv[x] for x in c)) for c in m))
   groups.setdefault((j,norm),[]).append(z)
 need(len(choices)==(304 if p==0 else 52) and len(set(choices))==len(choices),"choice census")
 need(len(blocked)+sum(map(len,groups.values()))==len(choices),"partition")
 return k,choices,blocked,list(groups.values())
