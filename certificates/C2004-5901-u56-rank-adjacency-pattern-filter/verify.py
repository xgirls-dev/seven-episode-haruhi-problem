#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from functools import lru_cache
import argparse,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);args=ap.parse_args();repo=args.repo_root.resolve()
def pin(p,want):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 assert h.hexdigest()==want,p
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def parse(p,h=True):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[int(h):]]
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
rows=parse(here/'adjacency.tsv');assert len(rows)==16530
adj={t[:2]:t[2:]for t in rows};assert len(adj)==len(rows) and all(len(x)==3 and set(x)<={0,1}for x in adj.values())
assert set(parse(here/'scope.tsv'))=={tuple(sorted(x))for x in adj}
assert list(adj)==parse(here/'directed.tsv')
pcount=sorted(parse(here/'profile-counts.tsv'),key=lambda x:(x[3],x[:3]))
cases=parse(here/'path-scopes.tsv',False);expected=parse(here/'excluded-patterns.tsv')
assert len(cases)==1048 and len(set(cases))==1048 and cases==sorted(cases)
for t in cases:
 assert len(t)==6 and t==tuple(sorted(t)) and all(1<=x<=len(pcount)for x in t)
 assert tuple(sum(pcount[r-1][i]for r in t)for i in range(2))==(56,16) and 0<=sum(pcount[r-1][2]for r in t)<=4
with TemporaryDirectory(prefix='u56-adjacency-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++')
 run([cc,'-std=c++20','-O3',here/'derive.cpp','-o',d/'derive'])
 run([d/'derive',bank,here/'profile-counts.tsv',here/'scope.tsv',d/'words.tsv','2','18150641'])
 for mode,flags in [('fast',[]),('oracle',['-DLITERAL_ORACLE','-DFORWARD_ORACLE'])]:
  run([cc,'-std=c++20','-O3','-I'+str(geom.parent),*flags,here/'adjacency.cpp','-o',d/mode])
  with (d/(mode+'.tsv')).open('w')as f:run([d/mode,d/'words.tsv',here/'directed.tsv'],stdout=f)
  assert (d/(mode+'.tsv')).read_bytes()==(here/'adjacency.tsv').read_bytes()
 run([cc,'-std=c++20','-O3',here/'order-audit.cpp','-o',d/'order'])
 with (d/'out.tsv').open('w')as f:run([d/'order',here/'adjacency.tsv',here/'path-scopes.tsv'],stdout=f)
 assert parse(d/'out.tsv')==expected
def possible(t,pat):
 links=[[adj.get((a,b),(1,1,1))for b in t]for a in t]
 @lru_cache(None)
 def rec(mask,last,a,b,c):
  if mask==63:return (a,b,c)==(0,0,0)
  for i in range(6):
   if mask>>i&1:continue
   for j,n in enumerate((a,b,c)):
    if n and links[last][i][j]:
     q=[a,b,c];q[j]-=1
     if rec(mask|1<<i,i,*q):return True
  return False
 budget=(4,0,1)if pat==0 else(3,2,0)
 return any(rec(1<<i,i,*budget)for i in range(6))
actual=[(*t,int(possible(t,0)),int(possible(t,1)))for t in cases]
assert actual==expected
assert collections.Counter(t[-2:]for t in actual)=={(0,1):961,(0,0):48,(1,0):39}
print('16530 directed pairs and 1048 pattern exclusions independently verified; no original closure.')
