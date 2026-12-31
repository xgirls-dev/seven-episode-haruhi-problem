#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,csv,subprocess,sys
here=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);a=p.parse_args()
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n and sha256((here/n).read_bytes()).hexdigest()==h
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';assert sha256(geom.read_bytes()).hexdigest()=='be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c'
expected=list(csv.DictReader((here/'ledger.tsv').open(),delimiter='\t'))
with TemporaryDirectory(prefix='c1095-') as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';bd.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',bd],check=True);bank=bd/'bank55.tsv'
 subprocess.run([sys.executable,'-B',here/'audit-cases.py',bank],check=True)
 for source in ('packing.cpp','literal-packing.cpp'):
  exe=d/Path(source).stem;subprocess.run(['g++','-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe],check=True)
  out=d/(Path(source).stem+'.tsv')
  with out.open('wb') as f:subprocess.run([exe,bank,here/'cases.tsv'],check=True,stdout=f)
  actual=list(csv.DictReader(out.open(),delimiter='\t'));assert len(actual)==len(expected) and all(all(x[k]==y[k] for k in x if k not in ("nodes","checks")) and x['status']=='excluded' for x,y in zip(actual,expected))
print('C1095 verified: seven additional required B ranks excluded.')
