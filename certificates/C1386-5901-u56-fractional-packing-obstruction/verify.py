#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);args=ap.parse_args();repo=args.repo_root.resolve()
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
with TemporaryDirectory(prefix='u56-fractional-witness-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 de=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',de]);run([de,bank,here/'profile-counts.tsv',here/'scope.tsv',d/'words.tsv','6','18150641'])
 exe=d/'check';run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/'check.cpp','-o',exe]);run([exe,d/'words.tsv',here/'witness.tsv'])
