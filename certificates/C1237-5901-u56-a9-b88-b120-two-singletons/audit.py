#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1]);rd=lambda n:list(csv.DictReader((d/n).open(),delimiter='\t'))
f,o=rd('higher-fast.tsv'),rd('higher-oracle.tsv');s=rd('higher.tsv');fields=('rank','kept_offset','placements','union_size','status')
assert len(s)==len(f)==len(o)==12
assert all((x['rank'],x['kept_offset'])==(y['rank'],y['kept_offset']) and y['status']=='excluded'and all(y[k]==z[k]for k in fields)for x,y,z in zip(s,f,o))
f,o=rd('pair-fast.tsv'),rd('pair-oracle.tsv');assert f==o and len(f)==16 and all(x['status']=='excluded'for x in f)
assert sum(int(x['pair_checks'])for x in f)==544320 and sum(int(x['disjoint_pairs'])for x in f)==182
assert {(int(x['b_rank']),int(x['b_offset']),int(x['c_rank']))for x in f}=={(b,bo,c)for (b,bo) in [(88,14943789),(88,15056849),(120,9860120),(120,13313218),(120,13473160),(120,14534714)]for c in ({102,127}if b==88 else {127,128,129})}
print('All six remaining B words fail every feasible multiplicity; both outside-rank modes excluded.')
