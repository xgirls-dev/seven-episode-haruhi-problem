#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=p.parents[1]);ap.add_argument('--existing-bank',type=Path);a=ap.parse_args();repo=a.repo_root.resolve()
def digest(f):
 h=sha256()
 with f.open('rb')as x:
  for b in iter(lambda:x.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
for l in (p/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(p/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 d=Path(td)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';subprocess.run([sys.executable,repo/'continuation/build-w7d5-56.py',bd],check=True);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 exe=d/'check';subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',geom.parent,p/'strand-bound-check.cpp','-o',exe],check=True)
 result=subprocess.check_output([exe,bank]);assert result==(p/'strand-bound-check.log').read_bytes();print(result.decode().strip())
print('Necessary-condition lemma; no original exclusion.')
