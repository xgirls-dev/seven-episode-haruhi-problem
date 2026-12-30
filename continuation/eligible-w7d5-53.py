#!/usr/bin/env python3
"""Produce complete union of U53 S0/S1 resource-eligible repeat-free profiles."""
from pathlib import Path
from functools import lru_cache
import sys
p={}
for line in Path(sys.argv[1]).read_text().splitlines():
 d,e,q,n=map(int,line.split());k=d,e,q
 if not(0<=d<=53 and 0<=e<=13 and 0<=q<=7 and n>0 and k not in p):raise SystemExit("invalid profile")
 p[k]=n
if len(p)!=1223 or sum(p.values())!=32660085:raise SystemExit("profile total")
@lru_cache(None)
def f(n,d,e,q):
 if min(d,e,q)<0:return False
 if not n:return d==e==0
 return any(f(n-1,d-a,e-b,q-c) for a,b,c in p)
union=set()
for s,expected in [(0,(542,660263,233,5188)),(1,(149,74481,75,1142))]:
 E=13-s;Q=7-7*s
 keep=sorted(k for k in p if f(5,53-k[0],E-k[1],Q-k[2]))
 union.update(keep)
 rank={a:i for i,a in enumerate(sorted(keep,key=lambda k:(p[k],k)),1)}
 allowed=[a for a in keep if any(rank[a]<=rank[b] and f(4,53-a[0]-b[0],E-a[1]-b[1],Q-a[2]-b[2]) for b in keep)]
 observed=len(keep),sum(p[k] for k in keep),len(allowed),sum(p[k] for k in allowed)
 if observed!=expected:raise SystemExit("census discrepancy")
 print("S",s,"eligible profiles/words, root profiles/words",*observed)
Path(sys.argv[2]).write_text("".join(" ".join(map(str,k))+"\n" for k in sorted(union)))
if len(sys.argv)>3:
 from collections import Counter
 c=Counter()
 for line in Path(sys.argv[3]).open():
  d,e,q,r,z,w=line.split();k=tuple(map(int,(d,e,q)))
  if int(r)!=0 or k not in union:raise SystemExit("noneligible emitted word")
  c[k]+=1
 if c!=Counter({k:p[k] for k in union}):raise SystemExit("filtered bank count")
 print("Filtered bank profile counts agree with complete census.")
