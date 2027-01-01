#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--prior-package',type=Path);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
prior=a.prior_package.resolve()if a.prior_package else repo/'certificates/C1220-5901-u56-ranks7-9-multiplicity-packing'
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
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with tempfile.TemporaryDirectory(prefix='u56-mixed-three-four-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++');ex=d/'indexer';run([cc,'-std=c++20','-O2',prior/'profile-index.cpp','-o',ex]);ix=d/'index.bin';meta=d/'meta.tsv';run([ex,bank,ix,meta])
 counts=d/'counts.tsv';py(prior/'derive-counts-dual.py',meta,prior/'resource-modes.tsv',counts);assert counts.read_bytes()==(prior/'counts.tsv').read_bytes()
 idx=d/'indexed';py(prior/'audit-indexed.py',bank,meta,ix,prior/'resource-modes.tsv',idx);py(prior/'derive-selected.py',bank,meta,ix,counts,idx,d)
 py(here/'prepare.py',d)
 for mode,source in [('fast','check.cpp'),('oracle','oracle.cpp')]:
  exe=d/('scope-'+mode);run([cc,'-O3','-std=c++20','-I',geom.parent,prior/source,'-o',exe])
  with (d/f'scope-{mode}.tsv').open('w')as f:run([exe,d/'scope.tsv',7],stdout=f)
 py(here/'derive.py',bank,meta,ix,d)
 for mode in ('fast','oracle'):
  exe=d/('pair-'+mode);run([cc,'-O3','-std=c++20','-I',geom.parent,here/('pair-'+mode+'.cpp'),'-o',exe])
  for m in (2,3):
   with (d/f'm{m}-{mode}.tsv').open('w')as f:run([exe,d/f'm{m}-words.tsv',d/f'm{m}-cases.tsv',7,m],stdout=f)
  exe=d/('four-'+mode);run([cc,'-O3','-std=c++20','-I',geom.parent,here/('four-'+mode+'.cpp'),'-o',exe])
  with (d/f'm4-{mode}.tsv').open('w')as f:run([exe,d/'m4-words.tsv',d/'m4-cases.tsv',7],stdout=f)
 py(here/'audit.py',d,'prepare')
 for mode in ('fast','oracle'):
  exe=d/('triple-'+mode);run([cc,'-O3','-std=c++20','-I',geom.parent,here/('triple-'+mode+'.cpp'),'-o',exe])
  for m in (2,3):
   with (d/f'triple{m}-{mode}.tsv').open('w')as f:run([exe,d/f'm{m}-words.tsv',d/f'triple{m}.tsv',7],stdout=f)
 py(here/'audit.py',d,'quad')
 for mode in ('fast','oracle'):
  exe=d/('quad-'+mode);run([cc,'-O3','-std=c++20','-I',geom.parent,here/('quad-'+mode+'.cpp'),'-o',exe])
  with (d/f'quad-{mode}.tsv').open('w')as f:run([exe,d/'m2-words.tsv',d/'quad.tsv',7],stdout=f)
 py(here/'audit.py',d,'final')
print('15 distinct A7 alternate words excluded.')
