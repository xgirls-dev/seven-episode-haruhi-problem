#!/usr/bin/env python3
"""Audit the disjoint positive-anchor cover and the exact scope of each referenced proof."""
import csv,sys,hashlib
from pathlib import Path
census,direct,closed,manifest,repo,original,before,after=map(Path,sys.argv[1:9])
partial='--partial' in sys.argv[9:]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def key(r):return tuple(int(r[n]) for n in ('pattern','position','root','kept_offset'))
def censusmeta(f):
 ls=f.read_text().splitlines();m={}
 for l in ls[6:]:
  tag,i,k,d,e,q,r,w=l.split();assert tag=='root' and int(i)==len(m);m[int(i)]=(int(k),int(r))
 assert len(m)==int(ls[5].split()[-1]);return m
meta=censusmeta(census);assert len(meta)==374 and min(r for _,r in meta.values())>1
expected={(a,j,i,k) for a in range(2) for j in range(3) for i,(k,r) in meta.items()}
d={}
for r in rows(direct):
 k=key(r);v=tuple(int(r[f'depth_{i}']) for i in range(1,7));assert k in expected and k not in d and v[0]==1 and v[-1]==0 and min(v)>=0;d[k]=v
assert len(d)==1343
m={}
for r in rows(manifest):
 c=r['certificate'];assert Path(c).name==c and c not in m
 p=repo/'certificates'/c
 assert sha(p/'SHA256SUMS')==r['manifest_sha256'] and sha(p/'parent-closures.tsv')==r['closures_sha256']
 pins={n:h for h,n in (l.split() for l in (p/'SHA256SUMS').read_text().splitlines())};assert pins['parent-closures.tsv']==r['closures_sha256']
 cr=rows(p/'parent-closures.tsv');kset={key(x) for x in cr};assert len(kset)==len(cr) and kset<=expected and all(x['certificate']==c for x in cr)
 m[c]=kset
cov={}
for r in rows(closed):
 k=key(r);c=r['certificate'];assert k in expected and k not in cov and k not in d and c in m and k in m[c];cov[k]=c
assert {c for c in cov.values()}==set(m)
for c,ks in m.items():assert {k for k,x in cov.items() if x==c}==ks,(c,'different scope')
remain=expected-set(d)-set(cov)
assert partial or not remain
print('Rank-one direct',len(d),'certificate closures',len(cov),'remaining',len(remain),'of',len(expected))
if partial:
 print('Remaining',sorted(remain));sys.exit(0)
oc=censusmeta(original);assert len(oc)==191
old=rows(before);new=rows(after);assert len({key(r) for r in old})==len(old)
want={key(r) for r in old if oc[int(r['root'])]==(int(r['kept_offset']),1)}
full={(a,j,i,k) for a in range(2) for j in range(3) for i,(k,rank) in oc.items() if rank==1}
assert want==full and len(want)==6 and {key(r) for r in new}==want and len(new)==6
assert all(r['certificate']==after.parent.name for r in new)
print('All six original zero-profile hypotheses covered.')
