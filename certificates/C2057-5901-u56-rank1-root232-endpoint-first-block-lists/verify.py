#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--existing-index',type=Path);ap.add_argument('--existing-meta',type=Path);ap.add_argument('--existing-prefix',type=Path);ap.add_argument('--existing-fast-lists',type=Path);ap.add_argument('--existing-oracle-lists',type=Path);a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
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
parent,res,pref,geomcert,orbits,rank1_orbits,previous=ds
def read(p):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]]
import csv,struct
rows=list(csv.DictReader((here/'lists.tsv').open(),delimiter='\t'));x=read(here/'counts-fast.tsv')
assert x==read(here/'counts-oracle.tsv') and len(rows)==len(x)==52 and sum(int(r['words']) for r in rows)==19604920
assert [t[:5]for t in x]==[t[:5]for t in read(orbits/'targets.tsv')if t[:2]==(232,1)]
rep={t[1]for t in read(rank1_orbits/'targets.tsv')if t[0]==1 and t[1]==t[-1]};assert len(rep)==24 and sum(t[-1]for t in x if t[2]in rep)==9802460
def check_lists(d):
 for r,t in zip(rows,x):
  z,n=int(r['shard']),int(r['words']);assert z==t[2] and n==t[-1]
  f=d/f'r232p1j0-z{z}.bin';pin(f,r['sha256']);assert f.stat().st_size==4*n
  prev=-1
  for v, in struct.iter_unpack('<I',f.read_bytes()):assert prev<v<18150641;prev=v
if a.existing_fast_lists:
 assert a.existing_oracle_lists;check_lists(a.existing_fast_lists.resolve());check_lists(a.existing_oracle_lists.resolve())
else:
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
   out=d/'prefix';run([sys.executable,pref/'verify.py','--repo-root',repo,'--certificate-root',deps,'--output',out]);prefix=out/'rank1-p1-pos0-depth2-dynamic.tsv'
  pin(prefix,'c365864225a79c8a42e391abedf76c00461d252f7106950c67bbc163b9f055f5')
  exe=d/'oracle';run([cc,'-O3','-std=c++20','-I',geom.parent,here/'oracle.cpp','-o',exe])
  for i,cmd in enumerate(([sys.executable,here/'derive.py'],[exe])):
   out=d/'counts.tsv';lists=d/f'lists-{i}';lists.mkdir()
   with out.open('w')as o:run([*cmd,parent/'census.txt',orbits/'targets.tsv',meta,index,shape,prefix,232,1,0,lists],stdout=o)
   assert out.read_bytes()==(here/'counts-fast.tsv').read_bytes();check_lists(lists)
print('52 complete independently generated first-block index lists; 19,604,920 candidate indices. No original exclusion.')
