#!/usr/bin/env python3
"""Rebuild and audit the U56 target-filtered bank and min-profile anchor census."""
from pathlib import Path
from hashlib import sha256
import os,subprocess,sys
cont=Path(__file__).resolve().parent;repo=cont.parent;shared=repo/'research/dot'
d=Path(sys.argv[1]).resolve();d.mkdir(parents=True,exist_ok=True)
if any(d.iterdir()):raise SystemExit('output directory must be empty')
def pin(path,h):
 a=sha256()
 with path.open('rb') as stream:
  for b in iter(lambda:stream.read(1048576),b''):a.update(b)
 if a.hexdigest()!=h:raise SystemExit('hash mismatch: '+str(path))
def apply(src,patch,dest):
 with patch.open('rb') as f:subprocess.run(['patch','-o',dest,src],stdin=f,check=True)
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
cc=[os.getenv('CXX','g++'),'-std=c++20','-O3','-I',shared]
apply(shared/'corridor-blocks.cpp',cont/'w7d4-qcap.patch',d/'qcap.cpp')
apply(d/'qcap.cpp',cont/'w7d4-profiles.patch',d/'profiles.cpp')
run([*cc,d/'profiles.cpp','-o',d/'profiles'])
run([d/'profiles','13',d/'profiles13.tsv','7','profiles'])
pin(d/'profiles13.tsv','3c1ceea74c201bbf4bc6ff23f38af931137b6a7de96e3ce46c4a11a4615db93a')
run([sys.executable,cont/'eligible-w7d5-prefix.py','56','16','4',d/'profiles13.tsv',d/'eligible56.tsv',d/'allowed56.tsv'])
apply(d/'profiles.cpp',cont/'w7d5-target-prefix.patch',d/'target.cpp')
run([*cc,d/'target.cpp','-o',d/'target'])
bank=d/'bank56.tsv'
run([d/'target','16',bank,'4',d/'eligible56.tsv',d/'allowed56.tsv'])
pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
census=d/'minimum-census.txt'
run([sys.executable,cont/'audit-w7d5-56-bank-and-minimum-census.py',d/'profiles13.tsv',d/'eligible56.tsv',bank,census])
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','SPECIAL','ZERO','FIRST_','ROOT_','FORK_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_')) or k in {'CENSUS','NO_ORIENT','BLOCK_PLAN','CUT_PLAN','ADAPTIVE_BLOCK','DIRECT_BAND_PLAN'})}
for mode in ('fast','oracle'):
 exe=d/('anchor-'+mode)
 run([*cc,cont/f'w7d5-56-anchor-{mode}.cpp','-o',exe])
 out=d/f'{mode}-census.txt'
 with out.open('w') as f: run([exe,bank,'56','0'],env=dict(env,ANCHOR='1',CENSUS='1'),stdout=f)
 if out.read_bytes()!=census.read_bytes():raise SystemExit(mode+' ordered census mismatch')
pin(census,'9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
print('U56 filtered bank and three independently computed ordered censuses audited; no root exclusion inferred.')
