#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os,csv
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
manifest(here);base=[]
for l in (here/'dependency.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);base.append(d)
dep,control=base;base=[]
for l in (dep/'base.tsv').read_text().splitlines()[1:]:
 n,h=l.split();d=deps/n;pin(d/'SHA256SUMS',h);manifest(d);base.append(d)
parent,adj,tri=base
geom=a.repo_root.resolve()/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
rows=list(csv.DictReader((here/'tables.tsv').open(),delimiter='\t'))
with TemporaryDirectory()as td:
 d=a.output.resolve()if a.output else Path(td);d.mkdir(parents=True,exist_ok=True)
 if not a.existing_tables:
  resource=d/'resource';run([sys.executable,dep/'verify.py','--repo-root',a.repo_root.resolve(),'--certificate-root',deps,'--output',resource,'--rank',1])
  cc=os.getenv('CXX','g++')
  for mode in ('dynamic-depth2-derive','oracle-dynamic-depth2-derive-prune'):run([cc,'-O3','-std=c++20','-I',geom.parent,here/(mode+'.cpp'),'-o',d/mode])
 for row in rows:
  r=int(row['rank']);pos=int(row['position']);pat=int(row['pattern'])
  if not a.existing_tables:
   allowed=resource/f'rank{r}-p{pat}-pos{pos}-allowed.tsv';assert sum(1 for _ in allowed.open())==int(row['resource_count'])
  for mode in ('dynamic-depth2-derive','oracle-dynamic-depth2-derive-prune'):
   if a.existing_tables:
    suffix=mode
    f=a.existing_tables.resolve()/f'rank{r}-p{pat}-pos{pos}-depth2-{suffix}.tsv'
   else:
    f=d/f'rank{r}-p{pat}-pos{pos}-depth2-{mode}.tsv'
    with f.open('w')as o:run([d/mode,allowed,adj/'adjacency.tsv',tri/'chains.tsv',pat,pos],stdout=o)
   pin(f,row['sha256']);assert sum(1 for _ in f.open())==int(row['prefix_count'])
  print(r,'exact paired prefix rows',row['prefix_count'],flush=True)
print('No original exclusion.')
