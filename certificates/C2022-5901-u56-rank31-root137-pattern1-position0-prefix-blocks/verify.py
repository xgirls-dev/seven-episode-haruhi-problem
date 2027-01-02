#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from itertools import permutations
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-tables',type=Path);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--audit-recorded',action='store_true');ap.add_argument('--workers',type=int,default=4);a=ap.parse_args();repo=a.repo_root.resolve();deps=a.certificate_root.resolve()
def pin(p,want):assert sha256(p.read_bytes()).hexdigest()==want,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def run(c,**kw):subprocess.run(list(map(str,c)),check=True,**kw)
def read(p):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]]
manifest(here)
dep,prefix,parent=[deps/name for name,h in (l.split() for l in (here/'dependency.tsv').read_text().splitlines()[1:])]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 name,h=l.split();assert Path(name).name==name;pin(deps/name/'SHA256SUMS',h);manifest(deps/name)
for l in (parent/'order-dependencies.tsv').read_text().splitlines()[1:]:
 name,h=l.split();pin(deps/name/'SHA256SUMS',h);manifest(deps/name)
adjfile=deps/'C2004-5901-u56-rank-adjacency-pattern-filter'/'adjacency.tsv'
trifile=deps/'C2010-5901-u56-directed-three-block-seams'/'chains.tsv'
root=(1,0,137,13645888);assert read(here/'closed.tsv')==[root] and root in read(dep/'original-frontier.tsv')
c=[l.split()for l in (parent/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8];assert tuple(map(int,c[137][1:7]))==(137,13645888,10,1,0,31)
states=list(permutations(range(7)));s=tuple(range(7))
for c0 in c[137][7]:
 if c0=='A':s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6])
 elif c0=='B':s=(s[2],s[3],s[4],s[5],s[1],s[6],s[0])
 elif c0=='q':s=s[1:]+s[:1]
 else:
  for _ in range(int(c0)):s=s[1:6]+s[:1]+s[6:]
targets=[]
for j in(3,4):
 for v0,t in enumerate(states):
  if t[:6-j]!=s[j:6]:continue
  stream=s[:6]+t[6-j:6]
  if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):targets.append((j,v0))
whole=read(here/'whole-fast.tsv');blocks=read(here/'block-fast.tsv')
assert whole==read(here/'whole-oracle.tsv') and blocks==read(here/'block-oracle.tsv')
assert len(targets)==52 and len(whole)==48 and len(blocks)==128
deep={14,30,34,36};N=18150641
assert {t[4]for t in whole}==set(range(52))-deep
for t in whole:assert t[:4]==root and t[5:7]==targets[t[4]] and len(t)==13 and t[7]==1 and t[-1]==0
for z in deep:
 rows=[t for t in blocks if t[4]==z]
 assert len(rows)==32
 assert [t[7:9]for t in rows]==[(N*k//32,N*(k+1)//32)for k in range(32)]
 for t in rows:assert t[:4]==root and t[5:7]==targets[z] and len(t)==15 and t[9]==1 and t[-1]==0
assert all(t[4]in deep for t in blocks)
prefix_sha='db8a61c5cb1052028850310b6e3b40c86dfb731fa6c1803604926ef5d1a9a4c3'
if a.existing_tables:
 for suffix in ('','-oracle'):
  f=a.existing_tables.resolve()/f'rank31-p1-pos0{suffix}.tsv';pin(f,prefix_sha);assert sum(1 for _ in f.open())==1258324
if not a.audit_recorded:
 with TemporaryDirectory()as td:
  d=Path(td);allowed=d/'allowed.tsv';allowed.write_bytes(b''.join(x.read_bytes()for x in sorted(dep.glob('allowed-*.tsv'))));geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  if a.existing_bank:bank=a.existing_bank.resolve()
  else:
   bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
  run([sys.executable,dep/'verify.py','--existing-bank',bank,'--repo-root',repo,'--certificate-root',deps,'--audit-recorded'])
  cc=os.getenv('CXX','g++')
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  for mode,source,derivation in [('fast','check-paths.cpp','derive'),('oracle','oracle.cpp','oracle')]:
   exe=d/mode;run([cc,'-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe])
   pe=d/('prefix-'+mode);pf=d/(mode+'.prefix');run([cc,'-std=c++20','-O3',prefix/(derivation+'.cpp'),'-o',pe])
   with pf.open('w')as f:run([pe,adjfile,trifile,allowed,'1','0','3'],stdout=f)
   pin(pf,prefix_sha);assert sum(1 for _ in pf.open())==1258324
   shape=a.existing_shapes.resolve()if a.existing_shapes else d/'shapes.bin'
   if mode=='fast'and not a.existing_shapes:run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
   plan=d/(mode+'.plan');parts=[];logs=[]
   for kind,data in [(1,whole),(2,blocks)]:
    for i in range(4):
     f=d/f'{mode}{kind}-{i}.list';log=d/f'{mode}{kind}-{i}.log';out=d/f'{mode}{kind}-{i}.out';f.write_text(''.join('	'.join(map(str,[137,t[4]]+list(t[7:9]if kind==2 else [])))+'\n'for t in data[i::4]));parts.append(f'1 0 {kind} 0 {f} {log} {out}');logs.append(log)
   plan.write_text('\n'.join(parts)+'\n')
   env=dict(base,ANCHOR='1',ANCHOR_PARTITION_PLAN=str(plan),ANCHOR_MAX_WORKERS=str(a.workers),SHARED_SHAPES=str(shape),ALLOWED_RANK_TUPLES=str(allowed),ALLOWED_ADJACENCY=str(adjfile),ALLOWED_TRIPLES=str(trifile),ORDERED_PREFIXES=str(pf),COARSE_ANCHOR_TREE='1',BOUNDED_ANCHOR_TREE='1',RECOVERY_CACHE_BYTES='268435456',BOUNDED_ANCHOR_CACHE='1',BOUNDED_ANCHOR_CACHE_BYTES='268435456')
   run([exe,bank,'56','0'],env=env)
   wr=[];br=[]
   for f in logs:
    for l in f.read_text().splitlines():
     assert 'skip' not in l and 'complete path' not in l
     if l.startswith('anchor-shard-done '):wr.append(tuple(map(int,l.split()[1:])))
     if l.startswith('anchor-block-done '):br.append(tuple(map(int,l.split()[1:])))
   assert sorted(wr)==whole and sorted(br)==blocks
print('52/52 first targets covered: 48 paired whole shards and 128 paired gap-free block intervals; original rank-31 root137 P1 pos0 excluded.')
