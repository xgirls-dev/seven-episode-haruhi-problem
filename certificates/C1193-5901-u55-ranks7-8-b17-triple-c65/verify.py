#!/usr/bin/env python3
"""Audit and replay triple required intervals [7,8], [17,17], [65,65] for both patterns."""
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
geometry=repo/'research/dot/u24-geometry.hpp';pin(geometry,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c');pin(here/'census.txt','bce87fae322f64673e66a132713050574acca566db125bc6fe009c882d5a0d76');pin(here/'ledger.tsv','b6ead210266795eaec740a877860453217abed30782680511422ae2b7713f7cc')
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
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c');cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geometry.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast]);group={'ANCHOR':'1','SPECIAL_LO':'7','SPECIAL_HI':'8','SPECIAL_SECOND_LO':'17','SPECIAL_SECOND_HI':'17','SPECIAL_THIRD_LO':'65','SPECIAL_THIRD_HI':'65'};census=d/'census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'triple census mismatch');indexer=d/'profile-index';run([env.get('CXX','g++'),'-std=c++20','-O2',here/'profile-index.cpp','-o',indexer]);run([indexer,bank,d/'profile-index.bin',d/'profile-index.tsv']);python('audit-indexed.py',bank,census,7,8,17,17,65,65,d/'profile-index.tsv',d/'profile-index.bin')
 if a.oracle:python('audit-census.py',bank,census,7,8,17,17,65,65)
 python('merge-ledger.py',7,8,17,17,65,65,census,d/'audited.tsv',d/'open.tsv',here/'ledger.tsv');need((d/'audited.tsv').read_bytes()==(here/'ledger.tsv').read_bytes(),'ledger mismatch');need(len((d/'open.tsv').read_text().splitlines())==1,'incomplete ledger')
 print('All 13494 exact triple grouped hypotheses audited; required third rank 65 excluded.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for p in range(2):
   for j in range(3):
    pre=d/f'{stem}-p{p}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in range(2249)));lines.append(f"{p} {j} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');e=dict(group,ANCHOR_MAX_WORKERS='2',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  with (d/(stem+'.tsv')).open('w') as f:python('audit-run.py',census,plan,output=f)
  need((d/(stem+'.tsv')).read_bytes()==(here/'ledger.tsv').read_bytes(),stem+' exact replay mismatch')
 replay(fast,'fast')
 if a.oracle:
  oracle_src=d/'oracle.cpp';oracle=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(oracle_src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,oracle_src,'-o',oracle]);replay(oracle,'oracle',True)
 print('C1193 verified: nested triple interval exclusion, not a new global bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1193-') as d:check(Path(d))
