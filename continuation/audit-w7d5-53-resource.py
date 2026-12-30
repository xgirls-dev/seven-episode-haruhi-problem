#!/usr/bin/env python3
"""Audit repeat/closure profiles and write the exact within-block-repeat eligibility filter."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
import sys
def need(ok,msg):
 if not ok:raise SystemExit(msg)
rows=Counter()
for line in Path(sys.argv[1]).read_text().splitlines():
 d,e,q,r,c,n=map(int,line.split())
 need(0<=e<=13 and q==0 and n>0 and (d,e,q,r,c) not in rows and d<=4+6*e,"profile")
 if r:need(e>=8,"repeat cost")
 if c and e<=12:need(r==0,"closure repeat")
 rows[d,e,q,r,c]=n
need(sum(rows.values())==7995838,"census count")
p={(d,e,q) for d,e,q,r,c in rows if r==0}
repeats={(d,e,q) for d,e,q,r,c in rows if r==1}
cycles={(d,e,q) for d,e,q,r,c in rows if c and e<=12 and r==0}
@lru_cache(None)
def reach(n,d,e,q):
 if min(d,e,q)<0:return False
 if not n:return d==e==0
 return any(reach(n-1,d-a,e-b,q-c) for a,b,c in p)
need(len(p)==303 and len(repeats)==101 and len(cycles)==13,"profile counts")
need(sorted(x for x in repeats if reach(5,53-x[0],13-x[1],0))==[(5,8,0),(7,8,0),(9,8,0),(9,9,0),(11,9,0),(13,9,0),(15,9,0),(15,10,0),(17,10,0),(19,10,0),(21,11,0)],"repeat profiles")
need([(d,e) for d in range(4) for e in range(8-2*d) if reach(6,53-d,e,0)]==[(0,7),(1,5)],"O/q survivors")
need(sorted(x for x in cycles if reach(6,53-x[0],12-x[1],0))==[(0,0,0),(8,5,0),(18,8,0)],"A/B survivors")
need(reach(6,53,12,0) and reach(6,53,7,0),"path resources")
p2=Counter()
for (d,e,q,r,c),n in rows.items():
 if r<=1:p2[d,e,r]+=n
@lru_cache(None)
def exact(n,d,e,r):
 if min(d,e,r)<0:return False
 if not n:return d==e==r==0
 return any(exact(n-1,d-a,e-b,r-c) for a,b,c in p2)
eligible=sorted(k for k in p2 if exact(5,53-k[0],13-k[1],1-k[2]))
need(len(eligible)==22 and sum(p2[k] for k in eligible)==223 and sum(p2[k] for k in eligible if k[2])==190,"repeat eligibility")
Path(sys.argv[2]).write_text("".join(" ".join(map(str,k))+"\n" for k in eligible))
print("U53 q=0 resource audit passed.")
