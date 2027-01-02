#!/usr/bin/env python3
from itertools import permutations
from pathlib import Path
from collections import defaultdict
import sys
census=Path(sys.argv[1]);states=list(permutations(range(7)))
def cl(t):
 i=t.index(0);return t[i:]+t[:i]
def literal(word):
 s=tuple(range(7));mask={cl(s)}
 for c in word:
  if c=='A':s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6]);assert cl(s)not in mask;mask.add(cl(s))
  elif c=='B':s=(s[2],s[3],s[4],s[5],s[1],s[6],s[0]);assert cl(s)not in mask;mask.add(cl(s))
  elif c=='q':s=s[1:]+s[:1];assert cl(s)in mask
  else:
   for _ in range(int(c)):s=s[1:6]+s[:1]+s[6:];assert cl(s)not in mask;mask.add(cl(s))
 return s,mask
def targets(s,j):
 for tid,t in enumerate(states):
  if t[:6-j]!=s[j:6]:continue
  stream=s[:6]+t[6-j:6]
  if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):yield tid,t
c=[l.split()for l in census.read_text().splitlines()if l.startswith('root ')and len(l.split())==8]
assert tuple(map(int,c[232][1:7]))==(232,17393861,0,0,0,1)
end,mask=literal(c[232][7]);assert len(mask)==30
print('pattern\tshard\tseam\ttarget\trepresentative')
for pat,js in [(0,(3,5)),(1,(3,4))]:
 groups={};z=0
 for j in js:
  for tid,t in targets(end,j):
   if cl(t)in mask:rep=-1
   else:
    inv={v:i for i,v in enumerate(t)}
    key=(j,tuple(sorted(cl(tuple(inv[x]for x in u))for u in mask)))
    rep=groups.setdefault(key,z)
   print(pat,z,j,tid,rep,sep='\t');z+=1
 assert z==(304 if pat==0 else 52)
 assert len(groups)==(150 if pat==0 else 24)
