from pathlib import Path
import csv,sys
p=Path(sys.argv[1]);s=[x for x in csv.DictReader((p/'a9-selected.tsv').open(),delimiter='\t')if int(x['rank'])in (265,279,295)]
assert len(s)==102 and all(int(x['min_a'])==3 for x in s)
with (p/'scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(s[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(s)
