#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1]);rd=lambda n:list(csv.DictReader((d/n).open(),delimiter='\t'))
f,o=rd('higher-fast.tsv'),rd('higher-oracle.tsv');s=rd('higher.tsv');fields=('rank','kept_offset','placements','union_size','status')
assert len(s)==len(f)==len(o)==6
assert all((x['rank'],x['kept_offset'])==(y['rank'],y['kept_offset']) and y['status']=='excluded'and all(y[k]==z[k]for k in fields)for x,y,z in zip(s,f,o))
f,o=rd('pair-fast.tsv'),rd('pair-oracle.tsv');assert f==o and len(f)==8 and all(x['status']=='excluded'for x in f)
assert sum(int(x['pair_checks'])for x in f)==131040 and sum(int(x['disjoint_pairs'])for x in f)==366
assert {(int(x['b_rank']),int(x['b_offset']),int(x['c_rank']))for x in f}=={(45,11681873,62),(45,13741527,62),(50,10057888,59),(50,10057888,60),(50,10057888,70),(50,10669423,59),(50,10669423,60),(50,10669423,70)}
print('All four B words fail every feasible multiplicity; two complete outside-rank modes excluded.')
