#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-tables',type=Path);ap.add_argument('--output',type=Path);a=ap.parse_args();deps=a.certificate_root.resolve()
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def manifest(d):
 for l in (d/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(d/n,h)
def run(c,**k):subprocess.run(list(map(str,c)),check=True,**k)
manifest(here);ds=[]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);ds.append(d)
dep,base=ds;ds=[]
for l in (base/'base.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);ds.append(d)
parent,adj,tri=ds
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
h=(here/'tables.tsv').read_text().splitlines()[1].split()[-1]
with TemporaryDirectory()as td:
 d=a.output.resolve()if a.output else Path(td);d.mkdir(parents=True,exist_ok=True)
 if a.existing_tables:
  pref=a.existing_tables.resolve()/'rank1-p1-pos0-depth2-dynamic.tsv';pin(pref,'c365864225a79c8a42e391abedf76c00461d252f7106950c67bbc163b9f055f5')
 else:
  resource=d/'depth2';run([sys.executable,dep/'verify.py','--repo-root',a.repo_root.resolve(),'--certificate-root',deps,'--output',resource])
  allowed=resource/'resource'/'rank1-p1-pos0-allowed.tsv';pref=resource/'rank1-p1-pos0-depth2-dynamic.tsv'
  cc=os.getenv('CXX','g++')
  for m in ('dynamic-depth3-extend','oracle-dynamic-depth3-extend'):run([cc,'-O3','-std=c++20','-I',geom.parent,here/(m+'.cpp'),'-o',d/m])
 for m in ('dynamic-depth3-extend','oracle-dynamic-depth3-extend'):
  if a.existing_tables:f=a.existing_tables.resolve()/f'rank1-p1-pos0-depth3-{m}.tsv'
  else:
   f=d/f'rank1-p1-pos0-depth3-{m}.tsv'
   with f.open('w')as o:run([d/m,allowed,adj/'adjacency.tsv',tri/'chains.tsv',1,0,pref],stdout=o)
  pin(f,h);assert sum(1 for _ in f.open())==3848873
  print(m,'3848873 exact prefix rows verified',flush=True)
print('No original-anchor exclusion.')
