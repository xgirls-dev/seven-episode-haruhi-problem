#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
def py(f,*args):run([sys.executable,'-B',here/f,*args])
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'resource-modes.tsv','fc31fc878fb8511f092c4930ef9ff37e13c8ec7eb82d397c2cf423a565fe0a2c')
with tempfile.TemporaryDirectory(prefix='u56-multiplicity-packing-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++');ex=d/'indexer';run([cc,'-std=c++20','-O2',here/'profile-index.cpp','-o',ex]);ix=d/'index.bin';meta=d/'meta.tsv';run([ex,bank,ix,meta])
 counts=d/'counts.tsv';py('derive-counts-dual.py',meta,here/'resource-modes.tsv',counts);assert counts.read_bytes()==(here/'counts.tsv').read_bytes()
 idx=d/'indexed';py('audit-indexed.py',bank,meta,ix,here/'resource-modes.tsv',idx);py('derive-selected.py',bank,meta,ix,counts,idx,d)
 for mode,source in [('fast','check.cpp'),('oracle','oracle.cpp')]:
  exe=d/mode;run([cc,'-O3','-std=c++20','-I',geom.parent,here/source,'-o',exe])
  for a in (7,9):
   with (d/f'a{a}-{mode}.tsv').open('w')as f:run([exe,d/f'a{a}-selected.tsv',a],stdout=f)
 py('audit.py',d)
print('Exact necessary packing exclusions verified; survivors are not path witnesses.')
