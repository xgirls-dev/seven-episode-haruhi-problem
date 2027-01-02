#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--existing-index',type=Path);ap.add_argument('--existing-meta',type=Path);ap.add_argument('--existing-prefix',type=Path);ap.add_argument('--audit-recorded',action='store_true');a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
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
parent,res,pref,geomcert,orbits,first_layer=ds
def read(p):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]]
x=read(here/'counts-fast.tsv');assert x==read(here/'counts-oracle.tsv')
targets=[t for t in read(orbits/'targets.tsv')if t[:2]==(71,1)]
assert len(x)==len(targets)==52 and [r[:5]for r in x]==[t[:5]for t in targets]
zero={r[2]for r in x if r[-1]==0};assert zero=={0,1,5,7,35,37,38,39,43,45,49,51}
assert all(0<=r[-1]<=r[-2]for r in x)
fast=read(here/'recorded-fast-whole.tsv');assert fast and len({t[4]for t in fast})==len(fast)
for t in fast:
 r=x[t[4]];assert t[:4]==(1,0,71,7200372) and t[4:7]==r[2:5] and t[8]==r[-1] and t[-1]==0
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
  if a.existing_prefix:prefix=a.existing_prefix.resolve()
  else:
   out=d/'prefix';run([sys.executable,pref/'verify.py','--repo-root',repo,'--certificate-root',deps,'--output',out]);prefix=out/'rank2-p1-pos0-derive-prefix.tsv'
  pin(prefix,'e707fffee48b20047a739f83faf80b4e58aea609792fb26e6b42cc625f9b1833')
  exe=d/'oracle';run([cc,'-O3','-std=c++20','-I',geom.parent,here/'oracle.cpp','-o',exe])
  for cmd in ([sys.executable,here/'derive.py'],[exe]):
   out=d/'counts.tsv'
   with out.open('w')as o:run([*cmd,parent/'census.txt',orbits/'targets.tsv',meta,index,shape,prefix,71,1],stdout=o)
   assert out.read_bytes()==(here/'counts-fast.tsv').read_bytes()
print('52 exact first-layer counts, twelve zero first-target domains; no original exclusion.')
