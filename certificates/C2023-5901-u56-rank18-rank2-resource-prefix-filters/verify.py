#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from functools import lru_cache
from tempfile import TemporaryDirectory
import csv,collections,subprocess,sys,os,argparse
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--output',type=Path);ap.add_argument('--existing-tables',type=Path);ap.add_argument('--rank',type=int,choices=[18,2]);a=ap.parse_args();deps=a.certificate_root.resolve()
def digest(f):
 h=sha256()
 with f.open('rb')as g:
  for b in iter(lambda:g.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(f,h):assert digest(f)==h,f
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def read(f,h=True):return {tuple(map(int,l.split()))for l in f.read_text().splitlines()[int(h):]}
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
manifest(here)
base=[]
for l in (here/'base.tsv').read_text().splitlines()[1:]:
 name,h=l.split();assert Path(name).name==name;d=deps/name;pin(d/'SHA256SUMS',h);manifest(d);base.append(d)
parent,adjcert,tricert=base
meta=parent/'meta.tsv';adjfile=adjcert/'adjacency.tsv';trifile=tricert/'chains.tsv'
adj={t[:2]:t[2:]for t in read(adjfile)};tri={t[:5]:t[5]for t in read(trifile)}
def possible(t,pat,pos):
 links=[[adj.get((a,b),(1,1,1))for b in t]for a in t]
 budget=(4,0,1)if pat==0 else(3,2,0)
 for required in (pos,5-pos):
  @lru_cache(None)
  def rec(mask,prev,last,prevj,a,b,c):
   if mask==63:return (a,b,c)==(0,0,0)
   k=mask.bit_count()
   for i in range(6):
    if mask>>i&1 or(k==required and t[i]!=t[0]):continue
    for j,n in enumerate((a,b,c)):
     if n and links[last][i][j] and (prev<0 or tri.get((t[prev],t[last],t[i],prevj,j+3),1)):
      q=[a,b,c];q[j]-=1
      if rec(mask|1<<i,last,i,j+3,*q):return True
   return False
  if any(rec(1<<i,-1,i,0,*budget)for i in range(6)if required!=0 or t[i]==t[0]):return True
 return False
rows={(int(r['rank']),r['kind'],int(r['pattern']),int(r['position'])):(int(r['rows']),r['sha256'])for r in csv.DictReader((here/'tables.tsv').open(),delimiter='\t')}
def check(f,key):
 n,h=rows[key];pin(f,h);assert sum(1 for _ in f.open())==n
def emit(f,ts):f.write_text(''.join('\t'.join(map(str,t))+'\n'for t in sorted(ts)))
with TemporaryDirectory()as td:
 d=a.output.resolve()if a.output else Path(td);d.mkdir(parents=True,exist_ok=True);cc=os.getenv('CXX','g++')
 run([cc,'-O3','-std=c++20',parent/'count.cpp','-o',d/'count'])
 run([cc,'-O3','-std=c++20',here/'order.cpp','-o',d/'order'])
 for mode in ('derive','oracle'):run([cc,'-O3','-std=c++20',here/(mode+'-prefix.cpp'),'-o',d/(mode+'-prefix')])
 with (d/'counts.tsv').open('w')as f:run([d/'count',meta],stdout=f)
 for rank in ([a.rank]if a.rank else [18,2]):
  census=d/f'rank{rank}-census.tsv';run([sys.executable,here/f'enumerate{rank}.py',meta,census]);check(census,(rank,'census',-1,-1))
  full=read(census,False);assert len(full)==dict(read(d/'counts.tsv',False))[rank]
  bad=collections.defaultdict(set)
  for e in csv.DictReader((here/f'dependencies{rank}.tsv').open(),delimiter='\t'):
   dep=deps/e['certificate'];pin(dep/'SHA256SUMS',e['manifest_sha256']);manifest(dep)
   data=read(dep/e['resource_file']);w=len(next(iter(data)));assert all(len(t)==w and t==tuple(sorted(t))for t in data);bad[w].update(data)
  left={t for t in full if not any(any(x in b for x in combinations(t,w))for w,b in bad.items())}
  packing=d/f'rank{rank}-packing.tsv';emit(packing,left);check(packing,(rank,'packing',-1,-1));print(rank,'packing verified',len(left),flush=True)
  for pos in range(3):
   f=d/f'rank{rank}-order-pos{pos}.tsv'
   with f.open('w')as g:run([d/'order',adjfile,trifile,packing,pos],stdout=g)
   for pat in range(2):
    excluded={t[:6]for t in read(f)if t[-2+pat]==0}
    for t in excluded:assert not possible(t,pat,pos),t
    allowed=d/f'rank{rank}-p{pat}-pos{pos}-allowed.tsv';emit(allowed,left-excluded);check(allowed,(rank,'allowed',pat,pos))
    print(rank,pat,pos,'allowed verified',len(left-excluded),flush=True)
    if pos==2:
     for mode in ('derive','oracle'):
      pref=d/f'rank{rank}-p{pat}-pos{pos}-{mode}-prefix.tsv'
      if a.existing_tables:
       pref=a.existing_tables.resolve()/f'rank{rank}-p{pat}-pos{pos}{"-oracle"if mode=="oracle" else ""}.tsv'
      else:
       with pref.open('w')as g:run([d/(mode+'-prefix'),adjfile,trifile,allowed,pat,pos,3],stdout=g)
      check(pref,(rank,'prefix',pat,pos))
     print(rank,pat,pos,'both prefix tables verified',flush=True)
print('Scoped resource/prefix conditions only; no new original exclusion.')
