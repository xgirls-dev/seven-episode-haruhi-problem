#!/usr/bin/env python3
from pathlib import Path
import csv,sys
p=Path(sys.argv[1]);here=Path(__file__).resolve().parent
keys={(int(x['rank']),int(x['offset']))for x in csv.DictReader((here/'scope-keys.tsv').open(),delimiter='\t')};assert len(keys)==44
counts={(int(x['a_rank']),int(x['b_rank'])):list(map(int,x['possible_counts'].split(',')))for x in csv.DictReader((p/'counts.tsv').open(),delimiter='\t')}
s=[x for x in csv.DictReader((p/'a7-selected.tsv').open(),delimiter='\t')if (int(x['rank']),int(x['kept_offset']))in keys]
assert len(s)==44 and {(int(x['rank']),int(x['kept_offset']))for x in s}==keys
rows=[]
for x in s:
 cs=counts[7,int(x['rank'])];assert cs in ([2,3],[2,3,4])
 for m in cs:z=dict(x);z['min_a']=m;rows.append(z)
with (p/'scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
