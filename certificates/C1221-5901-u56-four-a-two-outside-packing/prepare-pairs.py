#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections
bank,meta,index,counts,folder=map(Path,sys.argv[1:])
ranks=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(x[:3]):i+1 for i,x in enumerate(ranks)};assert len(ranks)==994
cnt={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader(counts.open(),delimiter='\t')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a in (7,9):
 scope={b for (aa,b),r in cnt.items()if aa==a and r['possible_counts']=='4'}
 if a==9:scope&={173,253,254,261,286,326,327,563}
 assert len(scope)==(25 if a==7 else 8)
 sel=[r for r in rd(folder/f'a{a}-selected.tsv')if int(r['rank'])in scope]
 assert len(sel)==(715 if a==7 else 803)
 out=folder/f'a{a}-scope.tsv'
 with out.open('w')as f:
  w=csv.DictWriter(f,fieldnames=list(sel[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(sel)
