#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,csv,subprocess,sys,os,functools
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--audit-recorded',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve()
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pairs=[tuple(map(int,l.split()))for l in (here/'scopes.tsv').read_text().splitlines()[1:]]
assert len(pairs)==2529 and pairs==sorted(set(pairs))and all(a<=b for a,b in pairs)
rows=list(csv.DictReader((here/'ledger.tsv').open(),delimiter='\t'))
keys=[(a,b,d,j)for a,b in pairs for d in range(1 if a==b else 2)for j in (3,4,5)]
assert len(rows)==len(keys)==15057
bad=set();listed=[]
for k,x in zip(keys,rows):
 assert k==tuple(int(x[f])for f in ('r0','r1','direction','join'))
 a,b,d,j=k;status=x['status'];count=int(x['mask_tests'])
 assert status in ('excluded','possible','unknown')and 0<=count<=100000001
 if status=='excluded':
  assert count<=100000000
  listed.append(k);bad.add((b,a,j)if d else(a,b,j))
assert len(bad)==len(listed)==1560
assert listed==[tuple(map(int,l.split()))for l in (here/'excluded.tsv').read_text().splitlines()[1:]]
with TemporaryDirectory(prefix='u56-directed-seams-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 de=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',de]);run([de,bank,here/'profile-counts.tsv',here/'scopes.tsv',d/'words.tsv','2','18150641'])
 pin(d/'words.tsv',(here/'words.sha256').read_text().strip())
 if not args.audit_recorded:
  for mode in ('fast','oracle'):
   exe=d/mode;run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])+[here/'check.cpp','-o',exe])
   with (d/(mode+'.tsv')).open('w')as f:run([exe,d/'words.tsv',here/'scopes.tsv'],stdout=f)
   pin(d/(mode+'.tsv'),digest(here/'ledger.tsv'))
def feasible(t,pat):
 @functools.lru_cache(None)
 def dfs(mask,last,a,b,c):
  if mask==63:return not(a or b or c)
  for i,x in enumerate(t):
   if mask>>i&1 or i and t[i-1]==x and not mask>>(i-1)&1:continue
   for j,v in enumerate((a,b,c),3):
    if v and (t[last],x,j)not in bad and dfs(mask|1<<i,i,a-(j==3),b-(j==4),c-(j==5)):return True
  return False
 p=(4,0,1)if pat==0 else(3,2,0)
 return any(dfs(1<<i,i,*p)for i in range(6)if i==0 or t[i]!=t[i-1])
scope=[tuple(map(int,l.split()))for l in (here/'rank56-at-study.tsv').open()]
assert len(scope)==len(set(scope))==3812 and all(len(t)==6 and t[0]==56 and t==tuple(sorted(t))for t in scope)
from itertools import combinations
assert {k for t in scope for k in combinations(t,2)}==set(pairs)
assert all(feasible(t,0)or feasible(t,1)for t in scope)
print('15057 paired directed seam cases, 1560 incompatibilities; 3812 rank orders remain feasible; no resource or original-anchor exclusion.')
