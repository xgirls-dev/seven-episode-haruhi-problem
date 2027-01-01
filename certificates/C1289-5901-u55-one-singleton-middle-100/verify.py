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
 for a,n,h in ((7,143,'d7a0e7bf73775fa41d2b188d3ccc59fd09a68dcf34a6d808c90c3f97d71abf1e'),(8,163,'523987231e78c9a0762b085385658c495728560e6b9e07391083c601a1518287')):
  cases=list(csv.DictReader((d/f'a{a}-cases.tsv').open(),delimiter='\t'))
  key=lambda r:tuple(int(r[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank'))
  assert len(cases)==len({key(x)for x in cases})==n
  led={}
  for mode in ('fast','oracle'):
   exe=d/mode
   if not exe.exists():run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/(mode+'.cpp'),'-o',exe])
   with (d/f'a{a}-{mode}.tsv').open('w')as f:run([exe,d/'words.tsv',d/f'a{a}-cases.tsv',a],stdout=f)
   rows=list(csv.DictReader((d/f'a{a}-{mode}.tsv').open(),delimiter='\t'))
   assert len(rows)==n and {key(x)for x in rows}=={key(x)for x in cases}and all(x['status']=='excluded'for x in rows)
   head=list(rows[0]);payload='\t'.join(head)+'\n'+''.join('\t'.join(row[h]for h in head)+'\n'for row in sorted(rows,key=key))
   assert sha256(payload.encode()).hexdigest()==h
   led[mode]=payload
  assert led['fast']==led['oracle']
print('All 306 selected four-outside-word/rank cases independently excluded.')
