#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=p.parents[1]);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--existing-index',type=Path);ap.add_argument('--existing-meta',type=Path);ap.add_argument('--existing-bitmap',type=Path);a=ap.parse_args();repo=a.repo_root.resolve()
def digest(f):
 h=sha256()
 with f.open('rb')as x:
  for z in iter(lambda:x.read(1048576),b''):h.update(z)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
def run(c,**kw):subprocess.run(list(map(str,c)),check=True,**kw)
for l in (p/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(p/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 d=Path(td);cc=os.getenv('CXX','g++')
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 if a.existing_shapes:shape=a.existing_shapes.resolve()
 else:
  shape=d/'shapes.bin';exe=d/'shape';run([cc,'-O3','-std=c++20','-I',geom.parent,p/'rank-adj-multi-cpu-strand-dual-gated-mapped.cpp','-o',exe])
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_','PREBUILD_','STRAND_','RANK_BITMAP_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
 pin(shape,'721e29c23eb92ce3f817c31c2cd7bd3c496841938ce646f5e507312324c0f828')
 if a.existing_index:index=a.existing_index.resolve();assert a.existing_meta;meta=a.existing_meta.resolve()
 else:
  index=d/'index.bin';meta=d/'meta.tsv';exe=d/'index';run([cc,'-O3','-std=c++20',p/'index.cpp','-o',exe]);run([exe,bank,index,meta])
 pin(index,'5913ba12efc390422f7667349fcffeac8f57ac601f25ef4b01f64ba9e0473dc9');pin(meta,'df6bbb5270dfb37dabe5069232c681beab9573a5ee8f1290f747cca898f43733')
 if a.existing_bitmap:bitmap=a.existing_bitmap.resolve();bm=p/'bitmap.tsv'
 else:
  bitmap=d/'bitmap.bin';bm=d/'bitmap.tsv';exe=d/'build';run([cc,'-O3','-std=c++20','-I',geom.parent,p/'rank-bitmap-bank-stream.cpp','-o',exe]);run([exe,shape,meta,index,bitmap,bm])
 h1,h2=[l.split()[0]for l in (p/'bitmap-sha256.txt').read_text().splitlines()];pin(bitmap,h1);pin(bm,h2)
 exe=d/'audit';run([cc,'-O3','-std=c++20','-I',geom.parent,p/'rank-bitmap-bank-audit.cpp','-o',exe])
 result=subprocess.check_output([exe,shape,meta,index,bitmap,bm]);assert result==(p/'rank-bitmap-bank-audit.log').read_bytes();print(result.decode().strip())
print('Exact acceleration only; no original exclusion.')

assert (p/'control-fast.tsv').read_bytes()==(p/'control-oracle.tsv').read_bytes()==(p/'control-reference.tsv').read_bytes()
print('Two recorded exact geometry control vectors agree.')
