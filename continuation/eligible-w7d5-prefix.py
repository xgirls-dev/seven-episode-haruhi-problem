#!/usr/bin/env python3
"""Conservative resource-feasible full profiles and strand-boundary prefixes.
Known repeat-free cap-13 census is complete; above 13 we use a superset.
"""
from pathlib import Path
import sys
U,E,Q=map(int,sys.argv[1:4])
known={}
for line in Path(sys.argv[4]).read_text().splitlines():
 d,e,q,n=map(int,line.split());assert (d,e,q) not in known and n>0
 known[d,e,q]=n
assert len(known)==1223 and sum(known.values())==32660085
assert 0<=U<=60 and 0<=E<=20 and 0<=Q<=7
sup={k for k in known if k[0]<=U and k[2]<=Q and k[1]<=E+5}
for e in range(14,E+6):
 for d in range(min(U,4+6*e)+1):
  for q in range(Q+1):
   if 1<=30+11*d-6*e+5*q<=720:sup.add((d,e,q))
full={k for k in sup if k[1]<=E}
# DP over 5 remaining blocks, exact d/e/q. Using bitset deficit convolution.
p={}
for d,e,q in full:p.setdefault((e,q),[]).append(d)
current={(0,0):1};mask=(1<<(U+1))-1
for _ in range(5):
 nxt={}
 for (e,q),bits in current.items():
  for (a,b),ds in p.items():
   if e+a>E or q+b>Q:continue
   key=e+a,q+b
   shifted=0
   for d in ds:shifted|=bits<<d
   nxt[key]=nxt.get(key,0)|(shifted&mask)
 current=nxt
eligible={k for k in full if any((current.get((E-k[1],q),0)>>(U-k[0]))&1 for q in range(Q-k[2]+1))}
allowed=set(eligible)
for d,e,q in eligible:
 for a,b,c in sup:
  if a>d or c>q:continue
  for seam in (0,1):
   x=d-a;y=e-b+5-seam;z=q-c-seam
   if 0<=y<=E+5 and z>=0:
    allowed.add((x,y,z))
Path(sys.argv[5]).write_text("".join(" ".join(map(str,k))+"\n" for k in sorted(eligible)))
Path(sys.argv[6]).write_text("".join(" ".join(map(str,k))+"\n" for k in sorted(allowed)))
print("eligible profiles",len(eligible),"allowed prefix profiles",len(allowed),"known eligible words",sum(known[k] for k in eligible if k in known),"relaxed high profiles",sum(k[1]>13 for k in eligible))
