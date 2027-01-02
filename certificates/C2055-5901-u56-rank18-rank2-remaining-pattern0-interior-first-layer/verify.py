#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--existing-index',type=Path);ap.add_argument('--existing-meta',type=Path);ap.add_argument('--existing-prefix-dir',type=Path);ap.add_argument('--existing-resource-dir',type=Path);ap.add_argument('--audit-recorded',action='store_true');a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def run(c,**k):subprocess.run(list(map(str,c)),check=True,**k)
manifest(here);ds=[]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);ds.append(d)
parent,res,pref,geomcert,orbits,first_layer,previous,c2050=ds
def read(p):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]]
import csv
cases=list(csv.DictReader((here/'cases.tsv').open(),delimiter='\t'))
assert {(int(r['root']),int(r['position']),int(r['zero']))for r in cases}=={(61,1,48),(71,1,18),(71,2,18),(97,1,21),(97,2,18)}
zeros=[]
for r in cases:
 root,rank,pat,pos,n,nzero=map(int,[r['root'],r['rank'],r['pattern'],r['position'],r['targets'],r['zero']])
 assert pat==0 and n==304
 a0=here/f'r{root}-pos{pos}-fast.tsv';b0=here/f'r{root}-pos{pos}-oracle.tsv';pin(a0,r['sha256']);pin(b0,r['sha256'])
 x=read(a0);assert x==read(b0) and len(x)==n and [t[2]for t in x]==list(range(n)) and all(t[:2]==(root,pat) and 0<=t[-1]<=t[-2]for t in x)
 if not pos:
  targets=[t for t in read(orbits/'targets.tsv')if t[:2]==(root,pat)]
  assert [t[:5]for t in x]==[t[:5]for t in targets]
 else:
  from itertools import permutations
  states=list(permutations(range(7)));start=(5,4,3,2,1,0,6);target=[]
  for j in (3,5):
   for tid,t in enumerate(states):
    if t[:6-j]!=start[j:6]:continue
    stream=start[:6]+t[6-j:6]
    if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):target.append((j,tid))
  assert len(target)==304 and [t[3:5]for t in x]==target
 zz=[t[2]for t in x if t[-1]==0];assert len(zz)==nzero
 zeros.extend((root,pos,z)for z in zz)
assert sorted(zeros)==read(here/'zero-targets.tsv')
if not a.audit_recorded:
 with TemporaryDirectory()as td:
  d=Path(td);geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  cc=os.getenv('CXX','g++')
  if a.existing_bank:bank=a.existing_bank.resolve()
  else:
   bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
  pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
  if a.existing_shapes:shape=a.existing_shapes.resolve()
  else:
   shape=d/'shapes.bin';exe=d/'shape';run([cc,'-O3','-std=c++20','-I',geom.parent,geomcert/'check-paths.cpp','-o',exe])
   base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_','PREBUILD_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
   run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
  pin(shape,'721e29c23eb92ce3f817c31c2cd7bd3c496841938ce646f5e507312324c0f828')
  if a.existing_index:index=a.existing_index.resolve();assert a.existing_meta;meta=a.existing_meta.resolve()
  else:
   index=d/'index.bin';meta=d/'meta.tsv';exe=d/'index';run([cc,'-O3','-std=c++20',here/'index.cpp','-o',exe]);run([exe,bank,index,meta])
  pin(index,'5913ba12efc390422f7667349fcffeac8f57ac601f25ef4b01f64ba9e0473dc9');pin(meta,'df6bbb5270dfb37dabe5069232c681beab9573a5ee8f1290f747cca898f43733')
  if a.existing_prefix_dir:prefixdir=a.existing_prefix_dir.resolve();assert a.existing_resource_dir;resdir=a.existing_resource_dir.resolve()
  else:
   prefixdir=d/'prefix';run([sys.executable,pref/'verify.py','--repo-root',repo,'--certificate-root',deps,'--output',prefixdir]);resdir=prefixdir/'resource'
  exe=d/'oracle';run([cc,'-O3','-std=c++20','-I',geom.parent,here/'oracle.cpp','-o',exe])
  for r in cases:
   root,rank,pat,pos=map(int,[r['root'],r['rank'],r['pattern'],r['position']])
   if pos==2:
    r0=next(t for t in csv.DictReader((res/'tables.tsv').open(),delimiter='\t')if int(t['rank'])==rank and t['kind']=='prefix' and int(t['pattern'])==pat and int(t['position'])==pos)
    h=r0['sha256'];prefix=resdir/f'rank{rank}-p0-pos{pos}-derive-prefix.tsv'
   else:
    r0=next(t for t in csv.DictReader((pref/'tables.tsv').open(),delimiter='\t')if int(t['rank'])==rank and int(t['position'])==pos)
    h=r0['prefix_sha256'];prefix=prefixdir/f'rank{rank}-p0-pos{pos}-derive-prefix.tsv'
   pin(prefix,h)
   for cmd in ([sys.executable,here/'derive.py'],[exe]):
    out=d/'counts.tsv'
    with out.open('w')as o:run([*cmd,parent/'census.txt',orbits/'targets.tsv',meta,index,shape,prefix,root,pat,pos],stdout=o)
    assert out.read_bytes()==(here/f'r{root}-pos{pos}-fast.tsv').read_bytes()
print('1520 exact first-layer counts, 123 zero first-target domains; no original exclusion.')
