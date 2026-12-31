#!/usr/bin/env python3
"""Verify a direct A-anchor exclusion in one required B resource band."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys,csv
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__);a.add_argument('--existing-bank',type=Path);a.add_argument('--repo-root',type=Path,default=here.parents[1]);a.add_argument('--continuation',type=Path);a.add_argument('--work-dir',type=Path);a.add_argument('--smoke',action='store_true');a.add_argument('--oracle',action='store_true');a=a.parse_args();repo=a.repo_root.resolve();cont=(a.continuation or repo/'continuation').resolve()
def need(x,m):
 if not x:raise SystemExit(m)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,'hash mismatch: '+str(p))
for line in (here/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();need(Path(n).name==n,'manifest path');pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'census.txt','7f18abb7c6fbd77bcaee305ad12d59eb92a736567973a0d987ff21c500157484');pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e');pin(here/'ledger.tsv','e950d099502db0f6d56d97645438614ba130b559a6c78df98d00200d59da4e26')
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','DIRECT_SPECIAL')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def readrows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='	'))
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'bank-build';build.mkdir();run([sys.executable,'-B',cont/'build-w7d5-55.py',build]);bank=build/'bank55.tsv'
 pin(bank,'b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c');cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast])
 group={'DIRECT_SPECIAL_ANCHOR':'1','ANCHOR':'1','SPECIAL_LO':'7','SPECIAL_HI':'8','SPECIAL_SECOND_LO':'401','SPECIAL_SECOND_HI':'600'};census=d/'census.txt'
 with census.open('wb') as f:run([fast,bank,'55','0'],f,dict(group,CENSUS='1'))
 need(census.read_bytes()==(here/'census.txt').read_bytes(),'direct A census mismatch')
 run([sys.executable,'-B',here/'audit-census.py',bank,census,7,8,401,600])
 meta={int(x[1]):(int(x[2]),int(x[6])) for l in census.read_text().splitlines()[6:] for x in [l.split()]}
 orig={int(x[2]):int(x[6]) for l in (here/'original-census.txt').read_text().splitlines()[6:] for x in [l.split()]}
 need(len(meta)==2 and all(orig[off]==r and 7<=r<=8 for off,r in meta.values()),'original A anchor mismatch')
 rows=readrows(here/'ledger.tsv');need(len(rows)==12 and all(r['depth_6']=='0' for r in rows),'nonzero terminal or count')
 keys={tuple(int(r[x]) for x in ('pattern','position','root','kept_offset')) for r in rows}
 expected={(pat,pos,i,off) for pat in (0,1) for pos in range(3) for i,(off,r) in meta.items()};need(keys==expected and len(keys)==len(rows),'band ledger coverage')
 print('Audited 12 exact A-anchor hypotheses under required B band.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+'.plan');lines=[]
  for pat in (0,1):
   for pos in range(3):
    pre=d/f'{stem}-p{pat}j{pos}';lst=pre.with_suffix('.list');lst.write_text(''.join(f"{i}\n" for i in sorted(meta)));lines.append(f"{pat} {pos} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}")
  plan.write_text('\n'.join(lines)+'\n');e=dict(group,ANCHOR_MAX_WORKERS='1',ANCHOR_LIST_PLAN=str(plan))
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  with (d/(stem+'.tsv')).open('w') as f:run([sys.executable,'-B',here/'audit-run.py',census,plan],output=f)
  need((d/(stem+'.tsv')).read_bytes()==(here/'ledger.tsv').read_bytes(),'independent replay mismatch')
 if meta:replay(fast,'fast')
 if a.oracle and meta:
  src=d/'oracle.cpp';bin=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,src,'-o',bin]);replay(bin,'oracle',True)
 print('C1066 verified: scoped B band excluded, not an original-family or unrestricted bound.',flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'work directory must be empty');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='c1066-') as d:check(Path(d))
