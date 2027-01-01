#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--prior-package',type=Path);p.add_argument('--c1224-package',type=Path);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
prior=a.prior_package.resolve()if a.prior_package else repo/'certificates/C1220-5901-u56-ranks7-9-multiplicity-packing'
previous=a.c1224_package.resolve()if a.c1224_package else repo/'certificates/C1224-5901-u56-forced-three-singleton-pairs'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
def py(path,*args):run([sys.executable,'-B',path,*args])
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
for l in (here/'C1220-SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(prior/n,h)
for l in (here/'C1224-SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(previous/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with tempfile.TemporaryDirectory(prefix='u56-three-singleton-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++');ex=d/'indexer';run([cc,'-std=c++20','-O2',prior/'profile-index.cpp','-o',ex]);ix=d/'index.bin';meta=d/'meta.tsv';run([ex,bank,ix,meta])
 counts=d/'counts.tsv';py(prior/'derive-counts-dual.py',meta,prior/'resource-modes.tsv',counts);assert counts.read_bytes()==(prior/'counts.tsv').read_bytes()
 idx=d/'indexed';py(prior/'audit-indexed.py',bank,meta,ix,prior/'resource-modes.tsv',idx);py(prior/'derive-selected.py',bank,meta,ix,counts,idx,d)
 py(previous/'prepare-pairs.py',bank,meta,ix,counts,d)
 for m,s in [('fast','check.cpp'),('oracle','oracle.cpp')]:
  exe=d/(m+'-scope');run([cc,'-O3','-std=c++20','-I',geom.parent,prior/s,'-o',exe])
  for a in (7,9):
   with (d/f'a{a}-scope-{m}.tsv').open('w')as f:run([exe,d/f'a{a}-scope.tsv',a],stdout=f)
 py(previous/'build-pairs.py',bank,meta,ix,counts,d)
 for m,s in [('fast','packing.cpp'),('oracle','literal-packing.cpp')]:
  exe=d/(m+'-pair');run([cc,'-O3','-std=c++20','-I',geom.parent,previous/s,'-o',exe])
  for a in (7,9):
   with (d/f'a{a}-pair-{m}.tsv').open('w')as f:run([exe,d/f'a{a}-words.tsv',d/f'a{a}-cases.tsv',a],stdout=f)
 py(previous/'audit.py',d)
 py(here/'survivors.py',d)
 for m,s in [('fast','triple.cpp'),('oracle','oracle.cpp')]:
  exe=d/(m+'-triple');run([cc,'-O3','-std=c++20','-I',geom.parent,here/s,'-o',exe])
  for a in (7,9):
   with (d/f'a{a}-triple-{m}.tsv').open('w')as f:run([exe,d/f'a{a}-words.tsv',d/f'a{a}-survivors.tsv',a],stdout=f)
 py(here/'audit.py',d)
print('All forced-three A7 and A9 outside modes are excluded.')
