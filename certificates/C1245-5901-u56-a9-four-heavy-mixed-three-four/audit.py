#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,sys
d=Path(sys.argv[1])
def rd(n):
 with (d/n).open()as f:return list(csv.DictReader(f,delimiter='\t'))
f=d/'a9-4-fast.tsv';o=d/'a9-4-oracle.tsv'
assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='23d785488aadfb43d1de923965f71c43c4fe2e7b53c9d166043cb3945f83bd08'
four={(int(r['b_rank']),int(r['b_offset'])):r for r in rd(f.name)}
assert len(four)==61 and all(r['status']=='excluded'for r in four.values()) and sum(int(r['pair_checks'])for r in four.values())==9889402320 and sum(int(r['disjoint_pairs'])for r in four.values())==24496
rs=rd('a9-3-fast.tsv');os=rd('a9-3-oracle.tsv');key=lambda r:(int(r['b_rank']),int(r['b_offset']),int(r['c_rank']))
F={key(r):r for r in rs};O={key(r):r for r in os}
assert F.keys()==O.keys()and len(F)==4471
exact=set()
for k,r in F.items():
 s=O[k];assert r['status']==s['status']and r['status']in ('possible','excluded')
 if r['status']=='excluded':assert all(r[x]==s[x]for x in r if x!='pack_nodes');exact.add(k)
assert len(exact)==4042 and sum(int(F[k]['pair_checks'])for k in exact)==2702997360 and sum(int(F[k]['disjoint_pairs'])for k in exact)==744522
cp=collections.defaultdict(list)
for r in rd('a9-rank-pairs.tsv'):cp[int(r['b_rank'])].append((int(r['c_rank']),int(r['d_rank'])))
by=collections.defaultdict(set)
for (b,bo,c)in F:by[b,bo].add(c)
assert set(by)==set(four)
for (b,bo),cs in by.items():
 assert cs=={r for pair in cp[b]for r in pair}
 assert all((b,bo,c)in exact or (b,bo,dd)in exact for c,dd in cp[b])
print('Every one of 61 residual B words fails both count-three and count-four; all 4 modes excluded.')
