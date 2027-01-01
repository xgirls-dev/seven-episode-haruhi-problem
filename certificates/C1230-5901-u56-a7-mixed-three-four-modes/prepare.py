#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1]);counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((d/'counts.tsv').open(),delimiter='\t')}
bset={89,90,93,145,146,147,163,175,179,199,226,238}
assert all(counts[7,b]['possible_counts']=='3,4'for b in bset)
rows=[r for r in csv.DictReader((d/'a7-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset];assert len(rows)==128
with (d/'a7-scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
