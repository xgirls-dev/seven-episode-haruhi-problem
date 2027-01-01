#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1])
cnt={(x['a_rank'],x['b_rank']):list(map(int,x['possible_counts'].split(','))) for x in csv.DictReader((d/'counts.tsv').open(),delimiter='\t')}
fields=['rank','kept_offset','placements','union_size','status']
for a,n in ((7,1217),(9,1705)):
 r=lambda f:list(csv.DictReader((d/f).open(),delimiter='\t'))
 f,o=r(f'a{a}-fast.tsv'),r(f'a{a}-oracle.tsv')
 assert len(f)==len(o) and all(all(x[k]==y[k]for k in fields)for x,y in zip(f,o))
 key=lambda x:(x['rank'],x['kept_offset'])
 F={key(x):x for x in f};sel=r(f'a{a}-selected.tsv')
 assert len(sel)==len(F) and {key(x)for x in sel}==set(F)
 rows=[]
 for x in sel:
  c=cnt[str(a),x['rank']]
  assert int(x['min_a'])==min(c)
  if F[key(x)]['status']!='possible' or min(c)>2:continue
  for m in c[1:]:
   z=dict(x);z['min_a']=m;rows.append(z)
 assert len(rows)==n
 with (d/f'a{a}-higher.tsv').open('w')as out:
  w=csv.DictWriter(out,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
