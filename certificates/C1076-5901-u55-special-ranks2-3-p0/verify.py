#!/usr/bin/env python3
"""Verify complete grouped P0 coverage by direct replay and pinned nested certificates."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__)
a.add_argument('--existing-bank',type=Path)
a.add_argument('--repo-root',type=Path,default=here.parents[1]);a.add_argument('--continuation',type=Path)
a.add_argument('--cert-root',type=Path,default=here.parent)
a.add_argument('--work-dir',type=Path);a.add_argument('--smoke',action='store_true',help='audit literal geometry and coverage and pin previously verified dependencies, without new path replay')
a.add_argument('--oracle',action='store_true',help='also replay all direct paths with the independent resource oracle')
a=a.parse_args();repo=a.repo_root.resolve();cont=(a.continuation or repo/'continuation').resolve();certroot=a.cert_root.resolve()
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,'hash mismatch: '+str(p))
def manifest(d):
 for row in (d/'SHA256SUMS').read_text().splitlines():
  h,name=row.split();need(Path(name).name==name,'manifest path');pin(d/name,h)
manifest(here)
geometry=repo/'research/dot/u24-geometry.hpp';pin(geometry,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
for n,h in {'w7d5_anchor_first_geometry.py':'68195a504327df6ba47fd986ccc2120a989cd52c30fa1fed787153ed3f87f5a2','w7d5_54_first_geometry.py':'04b2ae59a49e04284a60a9d31bccea61869c99f33c6adebae62e8d69f6434aa8','merge-w7d5-anchor-reps.py':'be308bbca6a7b3196be5191816c2b5cf20747909dcd74229e3cab36461369a42'}.items():pin(cont/n,h)
pin(here/'census.txt','b81377d5fdabbaf74ed71932460933d28fb245a42baf5cd6562cf15162d8abe8')
pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e')
pin(here/'direct-ledger.tsv','a5830d6ba6a90dfd223fc0fec7d57ae15edad333700c1da6dad269539a817734')
deps={'C1028': ('C1028-5901-u55-dual-ranks2-3-12-17', 12, 17, 'bdf01faaac505965ba81a2dceee145b26c09f2853787bc0be62ff4eba3e78c9e'), 'C1029': ('C1029-5901-u55-dual-ranks2-3-51-53', 51, 53, '9f0e632e9fca74b9a09c30230825a87ed6296be776bd0fe7ff31aa1a8e49a518'), 'C1031': ('C1031-5901-u55-dual-ranks2-3-25-27', 25, 27, '877369c0874d7143fdccb17e58ff7871945366ec0402963766df90c39bf3ba3d')}
for name,lo,hi,h in deps.values():pin(certroot/name/'SHA256SUMS',h);manifest(certroot/name)
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def python(name,*args,output=None):run([sys.executable,'-B',here/name,*args],output)
def pycont(name,*args):run([sys.executable,'-B',cont/name,*args])
def records(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def keys(rs):return {(int(r['pattern']),int(r['position']),int(r['root']),int(r['kept_offset'])) for r in rs}
def ranks(p):return {int(t[1]):(int(t[2]),int(t[6])) for l in p.read_text().splitlines()[6:] for t in [l.split()]}
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank-build';build.mkdir();run([sys.executable,'-B',cont/'build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c')
 cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geometry.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast])
 group={'ANCHOR':'1','SPECIAL_LO':'2','SPECIAL_HI':'3'};census=d/'census.txt';original=d/'original-census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'ordered grouped census mismatch')
 python('audit-census.py',bank,census,2,3)
 with original.open('wb') as f:run([fast,bank,'55','0'],f,{'ANCHOR':'1','CENSUS':'1'})
 need(original.read_bytes()==(here/'original-census.txt').read_bytes(),'ordered original census mismatch')
 reps=sorted(here.glob('reps-*.tsv'));need(len(reps)==17,'representative files')
 pycont('merge-w7d5-anchor-reps.py',census,here/'selected.txt',d/'combined',*reps)
 need(not(d/'combined.missing.txt').read_text(),'representative gaps')
 need(len((d/'combined.reps.tsv').read_text().splitlines())==8057,'representative count')
 need((d/'combined.roots.tsv').read_bytes()==(here/'partition-roots.tsv').read_bytes(),'partition root mismatch')
 python('merge-ledger.py',2,3,census,d/'audited.tsv',d/'open.tsv',here/'direct.tsv',d/'combined.roots.tsv')
 need((d/'audited.tsv').read_bytes()==(here/'direct-ledger.tsv').read_bytes(),'direct ledger mismatch')
 cr=ranks(census);allroots={(pat,pos,i,k) for pat in (0,) for pos in range(3) for i,(k,r) in cr.items()};direct=records(d/'audited.tsv');nested=records(here/'nested-closures.tsv')
 need(len(direct)==511 and len(keys(direct))==511 and all(int(r['depth_6'])==0 for r in direct),'direct rows')
 need(len(nested)==53 and len(keys(nested))==53 and not (keys(nested)&keys(direct)) and keys(nested)|keys(direct)==allroots,'nested or direct coverage gap')
 counts={k:0 for k in deps}
 for r in nested:
  key=r['certificate'].split('-')[0];_,lo,hi,_=deps[key];p,pos,i,k=next(iter(keys([r])));offset,rank=cr[i];need(p in (0,1) and offset==k and lo<=rank<=hi,'nested rank mismatch');counts[key]+=1
 need(counts=={'C1029': 27, 'C1028': 17, 'C1031': 9},'nested partition counts')
 oc=ranks(original);before=records(here/'original-frontier-before.tsv');after=records(here/'original-closures.tsv');expected={k for k in keys(before) if k[0]==0 and 2<=oc[k[2]][1]<=3 and oc[k[2]][0]==k[3]}
 need(len(before)==41 and len(keys(before))==41 and len(after)==6 and keys(after)==expected and all(r['certificate']==here.name for r in after),'original rank closure mismatch')
 pin(cont/'merge-w7d5-anchor-blocks.py','e427c60ecef12154224ed6a6793a067bd64b436c7453a71f360da8cd780ed313')
 run([sys.executable,'-B',cont/'merge-w7d5-anchor-blocks.py',census,'6016133',here/'block-targets.txt',d/'block-audit',here/'block-intervals.tsv'])
 need(not(d/'block-audit.missing.txt').read_text(),'adaptive interval gaps')
 need((d/'block-audit.shards.tsv').read_bytes()==(here/'block-shards.tsv').read_bytes(),'adaptive shard mismatch')
 repfiles=[here/'reps.tsv'] if (here/'reps.tsv').exists() else sorted(here.glob('reps-*.tsv'));need(bool(repfiles),'representative files absent')
 r=repfiles[0].read_text().splitlines()[:1]+[x for f in repfiles for x in f.read_text().splitlines()[1:]];b=(here/'block-shards.tsv').read_text().splitlines();need(r[0]==b[0] and set(b[1:])<=set(r[1:]),'adaptive shards not represented')
 print('Audited 511 exact grouped direct rows, 53 nested exclusions, 8056 representatives; 6 original hypotheses closed.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for pat in (0,):
   for j in range(3):
    pre=d/f'{stem}-p{pat}j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f"{r['root']}\n" for r in direct if int(r['position'])==j and int(r['pattern'])==pat));lines.append(f"{pat} {j} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');e=dict(group,ANCHOR_MAX_WORKERS='2',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  with (d/(stem+'.tsv')).open('w') as f:python('audit-run.py',census,plan,output=f)
  need((d/(stem+'.tsv')).read_bytes()==(here/'direct-ledger.tsv').read_bytes(),stem+' exact replay mismatch')
 replay(fast,'fast')
 if a.oracle:
  oracle_src=d/'oracle.cpp';oracle=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(oracle_src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,oracle_src,'-o',oracle]);replay(oracle,'oracle',True)
 for name,lo,hi,h in deps.values():
  args=[sys.executable,'-B',certroot/name/'verify.py','--existing-bank',bank,'--repo-root',repo,'--continuation',cont]
  if a.oracle:args.append('--oracle')
  run(args)
 print('C1076 verified: complete grouped rank 2–3 exclusion for pattern P0; not a new global bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1076-') as d:check(Path(d))
