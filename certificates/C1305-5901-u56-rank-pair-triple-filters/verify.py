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
with TemporaryDirectory(prefix='u56-rank-filters-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 run([sys.executable,'-B',here/'derive.py',bank,d])
 for kind,filename,n,keys in [('pair','pairs.tsv',146,('c_rank','d_rank')),('triple','triples.tsv',135,('a_rank','b_rank','c_rank'))]:
  led={};cases=list(csv.DictReader((here/filename).open(),delimiter='\t'));key=lambda x:tuple(int(x[k])for k in keys)
  for mode in ('fast','oracle'):
   exe=d/f'{kind}-{mode}'
   run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])+[here/f'{kind}.cpp','-o',exe])
   with (d/f'{kind}-{mode}.tsv').open('w')as f:run([exe,d/'words.tsv',here/filename],stdout=f)
   rows=list(csv.DictReader((d/f'{kind}-{mode}.tsv').open(),delimiter='\t'))
   assert len(rows)==n and {key(x)for x in rows}=={key(x)for x in cases} and all(x['status']=='excluded'for x in rows)
   if kind=='pair':assert all(int(x['placement_checks'])==int(x['c_words'])*int(x['d_words'])*5040 for x in rows)
   else:assert all(int(x['third_checks'])<=100000000 for x in rows)
   led[mode]=rows
  assert led['fast']==led['oracle']
 run([sys.executable,'-B',here/'enumerate-tuples.py',d/'meta.tsv',d/'tuples.tsv'])
 exe=d/'counter';run([os.getenv('CXX','g++'),'-O3','-std=c++20',here/'count.cpp','-o',exe])
 with (d/'counts.tsv').open('w')as f:run([exe,d/'meta.tsv'],stdout=f)
 run([sys.executable,'-B',here/'audit.py',d])
print('146 rank pairs and 135 rank triples independently excluded; 9897 distinct resource multisets ruled out.')
