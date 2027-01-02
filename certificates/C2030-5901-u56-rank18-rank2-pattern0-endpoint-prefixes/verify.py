#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,csv,subprocess,sys,os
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
manifest(here);name,h=(here/'dependency.tsv').read_text().splitlines()[1].split();dep=deps/name;pin(dep/'SHA256SUMS',h);manifest(dep)
base=[]
for l in (dep/'base.tsv').read_text().splitlines()[1:]:
 name,h=l.split();d=deps/name;pin(d/'SHA256SUMS',h);manifest(d);base.append(d)
parent,adj,tri=base
with TemporaryDirectory()as td:
 d=a.output.resolve()if a.output else Path(td);d.mkdir(parents=True,exist_ok=True)
 if not a.existing_tables:
  resource=d/'resource';run([sys.executable,dep/'verify.py','--repo-root',a.repo_root.resolve(),'--certificate-root',deps,'--output',resource])
  cc=os.getenv('CXX','g++')
  for mode in ('derive','oracle'):run([cc,'-O3','-std=c++20',here/(mode+'-prefix.cpp'),'-o',d/mode])
 for row in csv.DictReader((here/'tables.tsv').open(),delimiter='\t'):
  rank,pos=int(row['rank']),int(row['position'])
  if not a.existing_tables:
   allowed=resource/f'rank{rank}-p0-pos{pos}-allowed.tsv';assert sum(1 for _ in allowed.open())==int(row['resource_count'])
  for mode in ('derive','oracle'):
   if a.existing_tables:f=a.existing_tables.resolve()/f'rank{rank}-p0-pos{pos}{"-oracle"if mode=="oracle" else ""}.tsv'
   else:
    f=d/f'rank{rank}-p0-pos{pos}-{mode}-prefix.tsv'
    with f.open('w')as o:run([d/mode,adj/'adjacency.tsv',tri/'chains.tsv',allowed,0,pos,3],stdout=o)
   pin(f,row['prefix_sha256']);assert sum(1 for _ in f.open())==int(row['prefix_count'])
  print(rank,pos,'both exact tables verified',row['prefix_count'],flush=True)
print('No original closure claimed.')
