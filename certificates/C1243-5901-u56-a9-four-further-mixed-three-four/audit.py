#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,sys
d=Path(sys.argv[1])
def rd(n):
 with (d/n).open()as f:return list(csv.DictReader(f,delimiter='\t'))
f=d/'a9-4-fast.tsv';o=d/'a9-4-oracle.tsv'
assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='a0d97dabf2ac96134b7f86a8a8c75fb8cc76e1f7c24592699e996cff0de43846'
four={(int(r['b_rank']),int(r['b_offset'])):r for r in rd(f.name)}
assert len(four)==76 and all(r['status']=='excluded'for r in four.values()) and sum(int(r['pair_checks'])for r in four.values())==2594854080 and sum(int(r['disjoint_pairs'])for r in four.values())==5080
rs=rd('a9-3-fast.tsv');os=rd('a9-3-oracle.tsv');key=lambda r:(int(r['b_rank']),int(r['b_offset']),int(r['c_rank']))
F={key(r):r for r in rs};O={key(r):r for r in os}
assert F.keys()==O.keys()and len(F)==2784
exact=set()
for k,r in F.items():
 s=O[k];assert r['status']==s['status']and r['status']in ('possible','excluded')
 if r['status']=='excluded':assert all(r[x]==s[x]for x in r if x!='pack_nodes');exact.add(k)
assert len(exact)==2464 and sum(int(F[k]['pair_checks'])for k in exact)==825037920 and sum(int(F[k]['disjoint_pairs'])for k in exact)==252774
cp=collections.defaultdict(list)
for r in rd('a9-rank-pairs.tsv'):cp[int(r['b_rank'])].append((int(r['c_rank']),int(r['d_rank'])))
by=collections.defaultdict(set)
for (b,bo,c)in F:by[b,bo].add(c)
assert set(by)==set(four)
for (b,bo),cs in by.items():
 assert cs=={r for pair in cp[b]for r in pair}
 assert all((b,bo,c)in exact or (b,bo,dd)in exact for c,dd in cp[b])
print('Every one of 76 residual B words fails both count-three and count-four; all 4 modes excluded.')
