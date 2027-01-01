#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1]);counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((d/'counts.tsv').open(),delimiter='\t')}
bset={159,161,215,226}
assert all(counts[9,b]['possible_counts']=='3,4'for b in bset)
rows=[r for r in csv.DictReader((d/'a9-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset];assert len(rows)==58
with (d/'a9-scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
