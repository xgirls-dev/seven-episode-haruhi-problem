#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile,csv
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
with tempfile.TemporaryDirectory(prefix='u56-selected-packing-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++');exe=d/'index';run([cc,'-std=c++20','-O2',here/'profile-index.cpp','-o',exe]);meta=d/'meta.tsv';ix=d/'idx.bin';run([exe,bank,ix,meta])
 modes=d/'modes.tsv';py('derive.py',meta,modes);assert modes.read_bytes()==(here/'resource-modes.tsv').read_bytes()
 py('derive-selected.py',bank,meta,ix,modes,d)
 for m,src in [('fast','check.cpp'),('oracle','oracle.cpp')]:
  exe=d/m;run([cc,'-O3','-std=c++20','-I',geom.parent,here/src,'-o',exe])
  for row in csv.DictReader((here/'expected.tsv').open(),delimiter='\t'):
   a=int(row['a_rank'])
   with (d/f'a{a}-{m}.tsv').open('w')as f:run([exe,d/f'a{a}-selected.tsv',d/f'a{a}-words.tsv'],stdout=f)
 py('audit.py',d,here/'expected.tsv')
