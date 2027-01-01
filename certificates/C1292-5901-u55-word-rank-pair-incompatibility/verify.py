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
with TemporaryDirectory(prefix='u55-a78-three-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';b.mkdir();run([sys.executable,'-B',repo/'continuation/build-w7d5-55.py',b]);bank=b/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 run([sys.executable,'-B',here/'derive.py',bank,d])
 led={}
 pairs=list(csv.DictReader((here/'pairs.tsv').open(),delimiter='\t'));key=lambda x:tuple(int(x[k])for k in ('c_rank','d_rank'))
 for mode in ('fast','oracle'):
  exe=d/mode
  run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])+[here/'check.cpp','-o',exe])
  with (d/f'{mode}.tsv').open('w')as f:run([exe,d/'words.tsv',here/'pairs.tsv'],stdout=f)
  rows=list(csv.DictReader((d/f'{mode}.tsv').open(),delimiter='\t'))
  assert len(rows)==39 and {key(x)for x in rows}=={key(x)for x in pairs}
  assert all(x['status']=='excluded' and int(x['disjoint_pairs'])==0 and int(x['pair_checks'])==int(x['c_words'])*int(x['d_masks'])for x in rows)
  led[mode]=rows
 assert led['fast']==led['oracle']
print('All 39 profile-rank pairs independently excluded by exact disjointness.')
