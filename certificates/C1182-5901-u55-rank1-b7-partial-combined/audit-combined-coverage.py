#!/usr/bin/env python3
"""Verify exact direct + separately proved third-rank coverage, with disjoint keys."""
import csv,sys,hashlib
from pathlib import Path
census,ledger,nested,manifest,repo=map(Path,sys.argv[1:6]);family=sys.argv[6];second=int(sys.argv[7]);allow_partial='--partial' in sys.argv[8:]
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def read(f):
 with f.open() as stream:return list(csv.DictReader(stream,delimiter='\t'))
lines=census.read_text().splitlines();meta={int(t[1]):(int(t[2]),int(t[6])) for l in lines[6:] for t in [l.split()]};assert len(meta)==int(lines[5].split()[-1]) and all(rank>second for _,rank in meta.values())
expected={(a,j,i) for a in range(2) for j in range(3) for i in meta}
def key(row):
 a,j,i,k=(int(row[x]) for x in ('pattern','position','root','kept_offset'));assert (a,j,i) in expected and meta[i][0]==k
 return a,j,i
ranks={}
for row in read(manifest):
 rank=int(row['third_rank']);cert=row['certificate'];assert Path(cert).name==cert and f'{family}-b{second}-triple-c{rank}' in cert and rank>second and rank not in ranks
 p=repo/'certificates'/cert;assert (p/'new-third-ranks.txt').read_text().strip()==str(rank) and sha(p/'SHA256SUMS')==row['manifest_sha256']
 for line in (p/'SHA256SUMS').read_text().splitlines():
  digest,name=line.split();assert Path(name).name==name and sha(p/name)==digest
 ranks[rank]=cert
direct={}
for row in read(ledger):
 k=key(row);v=[int(row[f'depth_{i}']) for i in range(1,7)];assert v[0]==1 and v[-1]==0 and min(v)>=0 and k not in direct and meta[k[2]][1] not in ranks
 direct[k]=tuple(v)
covered={}
for row in read(nested):
 k=key(row);rank=int(row['third_rank']);assert meta[k[2]][1]==rank and rank in ranks and row['certificate']==ranks[rank] and k not in covered
 covered[k]=rank
assert set(covered)=={k for k in expected if meta[k[2]][1] in ranks} and not (set(direct)&set(covered))
remaining=expected-set(direct)-set(covered)
assert allow_partial or not remaining
if allow_partial:
 rows=read(Path(sys.argv[9]));seen={}
 for row in rows:
  k=key(row);rank=int(row['third_rank']);assert rank==meta[k[2]][1] and k not in seen;seen[k]=rank
 assert set(seen)==remaining
print(f'Exact paired direct {len(direct)}, nested rank exclusions {len(covered)}, remaining {len(remaining)} of {len(expected)}')
