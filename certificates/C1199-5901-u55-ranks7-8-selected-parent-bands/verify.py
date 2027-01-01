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
base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN'})}
with TemporaryDirectory(prefix='rank78-selected-') as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'build';build.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',build],check=True);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 cc=['g++','-std=c++20','-O3','-I',str(geom.parent)]
 fast=d/'fast';subprocess.run([*cc,here/'check-paths.cpp','-o',fast],check=True)
 env=dict(base,ANCHOR='1',SPECIAL_LO='7',SPECIAL_HI='8',ANCHOR_MAX_WORKERS='1')
 census=d/'census.txt'
 with census.open('w') as f:subprocess.run([fast,bank,'55','0'],env=dict(env,CENSUS='1'),stdout=f,check=True)
 pin(census,'55e93c439d963cdfe4d3958a0456cf0df5e00152ae014f6fbd62e7ef5b8cc4a9')
 subprocess.run([sys.executable,'-B',here/'audit-census.py',bank,census,'7','8'],check=True)
 meta={int(t[1]):(int(t[2]),int(t[6])) for l in census.read_text().splitlines()[6:] for t in [l.split()]};assert len(meta)==30015
 bands=rows(here/'bands.tsv');ranks={int(r['b_rank']) for r in bands};assert len(ranks)==len(bands) and min(ranks)>8
 assert ranks=={int(l) for l in (here/'new-ranks.txt').read_text().splitlines()}
 led=rows(here/'ledger.tsv');keys={(int(r['b_rank']),*k(r)) for r in led}
 want={(b,pat,pos,i,off) for i,(off,b) in meta.items() if b in ranks for pat in (0,1) for pos in range(3)}
 assert len(led)==len(keys)==len(want) and keys==want
 assert all(int(r['depth_1'])==1 and int(r['depth_6'])==0 and all(int(r[f'depth_{i}'])>=0 for i in range(1,7)) for r in led)
 for r in bands:
  b=int(r['b_rank']);n=sum(bb==b for off,bb in meta.values());assert n==int(r['words']) and 6*n==int(r['hypotheses'])
 print('Audited',len(ranks),'required B ranks and',len(led),'exact parent alternatives',flush=True)
 subprocess.run([sys.executable,'-B',here/'audit-partition-evidence.py',census,here/'ledger.tsv',here/'partition-fast.tsv',here/'partition-oracle.tsv'],check=True)
 subprocess.run([sys.executable,'-B',here/'audit-adaptive-evidence.py',census,'fast','oracle'],check=True)
 subprocess.run([sys.executable,'-B',here/'audit-adaptive-evidence.py',census,'fast','oracle'],check=True)
 if not a.smoke:
  src=d/'oracle.cpp'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(src),str(here/'check-paths.cpp')],stdin=f,check=True)
  oracle=d/'oracle';subprocess.run([*cc,src,'-o',oracle],check=True)
  for exe,extra in [(fast,{}),(oracle,{'SPECIAL_VERIFY':'1'})]:
   for b in sorted(ranks):
    plan=d/f'{exe.name}-b{b}.plan';lines=[]
    for pat in (0,1):
     for pos in range(3):
      ids=sorted(i for bb,p0,j0,i,off in keys if (bb,p0,j0)==(b,pat,pos))
      pre=d/f'{exe.name}-b{b}-p{pat}j{pos}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f'{pat} {pos} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
    plan.write_text('\n'.join(lines)+'\n')
    subprocess.run([exe,bank,'55','0'],env=dict(env,ANCHOR_LIST_PLAN=str(plan),**extra),check=True)
    out=d/f'{exe.name}-b{b}.tsv'
    with out.open('w') as f:subprocess.run([sys.executable,'-B',here/'audit-run.py',census,plan],stdout=f,check=True)
    expected=[{k:v for k,v in r.items() if k!='b_rank'} for r in led if int(r['b_rank'])==b]
    assert rows(out)==expected
