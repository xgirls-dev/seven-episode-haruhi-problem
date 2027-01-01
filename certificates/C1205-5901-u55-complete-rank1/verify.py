#!/usr/bin/env python3
"""Reconstruct the complete zero-profile alternative census and audit its proof cover."""
import argparse,csv,hashlib,os,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args()
repo=a.repo_root.resolve()
def sha(f):
 h=hashlib.sha256()
 with f.open('rb') as x:
  for chunk in iter(lambda:x.read(1048576),b''):h.update(chunk)
 return h.hexdigest()
def pin(f,h):assert sha(f)==h,(f,'hash mismatch')
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
def rows(f):
 with f.open() as x:return list(csv.DictReader(x,delimiter='\t'))
def run(args,**kw):return subprocess.run(list(map(str,args)),check=True,**kw)
def py(script,*args,**kw):return run([sys.executable,'-B',here/script,*args],**kw)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'census.txt','6095197206bd7603a8072b34e27cef10a4dd1c39a76530bf23bf7224b4ba8a1c')
pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e')
with TemporaryDirectory(prefix='rank1-complete-') as td:
 d=Path(td)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank';build.mkdir();run([sys.executable,'-B',repo/'continuation/build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 py('audit-census.py',bank,here/'census.txt')
 with (d/'original-census-audit.txt').open('w') as out:py('audit-original-census.py','55',bank,here/'original-census.txt',stdout=out)
 assert (here/'direct.tsv').read_bytes()==(here/'oracle-replay.tsv').read_bytes()
 py('audit-coverage.py',here/'census.txt',here/'direct.tsv',here/'parent-closures.tsv',here/'dependency-manifest.tsv',repo,here/'original-census.txt',here/'original-frontier-before.tsv',here/'original-closures.tsv')
 if not a.smoke:
  base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  direct=rows(here/'direct.tsv')
  for source,extra in [('check-paths.cpp',{'SPECIAL_LO':'1','SPECIAL_HI':'1'}),('oracle.cpp',{'ZERO_ANCHOR':'1'})]:
   exe=d/Path(source).stem;run([base.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe])
   plan=d/(exe.name+'.plan');lines=[]
   for p in (0,1):
    for j in range(3):
     ids=sorted(int(r['root']) for r in direct if (int(r['pattern']),int(r['position']))==(p,j))
     pre=d/f'{exe.name}-p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f'{p} {j} 0 {lst} {pre.with_suffix(".log")} {pre.with_suffix(".out")}')
   plan.write_text('\n'.join(lines)+'\n')
   run([exe,bank,'55','0'],env=dict(base,ANCHOR='1',ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan),**extra))
   out=d/(exe.name+'.tsv')
   with out.open('w') as f:py('audit-run.py',here/'census.txt',plan,stdout=f)
   assert out.read_bytes()==(here/'direct.tsv').read_bytes()
  for r in rows(here/'dependency-manifest.tsv'):
   path=repo/'certificates'/r['certificate']/'verify.py'
   helptext=run([sys.executable,'-B',path,'--help'],capture_output=True,text=True).stdout
   args=[sys.executable,'-B',path,'--existing-bank',bank,'--repo-root',repo]
   if '--oracle' in helptext:args.append('--oracle')
   run(args)
print('Rank-one alternative coverage verified; six original U55 hypotheses excluded, not the whole U55 family.')
