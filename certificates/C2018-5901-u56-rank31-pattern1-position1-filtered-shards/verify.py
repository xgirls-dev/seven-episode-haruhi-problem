#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from itertools import combinations,permutations
from functools import lru_cache
import argparse,csv,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--existing-shapes',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--audit-recorded',action='store_true');ap.add_argument('--replay-dependencies',action='store_true');ap.add_argument('--workers',type=int,default=4);args=ap.parse_args();repo=args.repo_root.resolve();dep_root=args.certificate_root.resolve()
def digest(f):
 h=sha256()
 with f.open('rb')as g:
  for b in iter(lambda:g.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def read(f,h=True):return [tuple(map(int,l.split()))for l in f.read_text().splitlines()[int(h):]]
def records(f):return list(csv.DictReader(f.open(),delimiter='\t'))
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
manifest(here)
name,h=(here/'dependency.tsv').read_text().splitlines()[1].split();assert Path(name).name==name;parent=dep_root/name;pin(parent/'SHA256SUMS',h);manifest(parent)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(parent/'census.txt','9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
roots=[(1, 1, 137, 13645888), (1, 1, 170, 14990905)];assert read(here/'closed.tsv')==roots and all(r in read(here/'original-frontier.tsv')for r in roots) and len(read(here/'original-frontier.tsv'))==41
census=[l.split()for l in (parent/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8]
assert len(census)==258 and tuple(map(int,census[137][1:7]))==(137,13645888,10,1,0,31)
deps=[];seen=set();bad=collections.defaultdict(set)
for row in records(parent/'dependencies.tsv'):
 d=dep_root/row['certificate'];pin(d/'SHA256SUMS',row['manifest_sha256']);manifest(d);r=set(read(d/row['resource_file']));w=len(next(iter(r)));assert all(len(t)==w and t==tuple(sorted(t))for t in r);bad[w].update(r)
 if args.replay_dependencies and d not in seen:run([sys.executable,d/'verify.py'],cwd=repo);seen.add(d)
 deps.append(d)
assert len(deps)==150
orderdeps=[]
for row in records(parent/'order-dependencies.tsv'):
 d=dep_root/row['certificate'];pin(d/'SHA256SUMS',row['manifest_sha256']);manifest(d);orderdeps.append(d)
 if args.replay_dependencies:run([sys.executable,d/'verify.py'],cwd=repo)
adjfile=orderdeps[0]/'adjacency.tsv';trifile=orderdeps[1]/'chains.tsv'
adj={t[:2]:t[2:]for t in read(adjfile)};tri={t[:5]:t[5]for t in read(trifile)};assert len(adj)==16530 and len(tri)==4200
dig={x['file']:(x['sha256'],int(x['rows']))for x in records(parent/'resource-digests.tsv')}
def possible(t):
 links=[[adj.get((a,b),(1,1,1))for b in t]for a in t]
 for required in (1,4):
  @lru_cache(None)
  def rec(mask,prev,last,prevj,a,b,c):
   if mask==63:return (a,b,c)==(0,0,0)
   k=mask.bit_count()
   for i in range(6):
    if mask>>i&1 or(k==required and t[i]!=31):continue
    for j,n in enumerate((a,b,c)):
     if n and links[last][i][j] and (prev<0 or tri.get((t[prev],t[last],t[i],prevj,j+3),1)):
      q=[a,b,c];q[j]-=1
      if rec(mask|1<<i,last,i,j+3,*q):return True
   return False
  if any(rec(1<<i,-1,i,0,3,2,0)for i in range(6)if required!=0 or t[i]==31):return True
 return False
# Independent first-target census in literal reversed-anchor identity coordinates.
states=list(permutations(range(7)))
def targets_for(root):
 s=(5,4,3,2,1,0,6)
 if 1==0:
  s=tuple(range(7))
  for c in census[root][7]:
   if c=='A':s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6])
   elif c=='B':s=(s[2],s[3],s[4],s[5],s[1],s[6],s[0])
   elif c=='q':s=s[1:]+s[:1]
   else:
    for _ in range(int(c)):s=s[1:6]+s[:1]+s[6:]
 ans=[]
 for j in (3,4):
  for v,t in enumerate(states):
   if t[:6-j]!=s[j:6]:continue
   stream=s[:6]+t[6-j:6]
   if not any(len(set(stream[k:k+6]))==6 for k in range(1,j)):ans.append((j,v))
 assert len(ans)==52
 return ans
target_map={r[2]:targets_for(r[2])for r in roots}
fast=read(here/'fast.tsv');oracle=read(here/'oracle.tsv');assert fast==oracle and len(fast)==104
for idx,t in enumerate(fast):
 z=idx%52;assert t[:4]==roots[idx//52] and t[4]==z and t[5:7]==target_map[t[2]][z] and t[7]==1 and t[-1]==0 and len(t)==13
assert [[sum(t[7+i]for t in fast if t[2]==r[2])for i in range(6)]for r in roots]==[[52, 40286, 530174, 52631, 3, 0], [52, 291037, 530174, 41877, 1, 0]]
with TemporaryDirectory(prefix='u56-rank31-filtered-root137-')as td:
 d=Path(td);cc=os.getenv('CXX','g++');allowed_path=d/'allowed.tsv';allowed_path.write_bytes(b''.join(x.read_bytes()for x in sorted(here.glob('allowed-*.tsv'))))
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 # Independently recount complete profiles and the particular anchor rank words.
 (d/'rank-scope.tsv').write_text('r0\tr1\n31\t31\n')
 run([cc,'-std=c++20','-O3',parent/'derive.cpp','-o',d/'derive'])
 run([d/'derive',bank,parent/'profile-counts.tsv',d/'rank-scope.tsv',d/'words.tsv','2','18150641'])
 words=(d/'words.tsv').read_text().splitlines()[1:];assert len(words)==2
 assert {(int(x[1]),int(x[2]),int(x[3]),int(x[4]),x[5])for x in (l.split('\t')for l in words)}=={(int(x[2]),int(x[3]),int(x[4]),int(x[5]),x[7])for x in census if x[6]=='31'}
 # Ascending tuple enumeration and independent descending resource-count DP.
 run([sys.executable,parent/'enumerate31.py',parent/'meta.tsv',d/'census.tsv'])
 run([cc,'-std=c++20','-O3',parent/'count.cpp','-o',d/'count'])
 with (d/'counts.tsv').open('w')as f:run([d/'count',parent/'meta.tsv'],stdout=f)
 full=set(read(d/'census.tsv',False));assert len(full)==dict(read(d/'counts.tsv',False))[31]==dig['census.tsv'][1]==192455;pin(d/'census.tsv',dig['census.tsv'][0])
 left={t for t in full if not any(any(x in b for x in combinations(t,w))for w,b in bad.items())}
 assert len(left)==dig['packing-residual.tsv'][1]==57493
 (d/'packing-residual.tsv').write_text(''.join('\t'.join(map(str,t))+'\n'for t in sorted(left)));pin(d/'packing-residual.tsv',dig['packing-residual.tsv'][0])
 run([cc,'-std=c++20','-O3',parent/'order.cpp','-o',d/'order'])
 with (d/'pattern-order.tsv').open('w')as f:run([d/'order',adjfile,trifile,d/'packing-residual.tsv','1'],stdout=f)
 removed={t[:6]for t in read(d/'pattern-order.tsv')if t[-1]==0};assert len(removed)==1668
 for t in removed:assert not possible(t),t
 allowed=left-removed;assert allowed==set(read(allowed_path,False)) and len(allowed)==55825
 print('complete census and dependency union verified; 55825 exact allowed resource tuples',flush=True)
 # Independently enumerate the exact subset-signature domain.
 partial=set()
 for t in allowed:
  for n in range(1,6):
   for sub in combinations(t[1:],n-1):partial.add((t[0],*sub))
 assert len(partial)==302223
 if not args.audit_recorded:
  run([sys.executable,parent/'audit-census.py',parent/'profiles13.tsv',parent/'eligible56.tsv',bank,d/'root-census.txt']);assert (d/'root-census.txt').read_bytes()==(parent/'census.txt').read_bytes()
  run([sys.executable,parent/'audit-resource.py','56','16','4',bank,parent/'census.txt'])
  base={k:v for k,v in os.environ.items()if not(k.startswith(('ANCHOR','ZERO','SPECIAL','ROOT_','FIRST_','FORK_','THIRD_','SHARED_SHAPES','RECOVERY_','COARSE_','BOUNDED_','ALLOWED_'))or k in {'NO_ORIENT','CENSUS','CUT_PLAN','BLOCK_PLAN','FILTER_PARITY','END_EXACT','DIRECT_BAND_PLAN','ADAPTIVE_BLOCK'})}
  for mode,source in [('fast','check-paths.cpp'),('oracle','oracle.cpp')]:
   exe=d/mode;run([cc,'-std=c++20','-O3','-I',geom.parent,parent/source,'-o',exe])
   shape=args.existing_shapes.resolve()if args.existing_shapes else d/'shapes.bin'
   if mode=='fast' and not args.existing_shapes:run([exe,bank,'56','0'],env=dict(base,SHARED_SHAPES_OUTPUT=str(shape)))
   plan=d/(mode+'.plan');parts=[];logs=[]
   for root in (137, 170):
    for i in range(4):
     f=d/f'{mode}{root}-{i}.list';log=d/f'{mode}{root}-{i}.log';out=d/f'{mode}{root}-{i}.out';f.write_text(''.join(f'{root}\t{z}\n'for z in range(i,52,4)));parts.append(f'1 1 1 0 {f} {log} {out}');logs.append(log)
   plan.write_text('\n'.join(parts)+'\n')
   env=dict(base,ANCHOR='1',ANCHOR_PARTITION_PLAN=str(plan),ANCHOR_MAX_WORKERS=str(args.workers),SHARED_SHAPES=str(shape),ALLOWED_RANK_TUPLES=str(allowed_path),ALLOWED_ADJACENCY=str(adjfile),COARSE_ANCHOR_TREE='1',BOUNDED_ANCHOR_TREE='1',RECOVERY_CACHE_BYTES='268435456',BOUNDED_ANCHOR_CACHE='1',BOUNDED_ANCHOR_CACHE_BYTES='268435456')
   run([exe,bank,'56','0'],env=env)
   rows=[]
   for f in logs:
    for l in f.read_text().splitlines():
     assert 'skip' not in l and 'complete path' not in l
     if l.startswith('anchor-shard-done '):rows.append(tuple(map(int,l.split()[1:])))
   assert sorted(rows,key=lambda t:(t[2],t[4]))==fast
print('104/104 independently matched zero-terminal partitions; 2 original anchor hypotheses excluded.')
