#!/usr/bin/env python3
from pathlib import Path
import argparse,csv,hashlib,os,subprocess,sys,tempfile
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args();repo=a.repo_root.resolve()
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(path,s):assert digest(path)==s,path
def run(args,**kw):subprocess.run(list(map(str,args)),check=True,**kw)
def py(script,*args,**kw):run([sys.executable,'-B',here/script,*args],**kw)
def rows(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,name=l.split();assert Path(name).name==name;pin(here/name,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
expected={6:(20,'dfe695442166bfa91f0f0a79f616945a3780598b1cf6cb715f0629937cd10a0e'),8:(14,'5c5f2e41cfc20fe32e3e6f534e61e0a02822900c2a9944ec8c2a0623493e07d5')}
with tempfile.TemporaryDirectory(prefix='u56-ranks6-8-') as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  b=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',b]);bank=b/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 modes=d/'modes.tsv';py('derive-and-audit.py',bank,modes);assert modes.read_bytes()==(here/'resource-modes.tsv').read_bytes()
 cc=os.getenv('CXX','g++');exe=d/'index';run([cc,'-std=c++20','-O2',here/'profile-index.cpp','-o',exe]);ix=d/'index.bin';meta=d/'meta.tsv';run([exe,bank,ix,meta]);idx=d/'indexed';py('audit-indexed.py',bank,meta,ix,modes,idx)
 # Check the original minimum-anchor census and the exact closure map.
 original=here/'original-census.txt';pin(original,'9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
 profiles=[tuple(map(int,l.split())) for l in meta.read_text().splitlines()]
 ranks={tuple(row[:3]):i+1 for i,row in enumerate(sorted(profiles,key=lambda row:(row[-1],tuple(row[:3]))))}
 assert len(ranks)==994
 original_roots={}
 for line in original.read_text().splitlines()[6:]:
  _,i,k,d0,e0,q0,r0,w=line.split()
  r=ranks[(int(d0),int(e0),int(q0))];assert r==int(r0)
  if r in expected:original_roots[int(i)]=(int(k),r)
 assert original_roots=={0:(15145,8),4:(162678,6)}
 closure=rows(here/'original-closures.tsv')
 keys={(int(x['pattern']),int(x['position']),int(x['root']),int(x['kept_offset']),int(x['rank']))for x in closure}
 assert len(closure)==len(keys)==12 and keys=={(p,j,i,k,r)for p in (0,1)for j in range(3)for i,(k,r)in original_roots.items()}
 for r,(n,h) in expected.items():
  c=here/f'a{r}-census.txt';pin(c,h);assert c.read_bytes()==(idx/f'a{r}-{r}-census.txt').read_bytes()
  assert (here/f'a{r}-fast.tsv').read_bytes()==(here/f'a{r}-oracle.tsv').read_bytes()
  root={int(t[1]):int(t[2]) for line in c.read_text().splitlines()[6:] for t in [line.split()]};assert len(root)==n
  rr=rows(here/f'a{r}-fast.tsv');keys={(int(x['pattern']),int(x['position']),int(x['root']),int(x['kept_offset']))for x in rr}
  assert len(rr)==len(keys)==6*n and keys=={(p,j,i,k) for p in (0,1)for j in range(3)for i,k in root.items()}
  assert all(int(x['depth_1'])==1 and int(x['depth_6'])==0 and all(int(x[f'depth_{i}'])>=0 for i in range(1,7)) for x in rr)
 if not a.smoke:
  base={k:v for k,v in os.environ.items() if not(k.startswith(('ANCHOR','SPECIAL','ZERO','FIRST_','ROOT_','FORK_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','BATCH_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','ADAPTIVE_BLOCK','DIRECT_BAND_PLAN'})}
  for m,src in [('fast','check-paths.cpp'),('oracle','oracle.cpp')]:
   q=d/m;q.mkdir();exe=q/'checker';run([cc,'-std=c++20','-O3','-I',geom.parent,here/src,'-o',exe]);batch=q/'batch.plan'
   with batch.open('w')as f:
    for r,(n,_) in expected.items():
     pre=q/f'a{r}';pre.mkdir();lst=pre/'all.list';lst.write_text(''.join(f'{i}\n' for i in range(n)));plan=pre/'plan';plan.write_text(''.join(f'{p} {j} 0 {lst} {pre}/p{p}j{j}.log {pre}/p{p}j{j}.out\n'for p in (0,1)for j in range(3)));print(r,r,0,0,0,0,n,1,plan,pre/'census.txt',file=f)
   extra={'SPECIAL_VERIFY':'1','COARSE_ANCHOR_TREE':'1'}if m=='oracle'else{}
   run([exe,bank,'56','0'],env=dict(base,ANCHOR='1',ANCHOR_MAX_WORKERS='1',ANCHOR_BATCH_PLAN=str(batch),**extra))
   for r in expected:
    pre=q/f'a{r}';assert (pre/'census.txt').read_bytes()==(here/f'a{r}-census.txt').read_bytes()
    out=pre/'exact.tsv'
    with out.open('w')as f:py('audit-run.py',pre/'census.txt',pre/'plan',stdout=f)
    assert out.read_bytes()==(here/f'a{r}-fast.tsv').read_bytes()
print('Both rank 6 and rank 8 alternate anchor censuses independently verified. All 204 exact terminal vectors zero.')
