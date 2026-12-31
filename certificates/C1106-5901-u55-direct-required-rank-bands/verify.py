#!/usr/bin/env python3
"""Verify disjoint direct required-B modes with shared bank and exact resource census."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from collections import Counter,defaultdict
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
pin(here/'original-census.txt','343df7e43d5b66b109c06d746adf545a57b37d3a5399d835f0e09b8ca0688d4e')
env={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','ZERO','SPECIAL','DIRECT_','ROOT_','FIRST_','FORK_','THIRD_','COARSE_','CLEAR_')) or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT'})}
def run(args,output=None,extra=None):return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';bd.mkdir();run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',bd]);bank=bd/'bank55.tsv'
 fields=('a_lo','a_hi','b_lo','b_hi')
 modes={tuple(int(r[x]) for x in fields):int(r['words']) for r in rows(here/'bands.tsv')}
 need(len(modes)==len(rows(here/'bands.tsv')) and all(1<=al<=ah<lo<=hi<=863 for al,ah,lo,hi in modes),'mode bounds/duplicate')
 h=sha256();p=Counter();n=0
 with bank.open('rb') as f:
  for l in f:
   h.update(l);dd,e,q,r,c,w=l.split();need(int(r)==0,'repeat row');p[tuple(map(int,(dd,e,q)))]+=1;n+=1
 need(n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c','bank hash/count')
 ranks=sorted(p,key=lambda x:(p[x],x));need(len(ranks)==863,'profile count')
 rank={k:i+1 for i,k in enumerate(ranks)};awords=defaultdict(list);ac={j for al,ah,_,_ in modes for j in range(al,ah+1)}
 with bank.open() as f:
  for i,l in enumerate(f):
   dd,e,q,r,c,w=l.split();key=tuple(map(int,(dd,e,q)));j=rank[key]
   if j in ac:awords[j].append((i,*key,j,w))
 U,E,Q=55,15,5;mask=(1<<(U+1))-1;meta={};orig={int(x[2]):int(x[6]) for l in (here/'original-census.txt').read_text().splitlines()[6:] for x in [l.split()]}
 for (al,ah,lo,hi),n in modes.items():
  aa=ranks[al-1:ah];need(6*max(x[0] for x in aa)<U or 6*min(x[0] for x in aa)>U,'all-A resource infeasibility')
  allowed=[(dd,e,q,int(lo<=r<=hi)) for r,(dd,e,q) in enumerate(ranks,1) if al<=r<=ah or r>=lo]
  dp=[[[[0,0] for _ in range(Q+1)]for _ in range(E+1)]for _ in range(6)];dp[0][0][0][0]=1
  for z in range(1,6):
   for dd,e,q,flag in allowed:
    for ee in range(e,E+1):
     for qq in range(q,Q+1):
      dp[z][ee][qq][flag]|=(dp[z-1][ee-e][qq-q][0]<<dd)&mask
      dp[z][ee][qq][1]|=(dp[z-1][ee-e][qq-q][1]<<dd)&mask
  eligible={j for j in range(al,ah+1) for dd,e,q in [ranks[j-1]] if any(dp[5][E-e][qq][1]>>(U-dd)&1 for qq in range(Q-q+1))}
  words=sorted(x for j in eligible for x in awords[j]);need(len(words)==n and all(orig[x[0]]==x[4] for x in words),'A original census mismatch')
  header=['joins 3 8','joins 4 44','joins 5 296','joins 6 2312','bank 6016133',f'root census 6016133 {n}'];body=[f'root {i} '+' '.join(map(str,x)) for i,x in enumerate(words)];cp=here/f'a{al}-{ah}-b{lo}-{hi}-census.txt';need(cp.read_text()=='\n'.join(header+body)+'\n','direct ordered census mismatch');meta[(al,ah,lo,hi)]={i:x[0] for i,x in enumerate(words)}
 led=rows(here/'ledger.tsv');lk=lambda r:(*(int(r[x]) for x in fields),*k(r));expected={(*mode,pat,pos,i,off) for mode,mm in meta.items() for pat in (0,1) for pos in range(3) for i,off in mm.items()};need(len(led)==len(expected) and {lk(r) for r in led}==expected and all(r['depth_6']=='0' for r in led),'ledger terminal or coverage')
 print(f'Audited {len(modes)} direct required-B modes, {len(led)} exact vectors.',flush=True)
 if a.smoke:return
 cc=[env.get('CXX','g++'),'-std=c++20','-O3','-I',geom.parent];fast=d/'fast';run([*cc,here/'check-paths.cpp','-o',fast])
 def replay(bin,stem,oracle=False):
  folder=d/stem;folder.mkdir();lines=[];plans={}
  for mode,mm in meta.items():
   al,ah,lo,hi=mode;bdir=folder/f'a{al}-{ah}-b{lo}-{hi}';bdir.mkdir();ps=[]
   for pat in (0,1):
    for pos in range(3):
     pre=bdir/f'p{pat}j{pos}';lst=pre.with_suffix('.list');lst.write_text(''.join(f'{i}\n' for i in sorted(mm)));l=f"{pat} {pos} 0 {lst} {pre.with_suffix('.log')} {pre.with_suffix('.out')}";ps.append(l);lines.append(' '.join(map(str,mode))+' '+l)
   plan=bdir/'plan';plan.write_text('\n'.join(ps)+'\n');plans[mode]=plan
  mixed=folder/'mixed.plan';mixed.write_text('\n'.join(lines)+'\n');e={'ANCHOR':'1','ANCHOR_MAX_WORKERS':'1','DIRECT_BAND_PLAN':str(mixed)}
  if oracle:e['SPECIAL_VERIFY']='1'
  run([bin,bank,'55','0'],extra=e)
  for mode,plan in plans.items():
   al,ah,lo,hi=mode;dest=folder/f'a{al}-{ah}-b{lo}-{hi}.tsv';cp=here/f'a{al}-{ah}-b{lo}-{hi}-census.txt'
   with dest.open('w') as f:run([sys.executable,'-B',here/'audit-run.py',cp,plan],f)
   expected=[{k:v for k,v in r.items() if k not in fields} for r in led if tuple(int(r[x]) for x in fields)==mode];need(rows(dest)==expected,'independent vector mismatch')
 replay(fast,'fast')
 if a.oracle:
  src=d/'oracle.cpp';bin=d/'oracle'
  with (here/'oracle.patch').open('rb') as f:subprocess.run(['patch','-o',str(src),str(here/'check-paths.cpp')],stdin=f,check=True)
  run([*cc,src,'-o',bin]);replay(bin,'oracle',True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),'nonempty work dir');check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix='direct-bands-') as d:check(Path(d))
