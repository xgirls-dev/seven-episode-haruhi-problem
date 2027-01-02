#!/usr/bin/env python3
from pathlib import Path
import argparse,hashlib,sys,subprocess,tempfile,os
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--certificate-root',type=Path,default=p.parent);ap.add_argument('--repo-root',type=Path,default=p.parents[1])
ap.add_argument('--replay',action='store_true');ap.add_argument('--inputs',type=Path,help='Directory holding pinned bank56.tsv, shapes56.bin, profile-index-verified.{bin,tsv}, rank-bitmap256-stream.{bin,tsv}, allowed.tsv, depth3.tsv and r181p1j1-z32.bin.')
a=ap.parse_args();deps=a.certificate_root.resolve();repo=a.repo_root.resolve()
def digest(f):
 h=hashlib.sha256()
 with f.open('rb')as r:
  for b in iter(lambda:r.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
manifest(p);ds=[]
for l in (p/'dependency.tsv').read_text().splitlines()[1:]:
 name,h=l.split();q=deps/name;pin(q/'SHA256SUMS',h);manifest(q);ds.append(q)
preload,prior,bitmap,adj,triple,list_cert=ds
read=lambda f:{tuple(map(int,l.split())) for l in f.read_text().splitlines()[1:]}
expected=read(p/'control-expected.tsv');assert len(expected)==4 and all(t[:5]==(1,1,181,15293570,32)for t in expected)
assert expected<=read(prior/'block-fast.tsv') and expected<=read(prior/'block-oracle.tsv')
with tempfile.TemporaryDirectory()as td:
 d=Path(td);subprocess.run([sys.executable,p/'derive-ready-rank-cache.py',preload,d],check=True)
 for m,pre in [('fast',''),('oracle','oracle-')]:
  name=pre+'rank-adj-multi-cpu-mapped-ready-cache.cpp';assert (d/name).read_bytes()==(p/name).read_bytes()
  recorded={tuple(map(int,l.split()[1:]))for f in p.glob(f'control-{m}[01].log')for l in f.read_text().splitlines()if l.startswith('anchor-block-done ')}
  assert recorded==expected
  stats=[l for f in p.glob(f"control-{m}[01].log")for l in f.read_text().splitlines()if l.startswith("ready-cache hits ")]
  assert len(stats)==2 and all(int(l.split()[2])>0 and int(l.split()[4])>0 for l in stats)
  parent=(p/f'control-{m}-parent.out').read_text();assert 'preloaded identical immutable resource and prefix filters for 2 jobs' in parent
  assert sum(l.startswith('anchor-partition-child ')and l.endswith(' 0')for l in parent.splitlines())==2
 if a.replay:
  assert a.inputs
  b=a.inputs.resolve()
  pins={
   'bank56.tsv':'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac',
   'shapes56.bin':'721e29c23eb92ce3f817c31c2cd7bd3c496841938ce646f5e507312324c0f828',
   'profile-index-verified.bin':'5913ba12efc390422f7667349fcffeac8f57ac601f25ef4b01f64ba9e0473dc9',
   'profile-index-verified.tsv':'df6bbb5270dfb37dabe5069232c681beab9573a5ee8f1290f747cca898f43733',
   'rank-bitmap256-stream.bin':'87a65c4aec1458a38df30d132e7779d825b670c8821450915539c78006ed075e',
   'rank-bitmap256-stream.tsv':'90153c8c2d752bbd09a6f0de396cb30fd1feab0b659a1b1924ed2bf3c319ecc0',
   'allowed.tsv':'5d876ada024f6a229300413c2747dcba6df5213150fb9ee1c01854d67677baa1',
   'depth3.tsv':'b33ca615bfacdd61a3007f8d24047c8396b7555f92975153a829dfad9fac72c8',
   'r181p1j1-z32.bin':'6dde98c567873fb01206b8c817294595fb20f837f9996148fc5229977580b19a'}
  for n,h in pins.items():pin(b/n,h)
  geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_','PREBUILD_','STRAND_','RANK_BITMAP_','PRELOAD_','CACHE_FIRST_BLOCK_LIST','CACHE_READY_RANKS'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  for m,pre in [('fast',''),('oracle','oracle-')]:
   exe=d/m;subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',str(geom.parent),str(p/(pre+'rank-adj-multi-cpu-mapped-ready-cache.cpp')),'-o',str(exe)],check=True)
   rows=[];logs=[]
   for k in range(2):
    f=d/f'{m}{k}.tsv';log=f.with_suffix('.log');out=f.with_suffix('.out');f.write_text(''.join(f'{r[2]}\t{r[4]}\t{r[7]}\t{r[8]}\n' for r in sorted(expected)[k::2]));logs.append(log)
    rows.append(f'1 1 2 0 {f} {log} {out} {b/"allowed.tsv"} {b/"depth3.tsv"}')
   plan=d/f'{m}.plan';plan.write_text('\n'.join(rows)+'\n')
   env=dict(base,ANCHOR='1',ANCHOR_MULTI_FILTER_PLAN=str(plan),ANCHOR_MAX_WORKERS='2',PRELOAD_COMMON_FILTERS='1',CACHE_FIRST_BLOCK_LIST='1',CACHE_READY_RANKS='1',FIRST_BLOCK_LISTS_DIR=str(b),PREBUILD_RANK_TREES='1',SHARED_SHAPES=str(b/'shapes56.bin'),REUSE_VERIFIED_SHAPES='1',ALLOWED_ADJACENCY=str(adj/'adjacency.tsv'),ALLOWED_TRIPLES=str(triple/'chains.tsv'),RANK_BITMAP_FILE=str(b/'rank-bitmap256-stream.bin'),RANK_BITMAP_META=str(b/'rank-bitmap256-stream.tsv'),RANK_BITMAP_PROFILE_META=str(b/'profile-index-verified.tsv'),RANK_BITMAP_PROFILE_INDEX=str(b/'profile-index-verified.bin'))
   env['RANK_CLASS_BITMAP' if m=='fast'else'ORACLE_CLASS_REJECT']='1'
   subprocess.run([str(exe),str(b/'bank56.tsv'),'56','0'],env=env,check=True)
   actual={tuple(map(int,l.split()[1:]))for f in logs for l in f.read_text().splitlines()if l.startswith('anchor-block-done ')}
   assert actual==expected
print('Exact bounded ready-rank cache source change and four paired recorded vectors checked. No original exclusion.')
