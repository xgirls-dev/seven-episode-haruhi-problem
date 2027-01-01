#!/usr/bin/env python3
from pathlib import Path
import argparse,os,sys,subprocess,hashlib,tempfile,csv
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
with tempfile.TemporaryDirectory(prefix='u56-high-resource-')as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 exe=d/'index';meta=d/'meta.tsv';run([os.getenv('CXX','g++'),'-O2','-std=c++20',here/'profile-index.cpp','-o',exe]);run([exe,bank,d/'index.bin',meta])
 modes=d/'modes.tsv';out=d/'summary.txt'
 with out.open('w')as f:run([sys.executable,'-B',here/'derive.py',meta,modes],stdout=f)
 pin(modes,'ae935dd05bef6c433cee061761d38a8674d437571df701dc33cae64e1b192ca9')
 assert out.read_bytes()==(here/'resource-summary.txt').read_bytes()
 ranks={30,31,32,34,35,37,39,56,59,60,61,62,64,65,66,70,72,102,103,104,106,112,127,128,129}
 rr=list(csv.DictReader(modes.open(),delimiter='\t'));keys={(int(r['a_rank']),int(r['b_rank']))for r in rr}
 assert len(rr)==len(keys)==23066 and keys=={(x,b)for x in ranks for b in range(x+1,995)}
 assert sum(r['feasible']=='0'for r in rr)==22124
 print('Verified 22,124 impossible required-outside-rank resource modes, and all feasible multiplicities in the 25 stated scopes.')
