#!/usr/bin/env python3
from pathlib import Path
import csv,sys
d=Path(sys.argv[1]);counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((d/'counts.tsv').open(),delimiter='\t')}
bset={143,177,190,191,192,196,237,240,246,247,256,258,264,293,301}
assert all(counts[7,b]['possible_counts']=='3,4'for b in bset)
rows=[r for r in csv.DictReader((d/'a7-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset];assert len(rows)==333
with (d/'a7-scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
