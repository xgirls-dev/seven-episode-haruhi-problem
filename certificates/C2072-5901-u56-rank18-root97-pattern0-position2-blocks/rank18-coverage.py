#!/usr/bin/env python3
"""Audit the union of the pinned full-start exclusions, not a new unrestricted proof."""
from pathlib import Path
from hashlib import sha256
import sys
p=Path(__file__).resolve().parent;deps=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent
def pin(f,h):assert sha256(f.read_bytes()).hexdigest()==h,f
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
res=[]
for l in (p/'rank18-coverage-dependencies.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);res.append(d)
manifest(p)
census=res[0]/'census.txt';roots=[]
for l in census.read_text().splitlines():
 t=l.split()
 if len(t)==8 and t[0]=='root' and int(t[6])==18:roots.append((int(t[1]),int(t[2])))
assert sorted(roots)==[(61,6762569),(97,11360990)]
need={(a,b,c,d)for a in range(2)for b in range(3)for c,d in roots}
got=[]
for x in res[1:]+[p]:
 for l in (x/'closed.tsv').read_text().splitlines()[1:]:
  got.append((*map(int,l.split()),x.name))
rows=[(*map(int,t[:4]),t[4])for l in (p/'rank18-coverage.tsv').read_text().splitlines()[1:]if(t:=l.split())]
assert sorted(got)==rows and len(got)==len(need)==12 and {r[:4]for r in got}==need
print('12/12 original ordinary U56 minimum-rank18 hypotheses covered by pinned exclusions.')
