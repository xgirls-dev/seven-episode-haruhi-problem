#!/usr/bin/env python3
"""Audit and replay dual required intervals [7,8] and [17,17] for both patterns."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__);a.add_argument('--existing-bank',type=Path);a.add_argument('--repo-root',type=Path,default=here.parents[1]);a.add_argument('--continuation',type=Path);a.add_argument('--work-dir',type=Path);a.add_argument('--smoke',action='store_true');a.add_argument('--oracle',action='store_true');a=a.parse_args();repo=a.repo_root.resolve();cont=(a.continuation or repo/'continuation').resolve()
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,'hash mismatch: '+str(p))
for row in (here/'SHA256SUMS').read_text().splitlines():
 h,name=row.split();need(Path(name).name==name,'manifest path');pin(here/name,h)
geometry=repo/'research/dot/u24-geometry.hpp';pin(geometry,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c');pin(here/'census.txt','4072420b817008305a4ff978b8b4dc918dd2b16e7c09ca4bc91c8d02a1aeb0b8');pin(here/'ledger.tsv','91fd97a3f9fdc365fa9016482f04c19e4eb8878d3056c2d2b51c8649c66fbb16')
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def python(name,*args,output=None):run([sys.executable,'-B',here/name,*args],output)
def records(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def keys(rs):return {(int(r['pattern']),int(r['position']),int(r['root']),int(r['kept_offset'])) for r in rs}
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank-build';build.mkdir();run([sys.executable,'-B',cont/'build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c');cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geometry.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast]);group={'ANCHOR':'1','SPECIAL_LO':'7','SPECIAL_HI':'8','SPECIAL_SECOND_LO':'17','SPECIAL_SECOND_HI':'17'};census=d/'census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'dual census mismatch');indexer=d/'profile-index';run([env.get('CXX','g++'),'-std=c++20','-O2',here/'profile-index.cpp','-o',indexer]);run([indexer,bank,d/'profile-index.bin',d/'profile-index.tsv']);python('audit-indexed.py',bank,census,7,8,17,17,d/'profile-index.tsv',d/'profile-index.bin')
 if a.oracle:python('audit-census.py',bank,census,7,8,17,17)
 python('audit-combined-coverage.py',census,here/'ledger.tsv',here/'nested-coverage.tsv',here/'nested-manifest.tsv',repo,'ranks7-8',17)
 print('All 15354 disjoint combined hypotheses audited; B17 excluded.',flush=True)
 python('audit-partition-evidence.py',census,here/'ledger.tsv',here/'partition-fast.tsv',here/'partition-oracle.tsv')
 if a.smoke:return
 for row in records(here/'nested-manifest.tsv'):
  args=[sys.executable,'-B',repo/'certificates'/row['certificate']/'verify.py','--existing-bank',bank,'--repo-root',repo]
  if a.oracle:args.append('--oracle')
  run(args)
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for p in range(2):
   for j in range(3):
    ids=sorted(int(r['root']) for r in records(here/'ledger.tsv') if int(r['pattern'])==p and int(r['position'])==j)
    if not ids:continue
    pre=d/f'{stem}-p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in ids));lines.append(f"{p} {j} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');e=dict(group,ANCHOR_MAX_WORKERS='2',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  with (d/(stem+'.tsv')).open('w') as f:python('audit-run.py',census,plan,output=f)
  need((d/(stem+'.tsv')).read_bytes()==(here/'ledger.tsv').read_bytes(),stem+' exact replay mismatch')
 if records(here/'ledger.tsv'):replay(fast,'fast')
 if a.oracle:
  oracle_src=d/'oracle.cpp';oracle=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(oracle_src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,oracle_src,'-o',oracle]);
  if records(here/'ledger.tsv'):replay(oracle,'oracle',True)
 print('C1195 verified: nested dual interval exclusion, not a new global bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1195-') as d:check(Path(d))
