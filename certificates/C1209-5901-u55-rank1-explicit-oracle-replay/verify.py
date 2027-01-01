#!/usr/bin/env python3
"""Supplemental full explicit zero-resource oracle replay of C1205's direct subset."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,csv,subprocess,sys,os
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
parent=repo/'certificates/C1205-5901-u55-complete-rank1'
def pin(f,h):
 x=sha256()
 with f.open('rb') as s:
  for b in iter(lambda:s.read(1048576),b''):x.update(b)
 assert x.hexdigest()==h,(f,'hash mismatch')
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
for l in (here/'dependency-pins.txt').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(parent/n,h)
assert (here/'explicit-oracle.tsv').read_bytes()==(parent/'direct.tsv').read_bytes()
with (here/'explicit-oracle.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==1343 and len({(r['pattern'],r['position'],r['root'],r['kept_offset']) for r in rows})==1343
assert all(r['depth_1']=='1' and r['depth_6']=='0' and all(int(r[f'depth_{i}'])>=0 for i in range(1,7)) for r in rows)
print('All 1343 explicit-resource oracle direct vectors exactly match C1205.')
if not a.smoke:
 with TemporaryDirectory(prefix='rank1-explicit-') as td:
  d=Path(td)
  if a.existing_bank:bank=a.existing_bank.resolve()
  else:
   build=d/'bank';build.mkdir();subprocess.run([sys.executable,'-B',repo/'continuation/build-w7d5-55.py',build],check=True);bank=build/'bank55.tsv'
  pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
  geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  exe=d/'oracle';subprocess.run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,parent/'oracle.cpp','-o',exe],check=True)
  plan=d/'plan';lines=[]
  for p in (0,1):
   for j in range(3):
    ids=sorted(int(r['root']) for r in rows if (int(r['pattern']),int(r['position']))==(p,j))
    pre=d/f'p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f'{p} {j} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
  plan.write_text('\n'.join(lines)+'\n')
  base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  subprocess.run([exe,bank,'55','0'],env=dict(base,ANCHOR='1',ZERO_ANCHOR='1',ZERO_VERIFY='1',ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan)),check=True)
  out=d/'oracle.tsv'
  with out.open('w') as f:subprocess.run([sys.executable,'-B',parent/'audit-run.py',parent/'census.txt',plan],stdout=f,check=True)
  assert out.read_bytes()==(here/'explicit-oracle.tsv').read_bytes()
print('Supplemental replay audited; C1205 scope unchanged.')
