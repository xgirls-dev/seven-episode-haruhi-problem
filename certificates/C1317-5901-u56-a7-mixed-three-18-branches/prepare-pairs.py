#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections
bank,meta,index,counts,folder=map(Path,sys.argv[1:])
ranks=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(x[:3]):i+1 for i,x in enumerate(ranks)};assert len(ranks)==994
cnt={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader(counts.open(),delimiter='\t')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
here=Path(__file__).resolve().parent
keys={(int(x['rank']),int(x['offset']))for x in rd(here/'scope-keys.tsv')};assert len(keys)==18
sel=[x for x in rd(folder/'a7-selected.tsv')if (int(x['rank']),int(x['kept_offset']))in keys]
assert len(sel)==18 and all(cnt[7,int(x['rank'])]['possible_counts']in ('1,2,3','1,2,3,4')for x in sel)
for x in sel:x['min_a']=3
with (folder/'a7-scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(sel[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(sel)
