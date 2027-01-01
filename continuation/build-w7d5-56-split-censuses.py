#!/usr/bin/env python3
"""Rebuild the four U56 singleton re-anchor censuses and audit all hashes."""
from pathlib import Path
import argparse,csv,hashlib,os,subprocess,sys
cont=Path(__file__).resolve().parent;repo=cont.parent
p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--existing-bank',type=Path);a=p.parse_args()
d=a.output.resolve();d.mkdir(parents=True,exist_ok=True)
if any(d.iterdir()):raise SystemExit('output must be empty')
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
if a.existing_bank:bank=a.existing_bank.resolve()
else:
 b=d/'bank-build';run([sys.executable,cont/'build-w7d5-56.py',b]);bank=b/'bank56.tsv'
modes=d/'modes.tsv'
run([sys.executable,repo/'certificates/C1216-5901-u56-split-ranks6-9-resource-modes/derive-and-audit.py',bank,modes])
assert modes.read_bytes()==(repo/'certificates/C1216-5901-u56-split-ranks6-9-resource-modes/resource-modes.tsv').read_bytes()
cc=os.getenv('CXX','g++')
exe=d/'indexer';run([cc,'-std=c++20','-O2',cont/'w7d5-56-profile-index.cpp','-o',exe])
ix=d/'index.bin';meta=d/'profiles.tsv';run([exe,bank,ix,meta])
indexed=d/'indexed';run([sys.executable,cont/'audit-w7d5-56-group-census-indexed.py',bank,meta,ix,modes,indexed])
summary=list(csv.DictReader((cont/'w7d5-56-split-census-summary.tsv').open(),delimiter='\t'))
for r in summary:
 f=indexed/f"a{r['a_lo']}-{r['a_hi']}-census.txt"
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['census_sha256']
 assert len(f.read_text().splitlines())==int(r['words'])+6
env={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','SPECIAL','ZERO','FIRST_','ROOT_','FORK_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','BATCH_')) or k in {'CENSUS','NO_ORIENT','BLOCK_PLAN','CUT_PLAN','ADAPTIVE_BLOCK','DIRECT_BAND_PLAN'})}
for mode in ('fast','oracle'):
 b=d/mode;b.mkdir();exe=b/'checker';run([cc,'-std=c++20','-O3','-I',repo/'research/dot',cont/f'w7d5-56-group-{mode}.cpp','-o',exe])
 plan=b/'batch.plan'
 with plan.open('w') as f:
  for r in summary:
   lo,hi,n=r['a_lo'],r['a_hi'],r['words'];print(lo,hi,0,0,0,0,n,0,'unused',b/f'a{lo}-{hi}-census.txt',file=f)
 run([exe,bank,'56','0'],env=dict(env,ANCHOR='1',BATCH_CENSUS_ONLY='1',ANCHOR_BATCH_PLAN=str(plan)))
 for r in summary:
  name=f"a{r['a_lo']}-{r['a_hi']}-census.txt";assert (b/name).read_bytes()==(indexed/name).read_bytes()
print('All four independently indexed and two compiled singleton censuses matched. No geometric exclusions claimed.')
