#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from functools import lru_cache
import argparse,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);args=ap.parse_args();repo=args.repo_root.resolve()
def pin(p,want):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 assert h.hexdigest()==want,p
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def parse(p,h=True):return [tuple(map(int,l.split()))for l in p.read_text().splitlines()[int(h):]]
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
rows=parse(here/'chains.tsv');assert len(rows)==4200 and len(set(t[:5]for t in rows))==4200
assert sum(t[-1]==0 for t in rows)==3548
assert set(parse(here/'scope.tsv'))=={tuple(sorted(t[:3]))for t in rows}
assert [t[:5]for t in rows]==parse(here/'directed.tsv')
assert all(3<=t[3]<=5 and 3<=t[4]<=5 and t[3]+t[4]<=8 and t[5] in (0,1)for t in rows)
with TemporaryDirectory(prefix='u56-three-seam-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 cc=os.getenv('CXX','g++')
 run([cc,'-std=c++20','-O3',here/'derive.cpp','-o',d/'derive'])
 run([d/'derive',bank,here/'profile-counts.tsv',here/'scope.tsv',d/'words.tsv','3','18150641'])
 for mode,flags in [('fast',[]),('oracle',['-DLITERAL_ORACLE','-DFORWARD_ORACLE'])]:
  run([cc,'-std=c++20','-O3','-I'+str(geom.parent),*flags,here/'check.cpp','-o',d/mode])
  with (d/(mode+'.tsv')).open('w')as f:run([d/mode,d/'words.tsv',here/'directed.tsv'],stdout=f)
  assert (d/(mode+'.tsv')).read_bytes()==(here/'chains.tsv').read_bytes()
print('4200 directed chains and 3548 exact incompatibilities independently verified; no original closure.')
