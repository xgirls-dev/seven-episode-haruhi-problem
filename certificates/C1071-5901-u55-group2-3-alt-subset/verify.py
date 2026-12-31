#!/usr/bin/env python3
"""Reproduce a scoped selected-row group2–3 alternate exclusion."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--continuation',type=Path);ap.add_argument('--work-dir',type=Path);ap.add_argument('--smoke',action='store_true');ap.add_argument('--oracle',action='store_true');ap.add_argument('--low-memory',action='store_true');a=ap.parse_args();repo=a.repo_root.resolve();cont=(a.continuation or repo/'continuation').resolve()
def need(x,m):
 if not x:raise SystemExit(m)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,'hash mismatch: '+str(p))
for line in (here/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();need(Path(n).name==n,'manifest path');pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
for n,h in {'w7d5_anchor_first_geometry.py':'68195a504327df6ba47fd986ccc2120a989cd52c30fa1fed787153ed3f87f5a2','w7d5_54_first_geometry.py':'04b2ae59a49e04284a60a9d31bccea61869c99f33c6adebae62e8d69f6434aa8','merge-w7d5-anchor-reps.py':'be308bbca6a7b3196be5191816c2b5cf20747909dcd74229e3cab36461369a42'}.items():pin(cont/n,h)
pin(here/'census.txt','b81377d5fdabbaf74ed71932460933d28fb245a42baf5cd6562cf15162d8abe8');pin(here/'roots.tsv','8b275b79865ff3f36d0d577e184445db4522960283036d9126a1585e31032daa')
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def keys(p):
 with p.open() as f:return {tuple(int(r[x]) for x in ('pattern','position','root','kept_offset')) for r in csv.DictReader(f,delimiter='	')}
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank-build';build.mkdir();run([sys.executable,'-B',cont/'build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast]);census=d/'census.txt';group={'ANCHOR':'1','SPECIAL_LO':'2','SPECIAL_HI':'3'}
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'grouped census mismatch');run([sys.executable,'-B',here/'audit-census.py',bank,census,2,3])
 run([sys.executable,'-B',cont/'merge-w7d5-anchor-reps.py',census,here/'selected.txt',d/'combined',here/'reps.tsv'])
 need(not(d/'combined.missing.txt').read_text(),'representative gaps');need(len((d/'combined.reps.tsv').read_text().splitlines())==301,'representative count');need((d/'combined.roots.tsv').read_bytes()==(here/'roots.tsv').read_bytes(),'root vector mismatch')
 wanted={(0, 2, 152, 5073823)};before=keys(here/'group-frontier-before.tsv');need(len(before)==3 and wanted<=before and keys(here/'roots.tsv')==wanted,'group frontier mismatch')
 pin(cont/'merge-w7d5-anchor-blocks.py','e427c60ecef12154224ed6a6793a067bd64b436c7453a71f360da8cd780ed313')
 run([sys.executable,'-B',cont/'merge-w7d5-anchor-blocks.py',census,'6016133',here/'block-targets.txt',d/'block-audit',here/'block-intervals.tsv'])
 need(not(d/'block-audit.missing.txt').read_text(),'adaptive interval gaps')
 need((d/'block-audit.shards.tsv').read_bytes()==(here/'block-shards.tsv').read_bytes(),'adaptive shard mismatch')
 repfiles=[here/'reps.tsv'] if (here/'reps.tsv').exists() else sorted(here.glob('reps-*.tsv'));need(bool(repfiles),'representative files absent')
 r=repfiles[0].read_text().splitlines()[:1]+[x for f in repfiles for x in f.read_text().splitlines()[1:]];b=(here/'block-shards.tsv').read_text().splitlines();need(r[0]==b[0] and set(b[1:])<=set(r[1:]),'adaptive shards not represented')
 print('All 300 exact representatives and 1 grouped alternate vectors audited.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for pat in (0,1):
   for pos in range(3):
    ids=sorted(k[2] for k in wanted if k[:2]==(pat,pos))
    if not ids:continue
    pre=d/f'{stem}-p{pat}j{pos}';lst=pre.with_suffix('.list');lst.write_text(''.join(f"{i}\n" for i in ids));lines.append(f"{pat} {pos} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');pre=d/stem
  e=dict(group,ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  if stem=='coarse-replay':e.update(COARSE_ANCHOR_TREE='1',CLEAR_FIRST_TARGET_CACHE='1')
  run([bin,bank,'55','0'],extra=e)
  with pre.with_suffix('.tsv').open('w') as f:run([sys.executable,'-B',here/'audit-run.py',census,plan],f)
  need(pre.with_suffix('.tsv').read_bytes()==(here/'roots.tsv').read_bytes(),'independent replay mismatch')
 if a.low_memory:
  coarse=d/'coarse';run([*cc,here/'coarse-replay.cpp','-o',coarse]);replay(coarse,'coarse-replay')
 else:replay(fast,'replay')
 if a.oracle:
  oracle_src=d/'oracle.cpp';oracle=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(oracle_src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,oracle_src,'-o',oracle]);replay(oracle,'oracle-replay',True)
 print('C1071 verified: 1 grouped alternate hypotheses excluded, no original closure or new unrestricted bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1071-') as d:check(Path(d))
