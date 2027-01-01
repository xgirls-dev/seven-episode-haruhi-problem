#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,csv,subprocess,sys,os
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args()
def pin(f,h):assert sha256(f.read_bytes()).hexdigest()==h
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
def rows(f):return list(csv.DictReader(f.open(),delimiter='\t'))
def k(r):return tuple(int(r[n]) for n in ('pattern','position','root','kept_offset'))
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory(prefix='rank1-selected-') as dd:
 d=Path(dd)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'build';build.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',build],check=True);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 subprocess.run([sys.executable,'-B',here/'audit-census.py',bank,here/'census.txt','1','1'],check=True)
 census={int(t[1]):int(t[2]) for l in (here/'census.txt').read_text().splitlines()[6:] for t in [l.split()]};assert len(census)==374
 led=rows(here/'ledger.tsv');before=rows(here/'parent-open-before.tsv');closed=rows(here/'parent-closures.tsv');keys={k(r) for r in led}
 assert len(keys)==len(led)==len(closed) and keys=={k(r) for r in closed} and keys<={k(r) for r in before}
 assert all(p in (0,1) and j in range(3) and census[i]==off for p,j,i,off in keys)
 assert all(int(r['depth_1'])==1 and int(r['depth_6'])==0 and all(int(r[f'depth_{i}'])>=0 for i in range(1,7)) for r in led)
 print('Audited',len(led),'selected exact parent alternatives',flush=True)
 if not a.smoke:
  base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN'})}
  for source,extra in [('check-paths.cpp',{'SPECIAL_LO':'1','SPECIAL_HI':'1','COARSE_ANCHOR_TREE':'1','CLEAR_FIRST_TARGET_CACHE':'1'}),('oracle.cpp',{'ZERO_ANCHOR':'1','ZERO_VERIFY':'1','BOUNDED_ANCHOR_TREE':'1','BOUNDED_ANCHOR_CACHE':'1','BOUNDED_ANCHOR_CACHE_BYTES':'67108864'})]:
   exe=d/Path(source).stem;subprocess.run(['g++','-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe],check=True)
   plan=d/(exe.name+'.plan');lines=[]
   for p in (0,1):
    for j in range(3):
     ids=sorted(i for pp,jj,i,off in keys if (pp,jj)==(p,j))
     if not ids:continue
     pre=d/f'{exe.name}-p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f'{p} {j} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
   plan.write_text('\n'.join(lines)+'\n')
   env=dict(base,ANCHOR='1',ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan),**extra)
   subprocess.run([exe,bank,'55','0'],env=env,check=True)
   out=d/(exe.name+'.tsv')
   with out.open('w') as f:subprocess.run([sys.executable,'-B',here/'audit-run.py',here/'census.txt',plan],stdout=f,check=True)
   assert out.read_bytes()==(here/'ledger.tsv').read_bytes()
