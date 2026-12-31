#!/usr/bin/env python3
"""Verify multiple direct rank-one bands with a shared immutable bank."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from collections import Counter
import argparse,csv,os,subprocess,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--work-dir',type=Path);p.add_argument('--smoke',action='store_true');p.add_argument('--oracle',action='store_true');a=p.parse_args()
def need(x,m):
 if not x:raise SystemExit(m)
def rows(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
def k(r):return tuple(int(r[x]) for x in ('pattern','position','root','kept_offset'))
def pin(path,h):need(sha256(path.read_bytes()).hexdigest()==h,'hash mismatch '+str(path))
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();need(Path(n).name==n,'manifest path');pin(here/n,h)
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
env={k:v for k,v in os.environ.items() if not (k.startswith(('ANCHOR','ZERO','SPECIAL','DIRECT_','ROOT_','FIRST_','FORK_','THIRD_','COARSE_','CLEAR_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';bd.mkdir();run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',bd]);bank=bd/'bank55.tsv'
 bands=[(int(r['b_lo']),int(r['b_hi'])) for r in rows(here/'bands.tsv')];covered=set()
 for lo,hi in bands:
  need(1<lo<=hi<=863 and not covered.intersection(range(lo,hi+1)),'B interval overlap');covered.update(range(lo,hi+1))
 h=sha256();p=Counter();words=[];n=0
 with bank.open('rb') as f:
  for l in f:
   h.update(l);dd,e,q,r,c,w=l.split();need(int(r)==0,'repeat bank row');key=tuple(map(int,(dd,e,q)));p[key]+=1
   if key==(0,0,0):words.append((n,w.decode()))
   n+=1
 need(n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c','bank hash or count')
 ranks=sorted(p,key=lambda x:(p[x],x));need(len(ranks)==863 and ranks[0]==(0,0,0) and len(words)==1,'rank one mismatch')
 header=['joins 3 8','joins 4 44','joins 5 296','joins 6 2312','bank 6016133','root census 6016133 1'];offset,word=words[0];census='\n'.join(header+[f'root 0 {offset} 0 0 0 1 {word}'])+'\n';need(census==(here/'census.txt').read_text(),'direct census mismatch')
 U,E,Q=55,15,5;mask=(1<<(U+1))-1
 for lo,hi in bands:
  allowed=[(dd,e,q,int(lo<=r<=hi)) for r,(dd,e,q) in enumerate(ranks,1) if r==1 or r>=lo]
  dp=[[[[0,0] for _ in range(Q+1)]for _ in range(E+1)]for _ in range(6)];dp[0][0][0][0]=1
  for n in range(1,6):
   for dd,e,q,flag in allowed:
    for ee in range(e,E+1):
     for qq in range(q,Q+1):
      dp[n][ee][qq][flag]|=(dp[n-1][ee-e][qq-q][0]<<dd)&mask
      dp[n][ee][qq][1]|=(dp[n-1][ee-e][qq-q][1]<<dd)&mask
  need(any(dp[5][E][q][1]>>U&1 for q in range(Q+1)),'resource infeasible direct census unexpectedly nonempty')
 cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast])
 pc=d/'parent-census.txt'
 with pc.open('wb') as f:run([fast,bank,'55','0'],f,{'ANCHOR':'1','SPECIAL_LO':'1','SPECIAL_HI':'1','CENSUS':'1'})
 need(pc.read_bytes()==(here/'parent-census.txt').read_bytes(),'parent ordered census mismatch');run([sys.executable,'-B',here/'audit-parent-census.py',bank,pc,1,1])
 parent={int(x[1]):(int(x[2]),int(x[6])) for l in pc.read_text().splitlines()[6:] for x in [l.split()]};need(len(parent)==374,'parent count')
 before=rows(here/'parent-open-before.tsv');closed=rows(here/'parent-closures.tsv');need(len({k(r) for r in before})==len(before),'duplicate parent')
 need(len({k(r) for r in closed})==len(closed) and {k(r) for r in closed}=={k(r) for r in before if parent[int(r['root'])][1] in covered and parent[int(r['root'])][0]==int(r['kept_offset'])},'parent closure mismatch')
 led=rows(here/'ledger.tsv');need(len(led)==6*len(bands) and all(r['depth_6']=='0' for r in led),'exact vector count/terminal')
 lk=lambda r:(int(r['b_lo']),int(r['b_hi']),*k(r));need({lk(r) for r in led}=={(lo,hi,pat,pos,0,offset) for lo,hi in bands for pat in (0,1) for pos in range(3)},'ledger coverage')
 print(f'Audited {len(bands)} direct A1 bands, {len(led)} exact vectors, {len(closed)} parent alternatives.',flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  folder=d/stem;folder.mkdir();lines=[]
  plans={}
  for lo,hi in bands:
   bdir=folder/f'b{lo}-{hi}';bdir.mkdir();ps=[]
   for pat in (0,1):
    for pos in range(3):
     pre=bdir/f'p{pat}j{pos}';lst=pre.with_suffix('.list');lst.write_text('0\n');l=f"{pat} {pos} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}";ps.append(l);lines.append(f'{lo} {hi} '+l)
   plan=bdir/'plan';plan.write_text('\n'.join(ps)+'\n');plans[lo,hi]=plan
  mixed=folder/'mixed.plan';mixed.write_text('\n'.join(lines)+'\n');e={'ANCHOR':'1','DIRECT_A_LO':'1','DIRECT_A_HI':'1','ANCHOR_MAX_WORKERS':'1','DIRECT_BAND_PLAN':str(mixed)}
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  for lo,hi in bands:
   dest=folder/f'b{lo}-{hi}.tsv'
   with dest.open('w') as f:run([sys.executable,'-B',here/'audit-run.py',here/'census.txt',plans[lo,hi]],f)
   expected=[{k:v for k,v in r.items() if k not in ('b_lo','b_hi')} for r in led if (int(r['b_lo']),int(r['b_hi']))==(lo,hi)]
   need(rows(dest)==expected,'independent vector mismatch')
 replay(fast,'fast')
 if a.oracle:
  src=d/'oracle.cpp';bin=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,src,'-o',bin]);replay(bin,'oracle',True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'nonempty work dir');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='rank1-bands-') as d:check(Path(d))
