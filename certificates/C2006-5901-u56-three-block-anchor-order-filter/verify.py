#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from functools import lru_cache
import argparse,subprocess,sys,os,collections,re
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--audit-dependency',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve()
def pin(p,want):assert sha256(p.read_bytes()).hexdigest()==want,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def parse(p,h=True):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[int(h):]]
manifest(here);deps=[]
for l in (here/'dependencies.tsv').read_text().splitlines()[1:]:
 name,h=l.split();assert Path(name).name==name
 dep=args.certificate_root.resolve()/name;pin(dep/'SHA256SUMS',h);manifest(dep);deps.append(dep)
 if not args.audit_dependency:
  cmd=[sys.executable,dep/'verify.py','--repo-root',repo]
  if args.existing_bank:cmd+=['--existing-bank',args.existing_bank.resolve()]
  run(cmd)
adj={t[:2]:t[2:]for t in parse(deps[0]/'adjacency.tsv')};tri={t[:5]:t[5]for t in parse(deps[1]/'chains.tsv')}
assert len(adj)==16530 and len(tri)==1800
profiles=sorted(parse(deps[0]/'profile-counts.tsv'),key=lambda x:(x[3],x[:3]))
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
total=collections.Counter()
with TemporaryDirectory()as td:
 d=Path(td);run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'order.cpp','-o',d/'order'])
 for p in sorted(here.glob('rank*-position*.tsv')):
  rank,pos=map(int,re.fullmatch(r'rank(\d+)-position(\d+)\.tsv',p.name).groups())
  rows=parse(p);cases=[t[:6]for t in rows]
  assert cases==sorted(set(cases))
  for t in cases:
   assert t==tuple(sorted(t)) and t[0]==rank and all(1<=x<=len(profiles)for x in t)
   assert tuple(sum(profiles[r-1][i]for r in t)for i in range(2))==(56,16) and sum(profiles[r-1][2]for r in t)<=4
  (d/'scope.tsv').write_text(''.join('\t'.join(map(str,t))+'\n'for t in cases))
  with (d/'out.tsv').open('w')as f:run([d/'order',deps[0]/'adjacency.tsv',deps[1]/'chains.tsv',d/'scope.tsv',pos],stdout=f)
  assert parse(d/'out.tsv')==rows
  assert [(*t,int(possible(t,0,pos)),int(possible(t,1,pos)))for t in cases]==rows
  total.update(t[-2:]for t in rows);print(rank,pos,len(cases),'independently verified',flush=True)
assert sum(total.values())==4563
print('exact resource and anchor-position exclusions',total,'no original closure.')
