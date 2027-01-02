#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,collections,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);a=ap.parse_args();deps=a.certificate_root.resolve()
def pin(p,h):assert sha256(p.read_bytes()).hexdigest()==h,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
manifest(here);ds=[]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);ds.append(d)
parent,rank1=ds
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 d=Path(td);exe=d/'oracle';subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',str(geom.parent),str(here/'oracle.cpp'),'-o',str(exe)],check=True)
 for cmd in ([sys.executable,here/'derive.py',parent/'census.txt'],[exe,parent/'census.txt']):
  got=subprocess.check_output(list(map(str,cmd)));assert got==(here/'targets.tsv').read_bytes()
rows=[tuple(map(int,l.split()))for l in (here/'targets.tsv').read_text().splitlines()[1:]]
expected={61:((4,300),(11,41)),71:((4,300),(4,48)),97:((15,289),(3,49)),181:((4,300),(11,41)),206:((4,300),(11,41)),232:((4,150),(4,24))}
assert set(t[0]for t in rows)==set(expected)
for root,pairs in expected.items():
 for pat,(dead,nrep) in enumerate(pairs):
  x=[t for t in rows if t[:2]==(root,pat)];n=304 if pat==0 else 52
  assert len(x)==n and [t[2]for t in x]==list(range(n))
  assert sum(t[-1]==-1 for t in x)==dead
  groups=collections.defaultdict(list)
  for t in x:
   if t[-1]>=0:groups[t[-1]].append(t)
  assert len(groups)==nrep
  for z,ts in groups.items():assert min(t[2]for t in ts)==z and len({t[3]for t in ts})==1
  print(root,pat,n,'targets;',dead,'impossible;',nrep,'live orbit representatives')
oldrows=[tuple(map(int,l.split()))for l in (rank1/'targets.tsv').read_text().splitlines()[1:]]
assert [t[1:]for t in rows if t[0]==232]==oldrows
print('Exact endpoint orbit compression only; no original closure.')
