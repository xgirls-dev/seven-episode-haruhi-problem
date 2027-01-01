#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,sys
d=Path(sys.argv[1])
def rd(n):
 with (d/n).open()as f:return list(csv.DictReader(f,delimiter='\t'))
f=d/'a7-4-fast.tsv';o=d/'a7-4-oracle.tsv'
assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='4db261e789628bb86837153d9691b886a662f93e2d30613271f80aa61c0f19e0'
four={(int(r['b_rank']),int(r['b_offset'])):r for r in rd(f.name)}
assert len(four)==333 and all(r['status']=='excluded'for r in four.values()) and sum(int(r['pair_checks'])for r in four.values())==431514720 and sum(int(r['disjoint_pairs'])for r in four.values())==14
rs=rd('a7-3-fast.tsv');os=rd('a7-3-oracle.tsv');key=lambda r:(int(r['b_rank']),int(r['b_offset']),int(r['c_rank']))
F={key(r):r for r in rs};O={key(r):r for r in os}
assert F.keys()==O.keys()and len(F)==3880
exact=set()
for k,r in F.items():
 s=O[k];assert r['status']==s['status']and r['status']in ('possible','excluded')
 if r['status']=='excluded':assert all(r[x]==s[x]for x in r if x!='pack_nodes');exact.add(k)
assert len(exact)==3201 and sum(int(F[k]['pair_checks'])for k in exact)==754225920 and sum(int(F[k]['disjoint_pairs'])for k in exact)==35694
cp=collections.defaultdict(list)
for r in rd('a7-rank-pairs.tsv'):cp[int(r['b_rank'])].append((int(r['c_rank']),int(r['d_rank'])))
by=collections.defaultdict(set)
for (b,bo,c)in F:by[b,bo].add(c)
assert set(by)==set(four)
residual=[]
for (b,bo),cs in by.items():
 assert cs=={r for pair in cp[b]for r in pair}
 for c,dd in sorted(cp[b]):
  if (b,bo,c)not in exact and (b,bo,dd)not in exact:residual.append((b,bo,c,dd))
assert len(residual)==43 and len({(b,bo)for b,bo,c,dd in residual})==25 and len({(c,dd)for b,bo,c,dd in residual})==11
with (d/'a7-triple-residual.tsv').open('w')as f:
 print('b_rank\tb_offset\tc_rank\td_rank',file=f)
 for row in residual:print(*row,sep='\t',file=f)
if sys.argv[2]=='prepare':
 print('All 333 count-four cases and all but 43 count-three residual cases verified.')
else:
 f=d/'a7-triple-fast.tsv';o=d/'a7-triple-oracle.tsv'
 assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='2c3ebb737ca06c2cbca985675853cb6d4ab425f1f54dca2ff984bf870bff8338'
 r=rd(f.name);assert len(r)==43 and all(x['status']=='excluded'for x in r)
 assert {(int(x['b_rank']),int(x['b_offset']),int(x['c_rank']),int(x['d_rank']))for x in r}==set(residual)
 u={(x['c_rank'],x['d_rank']):x for x in r}
 assert sum(int(x['cd_checks'])for x in u.values())==236885040 and sum(int(x['cd_disjoint'])for x in u.values())==52723 and sum(int(x['cd_unions'])for x in u.values())==5630
 assert sum(int(x['triple_checks'])for x in r)==91828800 and sum(int(x['triple_disjoint'])for x in r)==48
 print('All 333 residual B words excluded by both independent implementations.')
