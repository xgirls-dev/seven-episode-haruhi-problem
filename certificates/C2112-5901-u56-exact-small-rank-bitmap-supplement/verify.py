#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--repo-root',type=Path,default=p.parents[1]);ap.add_argument('--certificate-root',type=Path,default=p.parent)
for n in ('bank','shapes','index','meta','large-bitmap','small-bitmap'):ap.add_argument('--existing-'+n,type=Path)
a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
def digest(f):
 h=sha256()
 with f.open('rb')as x:
  for z in iter(lambda:x.read(1048576),b''):h.update(z)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
def run(c,**kw):subprocess.run(list(map(str,c)),check=True,**kw)
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
manifest(p)
dep,h=(p/'dependency.tsv').read_text().splitlines()[1].split();parent=deps/dep;pin(parent/'SHA256SUMS',h);manifest(parent)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 d=Path(td);cc=os.getenv('CXX','g++')
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 if a.existing_shapes:shape=a.existing_shapes.resolve()
 else:
  shape=d/'shapes.bin';exe=d/'shape';run([cc,'-O3','-std=c++20','-I',geom.parent,parent/'rank-adj-multi-cpu-strand-dual-gated-mapped.cpp','-o',exe])
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_','PREBUILD_','STRAND_','RANK_BITMAP_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
 pin(shape,'721e29c23eb92ce3f817c31c2cd7bd3c496841938ce646f5e507312324c0f828')
 if a.existing_index:index=a.existing_index.resolve();assert a.existing_meta;meta=a.existing_meta.resolve()
 else:
  index=d/'index.bin';meta=d/'meta.tsv';exe=d/'index';run([cc,'-O3','-std=c++20',parent/'index.cpp','-o',exe]);run([exe,bank,index,meta])
 pin(index,'5913ba12efc390422f7667349fcffeac8f57ac601f25ef4b01f64ba9e0473dc9');pin(meta,'df6bbb5270dfb37dabe5069232c681beab9573a5ee8f1290f747cca898f43733')
 large_meta=parent/'bitmap.tsv'
 if a.existing_large_bitmap:large=a.existing_large_bitmap.resolve()
 else:
  large=d/'large.bin';lm=d/'large.tsv';exe=d/'large';run([cc,'-O3','-std=c++20','-I',geom.parent,parent/'rank-bitmap-bank-stream.cpp','-o',exe]);run([exe,shape,meta,index,large,lm]);assert digest(lm)==digest(large_meta)
 pin(large,'87a65c4aec1458a38df30d132e7779d825b670c8821450915539c78006ed075e');pin(large_meta,'90153c8c2d752bbd09a6f0de396cb30fd1feab0b659a1b1924ed2bf3c319ecc0')
 small_meta=p/'small-bitmap.tsv'
 if a.existing_small_bitmap:small=a.existing_small_bitmap.resolve()
 else:
  small=d/'small.bin';sm=d/'small.tsv';exe=d/'small';run([cc,'-O3','-std=c++20','-I',geom.parent,p/'rank-bitmap-bank-small.cpp','-o',exe]);run([exe,shape,meta,index,small,sm]);assert digest(sm)==digest(small_meta)
 pin(small,'e3ccd7632139bb624226ac26e0af0c504d5ed3295b6150b40e4b57df1ddb83ee');pin(small_meta,'78d59b2398763a4e4e96ba819880f1eed6fb58f73374d65051db98bf8109b78d')
 exe=d/'audit';run([cc,'-O3','-std=c++20','-I',geom.parent,p/'rank-bitmap-bank-small-audit.cpp','-o',exe])
 result=subprocess.check_output([exe,shape,meta,index,small,small_meta]);assert result==(p/'small-bank-audit.log').read_bytes();print(result.decode().strip())
 out=d/'combined.bin';om=d/'combined.tsv';run([sys.executable,p/'compose-bitmap64.py',small,small_meta,large,large_meta,out,om])
 pin(out,'fd04a5b142097fd84b5ff3e2552ea928baee04de9ecfc7d117f416bb2225de9c');pin(om,'e6969885fe6c019eadfd63f12925885304be0b9b44ad8ad1aac77e7022bdb572')
print('Exact supplemental index only; no original exclusion.')
