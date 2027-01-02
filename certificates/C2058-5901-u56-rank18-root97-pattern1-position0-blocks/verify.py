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
dep,parent,prefix,first_layer,list_cert=[deps/name for name,h in (l.split() for l in (here/'dependency.tsv').read_text().splitlines()[1:])]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 name,h=l.split();pin(deps/name/'SHA256SUMS',h);manifest(deps/name)
for l in (parent/'order-dependencies.tsv').read_text().splitlines()[1:]:
 name,h=l.split();pin(deps/name/'SHA256SUMS',h);manifest(deps/name)
adjfile=deps/'C2004-5901-u56-rank-adjacency-pattern-filter'/'adjacency.tsv';trifile=deps/'C2010-5901-u56-directed-three-block-seams'/'chains.tsv'
root,=read(here/'closed.tsv');assert root[0]==1 and root[1] in (0,1);pos=root[1]
rank={61:18,97:18,71:2}[root[2]]
c=[l.split()for l in (parent/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8]
assert (int(c[root[2]][2]),int(c[root[2]][6]))==(root[3],rank)
states=list(permutations(range(7)));s=(5,4,3,2,1,0,6)if pos else tuple(range(7))
if not pos:
 for c0 in c[root[2]][7]:
  if c0=='A':s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6])
  elif c0=='B':s=(s[2],s[3],s[4],s[5],s[1],s[6],s[0])
  elif c0=='q':s=s[1:]+s[:1]
  else:
   for _ in range(int(c0)):s=s[1:6]+s[:1]+s[6:]
targets=[]
for j in (3,4):
 for v,t in enumerate(states):
  if t[:6-j]!=s[j:6]:continue
  stream=s[:6]+t[6-j:6]
  if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):targets.append((j,v))
whole=read(here/'whole-fast.tsv');fast_blocks=read(here/'block-fast.tsv');oracle_blocks=read(here/'block-oracle.tsv');blocks=fast_blocks+oracle_blocks
first=read(first_layer/'counts-fast.tsv');assert first==read(first_layer/'counts-oracle.tsv') and len(first)==52 and all(t[:2]==(root[2],1) for t in first) and [t[3:5]for t in first]==targets
zero={t[2]for t in first if t[-1]==0};assert zero=={t[0]for t in read(here/'zero-targets.tsv')}
assert all(t[4] not in zero for t in whole+blocks)
assert whole==read(here/'whole-oracle.tsv')
assert len(targets)==52
deep=set(range(52))-zero-{t[4] for t in whole};N=18150641
assert len(whole)==52-len(deep)-len(zero)
for t in whole:assert t[:4]==root and t[5:7]==targets[t[4]] and len(t)==13 and t[7]==1 and t[-1]==0
assert deep=={2} and len(fast_blocks)==32 and len(oracle_blocks)==47
for bs in (fast_blocks,oracle_blocks):
 for z in deep:
  rows=[t for t in bs if t[4]==z];assert rows
  assert rows[0][7]==0 and rows[-1][8]==N and all(0<=t[7]<t[8]<=N for t in rows)
  assert all(x[8]==y[7]for x,y in zip(rows,rows[1:]))
  for t in rows:assert t[:4]==root and t[5:7]==targets[t[4]] and len(t)==15 and t[9]==1 and t[-1]==0
  ref=next(t for t in read(first_layer/'recorded-fast-whole.tsv')if t[4]==z)
  assert (1,*[sum(t[k]for t in rows)for k in range(10,15)])==ref[7:]
 assert all(t[4]in deep for t in bs)
# The independent oracle partition replaces exactly one capped base interval
# by sixteen exact subintervals; compare each base's full visit-count vector.
for t in fast_blocks:
 rows=[r for r in oracle_blocks if t[7]<=r[7]<t[8]]
 assert rows and rows[0][7]==t[7] and rows[-1][8]==t[8]
 assert all(x[8]==y[7]for x,y in zip(rows,rows[1:]))
 assert (1,*[sum(r[k]for r in rows)for k in range(10,15)])==t[9:]
if not a.audit_recorded:
 with TemporaryDirectory()as td:
  d=Path(td);geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
  if a.existing_bank:bank=a.existing_bank.resolve()
  else:
   bd=d/'bank';run([sys.executable,repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
  pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
  resource=d/'prefix';run([sys.executable,prefix/'verify.py','--repo-root',repo,'--certificate-root',deps,'--output',resource])
  allowed=resource/'resource'/f'rank{rank}-p1-pos{pos}-allowed.tsv'
  cc=os.getenv('CXX','g++')
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_','ORDERED_','REUSE_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  for mode,source,derivation in [('fast','check-paths.cpp','derive'),('oracle','oracle.cpp','oracle')]:
   exe=d/mode;run([cc,'-std=c++20','-O3','-I',geom.parent,here/source,'-o',exe])
   pf=resource/f'rank{rank}-p1-pos{pos}-{derivation}-prefix.tsv'
   shape=a.existing_shapes.resolve()if a.existing_shapes else d/'shapes.bin'
   if mode=='fast'and not a.existing_shapes:run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
   plan=d/(mode+'.plan');parts=[];logs=[]
   blocks=fast_blocks if mode=='fast' else oracle_blocks
   for kind,data in [(1,whole),(2,blocks)]:
    for i in range(4):
     rows=data[i::4]
     if not rows:continue
     f=d/f'{mode}{kind}-{i}.list';log=d/f'{mode}{kind}-{i}.log';out=d/f'{mode}{kind}-{i}.out';f.write_text(''.join('\t'.join(map(str,[root[2],t[4]]+list(t[7:9]if kind==2 else [])))+'\n'for t in rows));parts.append(f'1 {pos} {kind} 0 {f} {log} {out}');logs.append(log)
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
print('52/52 first-target domains covered by exact first-layer zeros and independent geometric partitions; original anchor excluded.',root)
