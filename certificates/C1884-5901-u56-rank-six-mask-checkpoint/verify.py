#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,csv,subprocess,sys,os,collections,hashlib
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--audit-recorded',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def records(p):return list(csv.DictReader(p.open(),delimiter='\t'))
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n;pin(here/n,h)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
keys=[f'r{i}'for i in range(6)];fields=keys+['mask_tests','nodes','status'];ts=records(here/'excluded.tsv');assert len(ts)==1
t=tuple(int(ts[0][k])for k in keys);assert t==tuple(sorted(t)) and t[0]==62
with TemporaryDirectory(prefix='u56-rank62-split-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 ex=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',ex]);run([ex,bank,here/'profile-counts.tsv',here/'excluded.tsv',d/'words.tsv','6','18150641'])
 pin(d/'words.tsv',(here/'words.sha256').read_text().strip())
 words=records(d/'words.tsv');n=collections.Counter(int(x['rank'])for x in words);sz={int(x['rank']):30+11*int(x['d'])-6*int(x['e'])+5*int(x['q'])for x in words}
 assert set(n)==set(t)
 anchor=min(t[:5],key=lambda z:(n[z],-sz[z]));offsets=[int(x['offset'])for x in words if int(x['rank'])==anchor]
 rows=records(here/'anchor-ledger.tsv');rr=records(here/'root-ledger.tsv');counts=records(here/'root-count.tsv');assert len(counts)==1 and counts[0]['status']=='count'
 assert len(offsets)==len(set(offsets)) and [int(x['offset'])for x in rows]==offsets[:-1] and len(rr)>0
 size=int(counts[0]['root_count']);assert size>0 and tuple(int(counts[0][k])for k in keys)==t
 last=0
 for x in rr:
  assert int(x['offset'])==offsets[-1] and int(x['root_count'])==size
  assert int(x['start'])==last and last<int(x['end'])<=size;last=int(x['end'])
 assert last==size
 for x in rows+rr:
  assert int(x['anchor_rank'])==anchor and tuple(int(x[k])for k in keys)==t and x['status']=='excluded'
  assert 0<=int(x['mask_tests'])<=5000000000 and 0<=int(x['nodes'])<=20000000
 for mode in ('fast','oracle'):
  cxx=[os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])
  exe=d/(mode+'-root');run(cxx+[here/'root.cpp','-o',exe])
  out=d/(mode+'-count.tsv')
  with out.open('w')as f:run([exe,d/'words.tsv',here/'excluded.tsv',str(offsets[-1])],stdout=f)
  assert records(out)==counts,(mode,'root count')
  if not args.audit_recorded:
   for x in rr:
    out=d/(mode+'-root-'+x['start']+'.tsv')
    with out.open('w')as f:run([exe,d/'words.tsv',here/'excluded.tsv',x['offset'],x['start'],x['end']],stdout=f)
    assert records(out)==[{k:x[k]for k in fields+['root_count']}],(mode,x['start'])
   exe=d/(mode+'-split');run(cxx+[here/'split.cpp','-o',exe])
   for x in rows:
    out=d/(mode+'-'+x['offset']+'.tsv')
    with out.open('w')as f:run([exe,d/'words.tsv',here/'excluded.tsv',x['offset']],stdout=f)
    assert records(out)==[{k:x[k]for k in fields}],(mode,x['offset'])
 print(len(offsets),'identity-anchor partitions and',size,'root choices covered; one exact rank-62 resource excluded, no original closure.')
