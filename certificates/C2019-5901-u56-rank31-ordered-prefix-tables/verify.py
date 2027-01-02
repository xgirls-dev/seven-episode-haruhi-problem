#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse,csv,subprocess,sys,os
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path,default=here.parent);ap.add_argument('--existing-bank',type=Path);ap.add_argument('--replay-resource',action='store_true');ap.add_argument('--existing-tables',type=Path);args=ap.parse_args();deps=args.certificate_root.resolve()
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
manifest(here)
with TemporaryDirectory(prefix='u56-ordered-prefix-')as td:
 d=Path(td);cc=os.getenv('CXX','g++')
 if not args.existing_tables:
  for mode in ('derive','oracle'):run([cc,'-O3','-std=c++20',here/(mode+'.cpp'),'-o',d/mode])
 for row in csv.DictReader((here/'tables.tsv').open(),delimiter='\t'):
  pos=int(row['position']);dep=deps/row['certificate'];pin(dep/'SHA256SUMS',row['manifest_sha256']);manifest(dep)
  n,h=(dep/'dependency.tsv').read_text().splitlines()[1].split();parent=deps/n;pin(parent/'SHA256SUMS',h);manifest(parent)
  for l in (parent/'order-dependencies.tsv').read_text().splitlines()[1:]:
   n,h=l.split();pin(deps/n/'SHA256SUMS',h);manifest(deps/n)
  adj=deps/'C2004-5901-u56-rank-adjacency-pattern-filter'/'adjacency.tsv';tri=deps/'C2010-5901-u56-directed-three-block-seams'/'chains.tsv'
  if args.replay_resource:
   cmd=[sys.executable,dep/'verify.py','--repo-root',args.repo_root.resolve(),'--certificate-root',deps,'--audit-recorded']
   if args.existing_bank:cmd+=['--existing-bank',args.existing_bank.resolve()]
   run(cmd)
  allowed=d/f'allowed{pos}.tsv';allowed.write_bytes(b''.join(x.read_bytes()for x in sorted(dep.glob('allowed-*.tsv'))))
  assert len(allowed.read_text().splitlines())==int(row['resource_count'])
  for mode in ('derive','oracle'):
   if args.existing_tables:
    f=args.existing_tables.resolve()/f'rank31-p1-pos{pos}{"-oracle" if mode=="oracle" else ""}.tsv'
   else:
    f=d/f'{mode}{pos}.tsv'
    with f.open('w')as o:run([d/mode,adj,tri,allowed,'1',pos,'3'],stdout=o)
   pin(f,row['prefix_sha256'])
   assert sum(1 for _ in f.open())==int(row['prefix_count'])
  print('position',pos,'independently checked exact prefix table',row['prefix_count'],flush=True)
print('No original closure claimed.')
