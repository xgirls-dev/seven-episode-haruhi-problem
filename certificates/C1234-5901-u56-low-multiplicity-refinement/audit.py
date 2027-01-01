#!/usr/bin/env python3
from pathlib import Path
import csv,collections,sys
d=Path(sys.argv[1]);fields=['rank','kept_offset','placements','union_size','status']
for a,n,expected in ((7,1217,{2:4,3:10,4:22}),(9,1705,{2:4,3:72,4:162})):
 r=lambda f:list(csv.DictReader((d/f).open(),delimiter='\t'))
 s,f,o=r(f'a{a}-higher.tsv'),r(f'a{a}-higher-fast.tsv'),r(f'a{a}-higher-oracle.tsv')
 assert len(s)==len(f)==len(o)==n
 key=lambda x:(x['rank'],x['kept_offset'])
 assert len({(key(x),x['min_a'])for x in s})==n
 assert all(key(x)==key(y)==key(z) and all(y[k]==z[k]for k in fields) and y['status']in ('possible','excluded')for x,y,z in zip(s,f,o))
 counts=collections.Counter(int(x['min_a'])for x,y in zip(s,f)if y['status']=='excluded')
 assert dict(counts)==expected
 print('A',a,'higher-multiplicity tests',n,'excluded',dict(counts))
