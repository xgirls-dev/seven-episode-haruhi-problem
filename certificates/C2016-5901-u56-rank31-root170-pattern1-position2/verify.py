#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from itertools import permutations
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--audit-recorded',action='store_true');ap.add_argument('--workers',type=int,default=4);a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
def pin(p,want):assert sha256(p.read_bytes()).hexdigest()==want,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def run(c,**kw):subprocess.run(list(map(str,c)),check=True,**kw)
def read(p):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]]
manifest(here);name,h=(here/'dependency.tsv').read_text().splitlines()[1].split();assert Path(name).name==name;dep=deps/name;pin(dep/'SHA256SUMS',h);manifest(dep)
name,h=(dep/'dependency.tsv').read_text().splitlines()[1].split();parent=deps/name;pin(parent/'SHA256SUMS',h);manifest(parent)
for l in (parent/'order-dependencies.tsv').read_text().splitlines()[1:]:
 name,h=l.split();pin(deps/name/'SHA256SUMS',h);manifest(deps/name)
adjfile=deps/'C2004-5901-u56-rank-adjacency-pattern-filter'/'adjacency.tsv'
root=(1,2,170,14990905);assert read(here/'closed.tsv')==[root] and root in read(dep/'original-frontier.tsv')
c=[l.split()for l in (parent/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8];assert tuple(map(int,c[170][1:7]))==(170,14990905,10,1,0,31)
states=list(permutations(range(7)));s=(5,4,3,2,1,0,6);targets=[]
for j in(3,4):
 for v,t in enumerate(states):
  if t[:6-j]!=s[j:6]:continue
  stream=s[:6]+t[6-j:6]
  if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):targets.append((j,v))
fast=read(here/'fast.tsv');assert fast==read(here/'oracle.tsv')and len(fast)==len(targets)==52
for z,t in enumerate(fast):assert t[:4]==root and t[4]==z and t[5:7]==targets[z] and len(t)==13 and t[7]==1 and t[-1]==0
assert [sum(t[7+i]for t in fast)for i in range(6)]==[52,291009,3036966,52599,4,0]
if not a.audit_recorded:
 with TemporaryDirectory()as td:
  d=Path(td);allowed=d/'allowed.tsv';allowed.write_bytes(b''.join(x.read_bytes()for x in sorted(dep.glob('allowed-*.tsv'))));geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  if a.existing_bank:bank=a.existing_bank.resolve()
  else:
   bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
  run([sys.executable,dep/'verify.py','--existing-bank',bank,'--repo-root',repo,'--certificate-root',deps,'--audit-recorded'])
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  for mode,source in [('fast','check-paths.cpp'),('oracle','oracle.cpp')]:
   exe=d/mode;run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent,parent/source,'-o',exe])
   shape=a.existing_shapes.resolve()if a.existing_shapes else d/'shapes.bin'
   if mode=='fast'and not a.existing_shapes:run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
   plan=d/(mode+'.plan');parts=[];logs=[]
   for i in range(8):
    f=d/f'{mode}{i}.list';log=d/f'{mode}{i}.log';out=d/f'{mode}{i}.out';f.write_text(''.join(f'170\t{z}\n'for z in range(i,52,8)));parts.append(f'1 2 1 0 {f} {log} {out}');logs.append(log)
   plan.write_text('\n'.join(parts)+'\n')
   env=dict(base,ANCHOR='1',ANCHOR_PARTITION_PLAN=str(plan),ANCHOR_MAX_WORKERS=str(a.workers),SHARED_SHAPES=str(shape),ALLOWED_RANK_TUPLES=str(allowed),ALLOWED_ADJACENCY=str(adjfile),COARSE_ANCHOR_TREE='1',BOUNDED_ANCHOR_TREE='1',RECOVERY_CACHE_BYTES='268435456',BOUNDED_ANCHOR_CACHE='1',BOUNDED_ANCHOR_CACHE_BYTES='268435456')
   run([exe,bank,'56','0'],env=env)
   rows=[]
   for f in logs:
    for l in f.read_text().splitlines():
     assert 'skip' not in l and 'complete path' not in l
     if l.startswith('anchor-shard-done '):rows.append(tuple(map(int,l.split()[1:])))
   assert sorted(rows,key=lambda t:t[4])==fast
print('52/52 independently matched zero-terminal partitions; original (1,2,170,14990905) excluded.')
