#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from itertools import combinations
import argparse,csv,subprocess,sys,os,collections
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--audit-recorded',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve()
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
keys=[f'r{i}'for i in range(6)];fields=keys+['mask_tests','nodes','status'];key=lambda x:tuple(int(x[k])for k in keys)
batches=records(here/'batches.tsv');ledgers=collections.defaultdict(list)
for x in records(here/'batch-ledgers.tsv'):ledgers[x['batch']].append(x)
assert len(batches)==48 and set(ledgers)=={x['batch']for x in batches}
assert sum(map(len,ledgers.values()))==2169
ok=set();scopes=set()
with TemporaryDirectory(prefix='u56-rank16-partial-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 ex=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',ex]);run([ex,bank,here/'profile-counts.tsv',here/'all-scopes.tsv',d/'words.tsv','6','18150641'])
 w=(d/'words.tsv').read_text().splitlines();byrank=collections.defaultdict(list)
 for l in w[1:]:byrank[int(l.split('\t')[0])].append(l)
 exes={}
 for b in batches:
  name,variant=b['batch'],b['variant'];assert variant in ('symmetry', 'largest', 'largeanchor', 'adaptiveanchor', 'smallrank', 'earlyrank', 'lazyindex', 'explicit', 'cheapanchor', 'prefixcache', 'fewanchor', 'largeearly', 'tight', 'orbitanchor', 'allrank', 'balanced', 'strong', 'cache8')and Path(name).name==name
  rows=ledgers[name];n=int(b['rows']);assert len(rows)==n
  ts=[key(x)for x in rows];assert len(set(ts))==n and ts==sorted(ts) and all(t==tuple(sorted(t))and t[0]==18 for t in ts)
  scopes.update(ts);need=sorted({i for t in ts for i in t})
  sub=d/name;sub.mkdir();write(sub/'words.tsv',w[0]+'\n'+''.join(l+'\n'for i in need for l in byrank[i]));pin(sub/'words.tsv',b['words_sha256'])
  write(sub/'scope.tsv','\t'.join(keys)+'\n'+''.join('\t'.join(map(str,t))+'\n'for t in ts))
  evidence='\t'.join(fields)+'\n'+''.join('\t'.join(x[k]for k in fields)+'\n'for x in rows)
  assert sha256(evidence.encode()).hexdigest()==b['ledger_sha256']
  for x in rows:
   assert x['status'] in ('excluded','unknown','possible')
   if x['status']=='excluded':
    limit,node={'symmetry': (100000000, 500000), 'largest': (100000000, 500000), 'largeanchor': (5000000000, 20000000), 'adaptiveanchor': (5000000000, 20000000), 'smallrank': (5000000000, 20000000), 'earlyrank': (5000000000, 20000000), 'lazyindex': (5000000000, 20000000), 'explicit': (5000000000, 20000000), 'cheapanchor': (5000000000, 20000000), 'prefixcache': (5000000000, 20000000), 'fewanchor': (5000000000, 20000000), 'largeearly': (5000000000, 20000000), 'tight': (5000000000, 20000000), 'orbitanchor': (5000000000, 20000000), 'allrank': (5000000000, 20000000), 'balanced': (5000000000, 20000000), 'strong': (5000000000, 20000000), 'cache8': (5000000000, 20000000)}[variant]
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
 selected=read_tuples(here/'excluded.tsv');assert len(selected)==1434 and selected<=ok
 print('1434 exact U56 packing exclusions independently checked; no original closure.',flush=True)
