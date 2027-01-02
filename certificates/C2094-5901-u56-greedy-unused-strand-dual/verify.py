#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,os
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=p.parents[1]);ap.add_argument('--certificate-root',type=Path,default=p.parent);a=ap.parse_args()
def pin(f,h):assert sha256(f.read_bytes()).hexdigest()==h,f
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
manifest(p)
for l in (p/'dependency.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=a.certificate_root.resolve()/n;pin(d/'SHA256SUMS',h);manifest(d)
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 exe=Path(td)/'dual';subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',geom.parent,p/'strand-dual-audit.cpp','-o',exe],check=True)
 result=subprocess.check_output([exe]);assert result==(p/'strand-dual-audit.log').read_bytes();print(result.decode().strip())
print('Necessary-condition lemma; no original exclusion.')
