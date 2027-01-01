#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,itertools,sys
p=Path(sys.argv[1]);phase=sys.argv[2];r=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
def digest(n):return hashlib.sha256((p/n).read_bytes()).hexdigest()
t=collections.defaultdict(list)
for x in r('rank-tuples.tsv'):t[int(x['b_rank'])].append(tuple(int(x[k])for k in ('c_rank','d_rank','e_rank')))
f,o=r('bc-fast.tsv'),r('bc-oracle.tsv');assert len(f)==len(o)==143
assert all(a['status']==b['status'] and a['status'] in ('excluded','possible') and (a['status']!='excluded'or all(a[k]==b[k]for k in a if k!='pack_nodes'))for a,b in zip(f,o))
assert digest('bc-fast.tsv')=='a6e7cde22f0ced96ea8e2a215eaf27988ad3d44fef656e312c80f561b20b22dc' and digest('bc-oracle.tsv')=='49d0e9d4c65869381ddc4968523f8d4286c057dcd07152b411241d846b387f22'
bc=collections.defaultdict(dict)
for x in f:bc[int(x['b_rank']),int(x['b_offset'])][int(x['c_rank'])]=x['status']
assert len(bc)==45
ex=[x for x in f if x['status']=='excluded'];assert len(ex)==2 and sum(int(x['pair_checks'])for x in ex)==80640 and sum(int(x['disjoint_pairs'])for x in ex)==4
res=[]
for (b,bo),cs in bc.items():
 assert set(cs)=={c for row in t[b]for c in row}
 res.extend((b,bo,*row)for row in t[b]if all(cs[c]!='excluded'for c in row))
assert len(res)==87 and len({(b,bo)for b,bo,*_ in res})==43
with (p/'triple-residual.tsv').open('w')as f:
 print('b_rank\tb_offset\tc_rank\td_rank\te_rank',file=f)
 for row in res:print(*row,sep='\t',file=f)
assert digest('triple-residual.tsv')=='ebea24c55e19a02ea6b4cb9036712461be17af9f44e78388b1ceb206e7a8ea02'
pairs={(b,bo,r,s)for b,bo,c,d,e in res for r,s in itertools.combinations((c,d,e),2)}
assert len(pairs)==159 and len({(r,s)for b,bo,r,s in pairs})==15
with (p/'triple-pairs.tsv').open('w')as f:
 print('b_rank\tb_offset\tc_rank\td_rank',file=f)
 for row in sorted(pairs):print(*row,sep='\t',file=f)
assert digest('triple-pairs.tsv')=='979cae70f21b2c4a2bac52bbbc58ed6c0c8853c120bf4be26d324e01ac6801d1'
if phase=='prepare':print('Two B words excluded; all 87 residual resource tuples reduce to 159 pair checks.');sys.exit()
f,o=r('triple-fast.tsv'),r('triple-oracle.tsv');assert f==o and len(f)==159 and digest('triple-fast.tsv')==digest('triple-oracle.tsv')=='8c6c3d6958cfe18167f716b152328f7c9f603d7c4d96f13dd4f2a55ffeacc4ce'
key=lambda x:tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank'))
assert {key(x)for x in f}==pairs
states={key(x):x['status']for x in f};assert all(v in ('excluded','possible')for v in states.values())
assert all(any(states[b,bo,r,s]=='excluded'for r,s in itertools.combinations((c,d,e),2))for b,bo,c,d,e in res)
u={(x['c_rank'],x['d_rank']):x for x in f};ex=[x for x in f if x['status']=='excluded']
assert len(u)==15 and sum(int(x['cd_checks'])for x in u.values())==15372000 and sum(int(x['cd_disjoint'])for x in u.values())==7890 and sum(int(x['cd_unions'])for x in u.values())==3724
assert len(ex)==117 and sum(int(x['triple_checks'])for x in ex)==119327040 and sum(int(x['triple_disjoint'])for x in ex)==3756
print('All 45 B words and five forced-two A7 outside rank modes are excluded.')
