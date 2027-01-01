#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from itertools import combinations
import argparse,csv,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path);ap.add_argument('--replay-dependencies',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve();deps=args.certificate_root.resolve()if args.certificate_root else repo/'certificates'
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def manifest(p):
 for l in (p/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(p/n,h)
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def records(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def read_tuples(p,header=True):return {tuple(map(int,l.split()))for l in p.read_text().splitlines()[int(header):]}
manifest(here)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'census.txt','9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
counts={tuple(int(x[k])for k in ('d','e','q')):int(x['count'])for x in records(here/'profile-counts.tsv')}
meta=[tuple(map(int,l.split()))for l in (here/'meta.tsv').read_text().splitlines()];assert len(meta)==len(counts)==994 and {t[:3]:t[-1]for t in meta}==counts
with TemporaryDirectory(prefix='u56-rank60-complete-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 de=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',de]);run([de,bank,here/'profile-counts.tsv',here/'scope.tsv',d/'words.tsv','6','18150641'])
 byrank=collections.defaultdict(list)
 for l in (d/'words.tsv').read_text().splitlines()[1:]:byrank[int(l.split('\t')[0])].append(l)
 census=[l.split()for l in (here/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8 and int(l.split()[6])==60]
 assert len(census)==len(byrank[60])==3
 assert {(int(row[2]),int(row[3]),int(row[4]),int(row[5]),row[7])for row in census}=={(int(x[1]),int(x[2]),int(x[3]),int(x[4]),x[5])for x in (l.split('\t')for l in byrank[60])}
 run([sys.executable,'-B',here/'enumerate60.py',here/'meta.tsv',d/'census.tsv'])
 exe=d/'count';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'count.cpp','-o',exe])
 with (d/'counts.tsv').open('w')as f:run([exe,here/'meta.tsv'],stdout=f)
 assert dict(tuple(map(int,l.split()))for l in (d/'counts.tsv').read_text().splitlines())[60]==66585
 full=read_tuples(d/'census.tsv',False);assert len(full)==66585 and all(t[0]==60 for t in full)
 left=full.copy();seen=set()
 for e in records(here/'dependencies.tsv'):
  cert=deps/e['certificate'];pin(cert/'SHA256SUMS',e['manifest_sha256']);manifest(cert)
  # The dependency theorem is the exact incompatibility of every listed
  # rank multiset. All source and data digests are pinned.
  bad=read_tuples(cert/e['resource_file']);width=len(next(iter(bad)));assert all(len(t)==width and t==tuple(sorted(t))for t in bad)
  remove={t for t in left if any(s in bad for s in combinations(t,width))}
  left-=remove;assert len(remove)==int(e['new_exclusions']);print(e['certificate'],e['resource_file'],len(remove),'new exclusions',flush=True)
  if args.replay_dependencies and cert not in seen:
   # Default dependency verifiers reproduce their geometry. Some of the
   # oldest certificates use their own bank generation/protocol.
   run([sys.executable,'-B',cert/'verify.py'],cwd=repo);seen.add(cert)
 assert not left,"remaining resource cases"
 roots={int(x[1]):int(x[2])for x in census};target={(i,j,k,o)for i in range(2)for j in range(3)for k,o in roots.items()}
 prior=read_tuples(here/'original-frontier.tsv');assert len(target)==18 and target<=prior and target==read_tuples(here/'closed.tsv')
 print('66585/66585 exact resource cases excluded; 18 original rank-60 hypotheses impossible in this family.',flush=True)
