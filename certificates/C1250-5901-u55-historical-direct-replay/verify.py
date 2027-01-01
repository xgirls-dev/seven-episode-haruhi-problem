#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,subprocess,sys,csv,os
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--canonical-ledger',type=Path);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def pin(f,h):
 x=sha256()
 with f.open('rb')as stream:
  for b in iter(lambda:stream.read(1048576),b''):x.update(b)
 assert x.hexdigest()==h,(f,'hash mismatch')
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
def run(args,**kw):return subprocess.run(list(map(str,args)),check=True,**kw)
def py(script,*args,**kw):return run([sys.executable,'-B',here/script,*args],**kw)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
canon=a.canonical_ledger or repo/'continuation/w7d5-55-anchor-pairs.tsv'
pin(canon,'9ebd24f7d2af9acdf7553b2b1289b5e380c1ae44253ffb32761e56180552ae5c')
assert canon.read_bytes()==(here/'oracle.tsv').read_bytes()
c=here/'census.txt';pin(c,'343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e')
roots=[x.split()for x in c.read_text().splitlines()[6:]];assert len(roots)==191
rows=list(csv.DictReader((here/'oracle.tsv').open(),delimiter='\t'));keys=set()
for r in rows:
 p,j,root,off=(int(r[k])for k in ('pattern','position','root','kept_offset'))
 assert p in (0,1)and 0<=j<3 and 0<=root<191 and int(roots[root][1])==root and int(roots[root][2])==off
 assert (p,j,root)not in keys;keys.add((p,j,root))
 assert r['depth_1']=='1'and r['depth_6']=='0'and all(int(r[f'depth_{i}'])>=0 for i in range(1,7))
assert len(keys)==len(rows)==927
with TemporaryDirectory(prefix='u55-historical-direct-')as td:
 d=Path(td)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';b.mkdir();run([sys.executable,'-B',repo/'continuation/build-w7d5-55.py',b]);bank=b/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 with (d/'census-audit.txt').open('w')as out:py('audit-original-census.py',55,bank,c,stdout=out)
 if not a.smoke:
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','DIRECT_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','ADAPTIVE_BLOCK','RANK_ORDER','ORDINARY_VERIFY'})}
  exe=d/'oracle';run([base.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/'oracle.cpp','-o',exe])
  plan=d/'plan';lines=[]
  for p in (0,1):
   for j in range(3):
    ids=sorted(r for a,b,r in keys if (a,b)==(p,j))
    pre=d/f'p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n'for i in ids));lines.append(f'{p} {j} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
  plan.write_text('\n'.join(lines)+'\n')
  run([exe,bank,55,0],env=dict(base,ANCHOR='1',ORDINARY_VERIFY='1',COARSE_ANCHOR_TREE='1',ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan)))
  with (d/'replay.tsv').open('w')as f:py('audit-run.py',c,plan,stdout=f)
  assert (d/'replay.tsv').read_bytes()==(here/'oracle.tsv').read_bytes()
print('All 927 historical direct U55 vectors match the original direct ledger; no new original closure.')
