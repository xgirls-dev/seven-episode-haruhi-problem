#!/usr/bin/env python3
"""Audit and replay two exact original P0 anchors of rank 65."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--continuation',type=Path);ap.add_argument('--work-dir',type=Path);ap.add_argument('--smoke',action='store_true');a=ap.parse_args();repo=a.repo_root.resolve();cont=(a.continuation or repo/'continuation').resolve()
def need(x,m):
 if not x:raise SystemExit(m)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,'hash mismatch: '+str(p))
for line in (here/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();need(Path(n).name==n,'manifest path');pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
for n,h in {'w7d5_anchor_first_geometry.py':'68195a504327df6ba47fd986ccc2120a989cd52c30fa1fed787153ed3f87f5a2','w7d5_54_first_geometry.py':'04b2ae59a49e04284a60a9d31bccea61869c99f33c6adebae62e8d69f6434aa8','merge-w7d5-anchor-reps.py':'be308bbca6a7b3196be5191816c2b5cf20747909dcd74229e3cab36461369a42'}.items():pin(cont/n,h)
pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e');pin(here/'roots.tsv','a223319c764d5cade1b5bdee48d3dd296fd5532688d06f74f51e81f8f17170b7')
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def records(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def keys(rs):return {(int(r['pattern']),int(r['position']),int(r['root']),int(r['kept_offset'])) for r in rs}
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank-build';build.mkdir();run([sys.executable,'-B',cont/'build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c');fast=d/'fast';run([env.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,here/'check-paths.cpp','-o',fast]);census=d/'census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,{'ANCHOR':'1','CENSUS':'1'})
 need(census.read_bytes()==(here/'original-census.txt').read_bytes(),'original census mismatch');row=census.read_text().splitlines()[6+42].split();need(row[:3]==['root','42','2045582'] and row[6]=='65','root rank mismatch')
 run([sys.executable,'-B',cont/'merge-w7d5-anchor-reps.py',census,here/'selected.txt',d/'combined',here/'reps.tsv']);need(not(d/'combined.missing.txt').read_text(),'representative gaps');need(len((d/'combined.reps.tsv').read_text().splitlines())==559,'representative count');need((d/'combined.roots.tsv').read_bytes()==(here/'roots.tsv').read_bytes(),'root vector mismatch')
 wanted={(0,0,42,2045582),(0,1,42,2045582)};before=records(here/'original-frontier-before.tsv');after=records(here/'original-closures.tsv');need(len(before)==65 and len(keys(before))==65 and len(after)==2 and keys(after)==wanted and wanted<=keys(before) and all(r['certificate']==here.name for r in after),'original frontier mismatch');need(keys(records(here/'roots.tsv'))==wanted,'wrong coverage')
 print('All 558 exact first-target representatives and both original vectors audited.',flush=True)
 if a.smoke:return
 plan=d/'fast.plan';lines=[]
 for j in (0,1):
  pre=d/f'p0j{j}';lst=pre.with_suffix('.list');lst.write_text('42\n');lines.append(f"0 {j} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
 plan.write_text('\n'.join(lines)+'\n');run([fast,bank,'55','0'],extra={'ANCHOR':'1','ANCHOR_MAX_WORKERS':'2','ANCHOR_LIST_PLAN':str(plan)})
 with (d/'fast.tsv').open('w') as f:run([sys.executable,'-B',here/'audit-run.py',census,plan],output=f)
 need((d/'fast.tsv').read_bytes()==(here/'roots.tsv').read_bytes(),'independent replay mismatch');print('C1040 verified: two original P0 anchors excluded, not a new unrestricted bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1040-') as d:check(Path(d))
