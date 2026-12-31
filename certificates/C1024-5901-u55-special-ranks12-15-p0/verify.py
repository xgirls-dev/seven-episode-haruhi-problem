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
pin(here/'census.txt','24b9f7529f1226880c3d6e88500d5c9856a3e850833ded2d9f0a23e4d9c8ffee')
pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e')
pin(here/'p0-direct-ledger.tsv','4aa61dad052a9eeca936d0535fa518d0abdfcc67ed2fe94792e7832d050d7bfe')
deps={'C1020':('C1020-5901-u55-dual-ranks12-15-51-52-p0',51,52,'0daddd16fcebd6e92bb4c3f19d9842674de31884841aa99da584804a5a0cfe62'), 'C1021':('C1021-5901-u55-dual-ranks12-15-53-p0',53,53,'b30026e1f9fefbe04746e5eda7859c01ad081be80a7e01d4e99e798a79e82c06'), 'C1022':('C1022-5901-u55-dual-ranks12-15-17-p0',17,17,'018ae6493348b5e853c063f3719fac9ba166438b74f3679488bceb2073ed053c'), 'C1023':('C1023-5901-u55-dual-ranks12-15-27-p0',27,27,'02107e0cad57c968dcea496d3054ac8c32f2da879706d7d830d9b29f5570d091')}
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
 group={'ANCHOR':'1','SPECIAL_LO':'12','SPECIAL_HI':'15'};census=d/'census.txt';original=d/'original-census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'ordered grouped census mismatch')
 python('audit-census.py',bank,census,12,15)
 with original.open('wb') as f:run([fast,bank,'55','0'],f,{'ANCHOR':'1','CENSUS':'1'})
 need(original.read_bytes()==(here/'original-census.txt').read_bytes(),'ordered original census mismatch')
 reps=sorted(here.glob('reps-*.tsv'));need(len(reps)==12,'representative files')
 pycont('merge-w7d5-anchor-reps.py',census,here/'selected.txt',d/'combined',*reps)
 need(not(d/'combined.missing.txt').read_text(),'representative gaps')
 need(len((d/'combined.reps.tsv').read_text().splitlines())==3367,'representative count')
 need((d/'combined.roots.tsv').read_bytes()==(here/'partition-roots.tsv').read_bytes(),'partition root mismatch')
 python('merge-ledger.py',12,15,census,d/'audited.tsv',d/'open.tsv',here/'direct.tsv',d/'combined.roots.tsv')
 need((d/'audited.tsv').read_bytes()==(here/'p0-direct-ledger.tsv').read_bytes(),'direct ledger mismatch')
 cr=ranks(census);allp0={(0,pos,i,k) for pos in range(3) for i,(k,r) in cr.items()};direct=records(d/'audited.tsv');nested=records(here/'nested-closures.tsv')
 need(len(direct)==326 and len(keys(direct))==326 and all(int(r['depth_6'])==0 for r in direct),'direct rows')
 need(len(nested)==28 and len(keys(nested))==28 and not (keys(nested)&keys(direct)) and keys(nested)|keys(direct)==allp0,'nested or direct coverage gap')
 counts={k:0 for k in deps}
 for r in nested:
  key=r['certificate'];_,lo,hi,_=deps[key];p,pos,i,k=next(iter(keys([r])));offset,rank=cr[i];need(p==0 and offset==k and lo<=rank<=hi,'nested rank mismatch');counts[key]+=1
 need(counts=={'C1020':12,'C1021':9,'C1022':6,'C1023':1},'nested partition counts')
 oc=ranks(original);before=records(here/'original-frontier-before.tsv');after=records(here/'original-closures.tsv');expected={k for k in keys(before) if k[0]==0 and 12<=oc[k[2]][1]<=15 and oc[k[2]][0]==k[3]}
 need(len(before)==182 and len(keys(before))==182 and len(after)==24 and keys(after)==expected and all(r['certificate']==here.name for r in after),'original rank closure mismatch')
 print('Audited 326 exact grouped P0 direct rows, 28 nested exclusions, 3366 representatives; 24 original hypotheses closed.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for j in range(3):
   pre=d/f'{stem}-p0j{j}';lst=pre.with_suffix('.list');lst.write_text(''.join(f"{r['root']}\n" for r in direct if int(r['position'])==j));lines.append(f"0 {j} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');e=dict(group,ANCHOR_MAX_WORKERS='2',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  with (d/(stem+'.tsv')).open('w') as f:python('audit-run.py',census,plan,output=f)
  need((d/(stem+'.tsv')).read_bytes()==(here/'p0-direct-ledger.tsv').read_bytes(),stem+' exact replay mismatch')
 replay(fast,'fast')
 if a.oracle:
  oracle_src=d/'oracle.cpp';oracle=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(oracle_src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,oracle_src,'-o',oracle]);replay(oracle,'oracle',True)
 for name,lo,hi,h in deps.values():
  args=[sys.executable,'-B',certroot/name/'verify.py','--existing-bank',bank,'--repo-root',repo,'--continuation',cont]
  if a.oracle:args.append('--oracle')
  run(args)
 print('C1024 verified: complete grouped special-profile P0 exclusion; not a new global bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1024-') as d:check(Path(d))
