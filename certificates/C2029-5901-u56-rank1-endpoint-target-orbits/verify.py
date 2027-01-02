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
manifest(here);n,h=(here/'dependency.tsv').read_text().splitlines()[1].split();parent=deps/n;pin(parent/'SHA256SUMS',h);manifest(parent)
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
with TemporaryDirectory()as td:
 d=Path(td);exe=d/'oracle';subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++20','-I',str(geom.parent),str(here/'oracle.cpp'),'-o',str(exe)],check=True)
 for cmd in ([sys.executable,here/'derive.py',parent/'census.txt'],[exe,parent/'census.txt']):
  got=subprocess.check_output(list(map(str,cmd)));assert got==(here/'targets.tsv').read_bytes()
rows=[tuple(map(int,l.split()))for l in (here/'targets.tsv').read_text().splitlines()[1:]]
for pat,n,g in [(0,304,150),(1,52,24)]:
 x=[t for t in rows if t[0]==pat];assert len(x)==n and [t[1]for t in x]==list(range(n))
 assert sum(t[-1]==-1 for t in x)==4
 groups=collections.defaultdict(list)
 for t in x:
  if t[-1]>=0:groups[t[-1]].append(t)
 assert len(groups)==g
 for z,ts in groups.items():assert len(ts)==2 and min(t[1]for t in ts)==z and len({t[2]for t in ts})==1
 print(pat,n,'targets;',g,'live orbit representatives')
print('Exact endpoint orbit compression only; no original closure.')
