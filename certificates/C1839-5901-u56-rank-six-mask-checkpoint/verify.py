#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from collections import Counter,defaultdict
import argparse,csv,subprocess,sys,os,itertools
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--existing-bank',type=Path);ap.add_argument('--repo-root',type=Path,default=here.parents[1]);ap.add_argument('--certificate-root',type=Path);ap.add_argument('--replay-dependencies',action='store_true');ap.add_argument('--audit-recorded',action='store_true');args=ap.parse_args();repo=args.repo_root.resolve();deps=args.certificate_root.resolve()if args.certificate_root else repo/'certificates'
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def pin(p,h):assert digest(p)==h,p
def manifest(p):
 for l in(p/'SHA256SUMS').read_text().splitlines():
  h,n=l.split();assert Path(n).name==n;pin(p/n,h)
def run(a,**kw):subprocess.run(list(map(str,a)),check=True,**kw)
def records(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def tuples(p):return {tuple(map(int,l.split()))for l in p.read_text().splitlines()[1:]}
def expand(w):
 assert all(c in '012345ABq'for c in w);return ''.join('O'*int(c)if c.isdigit()else c for c in w)
manifest(here);rows=[row for f in sorted(here.glob('proofs-*.tsv')) for row in records(f)];n=len(rows);assert n>0
keys=[f'r{i}'for i in range(6)];key=lambda x:tuple(int(x[k])for k in keys);selected=tuples(here/'excluded.tsv');assert selected=={key(x)for x in rows}and len(selected)==n
relations={(int(x['replaced'+k]),int(x['contained'+k]))for x in rows for k in ('','2','3')};needed={z for t in relations for z in t};assert {(int(x['rank']),)for x in records(here/'rank-selection.tsv')}=={(z,)for z in needed}
# Independent bank recount and exact selected words. Each rank is a complete profile, not a sample.
with TemporaryDirectory(prefix='u56-subword-dominance-')as td:
 d=Path(td)
 if args.existing_bank:bank=args.existing_bank.resolve()
 else:
  bd=d/'bank';run([sys.executable,'-B',repo/'continuation/build-w7d5-56.py',bd]);bank=bd/'bank56.tsv'
 pin(bank,'15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac')
 exe=d/'derive';run([os.getenv('CXX','g++'),'-std=c++20','-O3',here/'derive.cpp','-o',exe]);run([exe,bank,here/'profile-counts.tsv',here/'rank-selection.tsv',d/'words.tsv','1','18150641'])
 words=defaultdict(dict)
 for x in records(d/'words.tsv'):
  r,o=int(x['rank']),int(x['offset']);assert o not in words[r];words[r][o]=expand(x['word'])
 assert set(words)==needed
 # Independently trace literal masks, then relabel each class under the witnessed permutation.
 def canon(p):
  j=p.index(0);return p[j:]+p[:j]
 def trace(w):
  p=tuple(range(7));out={p}
  moves={'O':(1,2,3,4,5,0,6),'A':(2,3,4,5,1,0,6),'B':(2,3,4,5,1,6,0),'q':(1,2,3,4,5,6,0)}
  for a in w:
   old=canon(p);p=tuple(p[j]for j in moves[a]);cl=canon(p)
   if a=='q':assert cl==old
   else:assert cl not in out
   out.add(cl)
  return out
 perms=list(itertools.permutations(range(7)));assert len(perms)==5040
 traces={};wit=defaultdict(dict)
 def mask(r,o):
  if (r,o) not in traces:traces[r,o]=trace(words[r][o])
  return traces[r,o]
 for x in records(here/'witnesses.tsv'):
  r,s,o,k,st=(int(x[f])for f in ('r','s','r_offset','s_offset','start'));assert (r,s)in relations and o not in wit[r,s] and 0<=st<5040
  p=perms[st];v={canon(tuple(p[j]for j in cl))for cl in mask(s,k)}
  assert v<=mask(r,o),(r,s,o,k,st)
  wit[r,s][o]=k
 assert set(wit)==relations
 for r,s in relations:assert set(wit[r,s])==set(words[r]),(r,s)
 certs={};seen=set()
 for e in records(here/'dependencies.tsv'):
  c,f=e['certificate'],e['resource_file'];assert Path(c).name==c and Path(f).name==f;path=deps/c;pin(path/'SHA256SUMS',e['manifest_sha256']);manifest(path)
  # Each pinned dependency is an unordered exact packing incompatibility, not a directed seam constraint.
  assert any(v in c for v in ('-rank-pair-triple-filters','-rank-quad-','-rank-quint-','-rank-six-mask-'))
  bad=tuples(path/f);assert bad and all(2<=len(t)<=6 and t==tuple(sorted(t))for t in bad);assert(c,f)not in certs;certs[c,f]=bad
  if args.replay_dependencies and c not in seen:run([sys.executable,'-B',path/'verify.py'],cwd=repo);seen.add(c)
 assert set(certs)=={(x['certificate'],x['resource_file'])for x in rows}
 for x in rows:
  t=key(x);assert len(t)==6 and t[0]==3 and t==tuple(sorted(t));r,s=int(x['replaced']),int(x['contained']);r2,s2=int(x['replaced2']),int(x['contained2']);r3,s3=int(x['replaced3']),int(x['contained3']);assert (r,s)in relations and (r2,s2)in relations and (r3,s3)in relations
  v=list(t);v.remove(r);v.remove(r2);v.remove(r3);v.extend([s,s2,s3]);bad=tuple(map(int,x['incompatible'].split(',')));assert bad in certs[x['certificate'],x['resource_file']];assert not(Counter(bad)-Counter(v))
 # All symbol permutations preserve exact mask containment under composition.
 # Replacing one mask by this contained mask preserves pairwise disjointness;
 # an incompatible required subset of the replacement tuple is thus a contradiction.
 print(n,'exact rank-3 six-resource exclusions by complete geometric mask containment,',len(relations),'wordwise relations,',len(certs),'pinned resource dependencies; no original closure.',flush=True)
