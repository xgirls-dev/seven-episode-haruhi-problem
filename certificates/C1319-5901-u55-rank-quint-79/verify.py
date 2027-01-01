#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def pin(f,h):
 v=sha256()
 with f.open('rb')as s:
  for b in iter(lambda:s.read(1048576),b''):v.update(b)
 assert v.hexdigest()==h,f
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
def run(v,**kw):subprocess.run(list(map(str,v)),check=True,**kw)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory(prefix='u55-rank-quints-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-55.py',b]);bank=b/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 run([sys.executable,'-B',here/'derive.py',bank,here/'profile-counts.tsv',here/'tuples.tsv',d/'words.tsv','5','6016133'])
 keys=tuple(f'r{i}'for i in range(5));key=lambda x:tuple(int(x[k])for k in keys)
 cases=list(csv.DictReader((here/'tuples.tsv').open(),delimiter='\t'));led={}
 for mode in ('fast','oracle'):
  exe=d/mode;run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])+[here/'check.cpp','-o',exe])
  with (d/f'{mode}.tsv').open('w')as f:run([exe,d/'words.tsv',here/'tuples.tsv'],stdout=f)
  rows=list(csv.DictReader((d/f'{mode}.tsv').open(),delimiter='\t'))
  assert len(rows)==79 and {key(x)for x in rows}=={key(x)for x in cases}
  assert all(x['status']=='excluded'and int(x['mask_tests'])<=100000000 and int(x['nodes'])<=500000 for x in rows)
  led[mode]=rows
 assert led['fast']==led['oracle']
print('All 79 rank quintuples independently fail five-mask packing.')
