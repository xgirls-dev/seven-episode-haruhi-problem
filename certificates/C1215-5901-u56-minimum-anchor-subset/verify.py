#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,subprocess,sys,csv,os
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def pin(f,h):
 x=sha256()
 with f.open('rb') as stream:
  for b in iter(lambda:stream.read(1048576),b''):x.update(b)
 assert x.hexdigest()==h,(f,'hash mismatch')
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
def run(args,**kw):return subprocess.run(list(map(str,args)),check=True,**kw)
def py(script,*args,**kw):return run([sys.executable,'-B',here/script,*args],**kw)
def rows(f):
 with f.open() as x:return list(csv.DictReader(x,delimiter='\t'))
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'census.txt','9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
with TemporaryDirectory(prefix='u56-partial-') as td:
 d=Path(td)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank';build.mkdir();run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',build]);bank=build/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 c=d/'census.txt';py('audit-census.py',here/'profiles13.tsv',here/'eligible56.tsv',bank,c);assert c.read_bytes()==(here/'census.txt').read_bytes()
 py('audit-resource.py',56,16,4,bank,c)
 py('audit-subset.py',c,here/'ledger.tsv',here/'oracle.tsv',here/'frontier.tsv')
 if not a.smoke:
  base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK','RANK_ORDER','ORDINARY_VERIFY'})}
  led=rows(here/'ledger.tsv')
  for source in ('check-paths.cpp','oracle.cpp'):
   exe=d/Path(source).stem;run([base.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe])
   plan=d/(exe.name+'.plan');lines=[]
   for p in (0,1):
    for j in range(3):
     ids=sorted(int(r['root']) for r in led if (int(r['pattern']),int(r['position']))==(p,j))
     if not ids:continue
     pre=d/f'{exe.name}-p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f'{p} {j} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
   plan.write_text('\n'.join(lines)+'\n')
   extra={'ORDINARY_VERIFY':'1','COARSE_ANCHOR_TREE':'1'} if source=='oracle.cpp' else {}
   run([exe,bank,'56','0'],env=dict(base,ANCHOR='1',ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan),**extra))
   out=d/(exe.name+'.tsv')
   with out.open('w') as f:py('audit-run.py',c,plan,stdout=f)
   assert out.read_bytes()==(here/'ledger.tsv').read_bytes()
print('Scoped U56 partial exact search checked; no unrestricted lower bound.')
