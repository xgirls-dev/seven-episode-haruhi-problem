#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-tables',type=Path);ap.add_argument('--existing-depth2',type=Path);ap.add_argument('--output',type=Path);a=ap.parse_args();deps=a.certificate_root.resolve()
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
import csv
rows=list(csv.DictReader((here/'tables.tsv').open(),delimiter='\t'))
prem={(int(r['pattern']),int(r['position'])):r for r in csv.DictReader((dep/'tables.tsv').open(),delimiter='\t')}
with TemporaryDirectory()as td:
 d=a.output.resolve()if a.output else Path(td);d.mkdir(parents=True,exist_ok=True)
 if a.existing_tables:
  assert a.existing_depth2
  resource=a.existing_depth2.resolve()
 else:
  resource=d/'depth2';run([sys.executable,dep/'verify.py','--repo-root',a.repo_root.resolve(),'--certificate-root',deps,'--output',resource])
  cc=os.getenv('CXX','g++')
  for m in ('dynamic-depth3-extend','oracle-dynamic-depth3-extend'):run([cc,'-O3','-std=c++20','-I',geom.parent,here/(m+'.cpp'),'-o',d/m])
 for row in rows:
  pat=int(row['pattern']);pos=int(row['position']);n=int(row['prefix_count']);h=row['sha256'];pref=resource/(f'rank1-p{pat}-pos{pos}-depth2-dynamic-depth2-derive.tsv' if a.existing_tables else f'rank1-p{pat}-pos{pos}-depth2-dynamic.tsv')
  pin(pref,prem[(pat,pos)]['sha256']);assert sum(1 for _ in pref.open())==int(prem[(pat,pos)]['prefix_count'])
  pin(resource/(f'rank1-p{pat}-pos{pos}-depth2-oracle-dynamic-depth2-derive-prune.tsv' if a.existing_tables else f'rank1-p{pat}-pos{pos}-depth2-oracle.tsv'),prem[(pat,pos)]['sha256'])
  for m in ('dynamic-depth3-extend','oracle-dynamic-depth3-extend'):
   if a.existing_tables:f=a.existing_tables.resolve()/f'rank1-p{pat}-pos{pos}-depth3-{m}.tsv'
   else:
    allowed=resource/'resource'/f'rank1-p{pat}-pos{pos}-allowed.tsv'
    f=d/f'rank1-p{pat}-pos{pos}-depth3-{m}.tsv'
    with f.open('w')as o:run([d/m,allowed,adj/'adjacency.tsv',tri/'chains.tsv',pat,pos,pref],stdout=o)
   pin(f,h);assert sum(1 for _ in f.open())==n
   print(pos,m,n,'exact prefix rows verified',flush=True)
print('No original-anchor exclusion.')
