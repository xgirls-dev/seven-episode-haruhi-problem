#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def pin(p,h):assert hashlib.sha256(p.read_bytes()).hexdigest()==h,p
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with tempfile.TemporaryDirectory(prefix='u56-rank9-packing-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 run([sys.executable,'-B',here/'derive-selected.py',bank,d/'selected.tsv'])
 # Both actual searches are compact enough to run even in smoke mode.
 for m,source in [('fast','check.cpp'),('oracle','oracle.cpp')]:
  exe=d/m;run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',geom.parent,here/source,'-o',exe])
  with (d/(m+'.tsv')).open('w')as f:run([exe,d/'selected.tsv'],stdout=f)
 run([sys.executable,'-B',here/'audit.py',d])
print('Five heavy rank modes excluded; no other A9 modes claimed.')
