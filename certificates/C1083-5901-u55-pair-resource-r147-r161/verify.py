#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,subprocess,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);a=p.parse_args()
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n and sha256((here/n).read_bytes()).hexdigest()==h
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';assert sha256(geom.read_bytes()).hexdigest()=='be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c'
with TemporaryDirectory(prefix='c1083-') as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';bd.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',bd],check=True);bank=bd/'bank55.tsv'
 for source in ('pair.cpp','literal-check.cpp'):
  exe=d/Path(source).stem;subprocess.run(['g++','-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe],check=True)
  out=d/(Path(source).stem+'.tsv')
  with out.open('wb') as f:subprocess.run([exe,bank,'7','8',here/'b-ranks.txt'],check=True,stdout=f)
  assert out.read_bytes()==(here/'pairs.tsv').read_bytes()
 subprocess.run([sys.executable,'-B',here/'resource-check.py',bank],check=True)
print('C1083 verified: both rank-147 and rank-161 required-B families excluded.')
