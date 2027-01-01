#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from itertools import combinations
import argparse,csv,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path);ap.add_argument('--audit-recorded',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve();deps=args.certificate_root.resolve()if args.certificate_root else repo/'certificates'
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
def write(p,s):p.write_text(s)
manifest(here)
geom=repo/'research/dot/u24-geometry.hpp';pin(geom,'be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c')
pin(here/'census.txt','9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea')
keys=[f'r{i}'for i in range(6)];fields=keys+['mask_tests','nodes','status'];key=lambda x:tuple(int(x[k])for k in keys)
counts={tuple(int(x[k])for k in ('d','e','q')):int(x['count'])for x in records(here/'profile-counts.tsv')}
meta=[tuple(map(int,l.split()))for l in (here/'meta.tsv').read_text().splitlines()];assert len(meta)==len(counts)==994 and {t[:3]:t[-1]for t in meta}==counts
batches=records(here/'batches.tsv');ledgers=collections.defaultdict(list)
for x in records(here/'batch-ledgers.tsv'):ledgers[x['batch']].append(x)
assert len(batches)==10 and set(ledgers)=={x['batch']for x in batches}
assert sum(map(len,ledgers.values()))==1962
ok=set();scopes=set()
with TemporaryDirectory(prefix='u56-rank70-full-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 de=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',de]);run([de,bank,here/'profile-counts.tsv',here/'all-scopes.tsv',d/'words.tsv','6','18150641'])
 w=(d/'words.tsv').read_text().splitlines();byrank=collections.defaultdict(list)
 for l in w[1:]:byrank[int(l.split('\t')[0])].append(l)
 # Mapped complete rank 70 words in independently counted bank must equal
 # the profile-rank 70 entries of the earlier independently built census.
 census=[l.split()for l in (here/'census.txt').read_text().splitlines()if l.startswith('root ')and len(l.split())==8 and int(l.split()[6])==70]
 assert len(census)==len(byrank[70])==4
 assert {(int(row[2]),int(row[3]),int(row[4]),int(row[5]),row[7])for row in census}=={(int(x[1]),int(x[2]),int(x[3]),int(x[4]),x[5])for x in (l.split('\t')for l in byrank[70])}
 exes={}
 for b in batches:
  name,variant=b['batch'],b['variant'];assert variant in ('symmetry','largest')and Path(name).name==name
  rows=ledgers[name];n=int(b['rows']);assert len(rows)==n
  ts=[key(x)for x in rows];assert len(set(ts))==n and ts==sorted(ts) and all(t==tuple(sorted(t))and t[0]==70 for t in ts)
  scopes.update(ts);need=sorted({i for t in ts for i in t})
  sub=d/name;sub.mkdir();write(sub/'words.tsv',w[0]+'\n'+''.join(l+'\n'for i in need for l in byrank[i]));pin(sub/'words.tsv',b['words_sha256'])
  write(sub/'scope.tsv','\t'.join(keys)+'\n'+''.join('\t'.join(map(str,t))+'\n'for t in ts))
  evidence='\t'.join(fields)+'\n'+''.join('\t'.join(x[k]for k in fields)+'\n'for x in rows)
  assert sha256(evidence.encode()).hexdigest()==b['ledger_sha256']
  for x in rows:
   assert x['status'] in ('excluded','unknown','possible')
   if x['status']=='excluded':
    limit,node={'symmetry':(5000000000,20000000),'largest':(5000000000,20000000)}[variant]
    assert int(x['mask_tests'])<=limit and int(x['nodes'])<=node
    ok.add(key(x))
  if not args.audit_recorded:
   for mode in ('fast','oracle'):
    k=(variant,mode)
    if k not in exes:
     exe=d/(variant+'-'+mode);run([os.getenv('CXX','g++'),'-std=c++20','-O3','-I',geom.parent]+(['-DLITERAL_ORACLE']if mode=='oracle'else [])+[here/(variant+'.cpp'),'-o',exe]);exes[k]=exe
    with (sub/(mode+'.tsv')).open('w')as f:run([exes[k],sub/'words.tsv',sub/'scope.tsv'],stdout=f)
    pin(sub/(mode+'.tsv'),b['ledger_sha256'])
  print(name,n,'recorded exact paired scope checked' if args.audit_recorded else 'both exact geometry replays checked',flush=True)
 assert scopes==read_tuples(here/'all-scopes.tsv')
 run([sys.executable,'-B',here/'enumerate70.py',here/'meta.tsv',d/'census.tsv'])
 exe=d/'count';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'count.cpp','-o',exe])
 with (d/'counts.tsv').open('w')as f:run([exe,here/'meta.tsv'],stdout=f)
 assert dict(tuple(map(int,l.split()))for l in (d/'counts.tsv').read_text().splitlines())[70]==5270
 full=read_tuples(d/'census.tsv',False);assert len(full)==5270 and all(t[0]==70 for t in full)
 left=full.copy()
 for e in records(here/'dependencies.tsv'):
  cert=deps/e['certificate'];pin(cert/'SHA256SUMS',e['manifest_sha256']);manifest(cert)
  bad=read_tuples(cert/e['resource_file']);width=len(next(iter(bad)));assert all(len(t)==width and t==tuple(sorted(t))for t in bad)
  remove={t for t in left if any(s in bad for s in combinations(t,width))}
  left-=remove;print(e['certificate'],e['resource_file'],len(remove),'new exclusions',flush=True)
 assert len(left)==608 and left<=ok
 roots={int(x[1]):int(x[2])for x in census};target={(i,j,k,o)for i in range(2)for j in range(3)for k,o in roots.items()}
 prior=read_tuples(here/'original-frontier.tsv');assert len(prior)==324 and len(target)==24 and target<=prior and target==read_tuples(here/'closed.tsv')
 print('5270/5270 exact resource cases excluded; all 24 original rank-70 hypotheses impossible in this family.',flush=True)
