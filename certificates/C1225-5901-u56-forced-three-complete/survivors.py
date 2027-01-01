#!/usr/bin/env python3
from pathlib import Path
import csv,collections,sys
d=Path(sys.argv[1])
def rd(f):
 with f.open()as x:return list(csv.DictReader(x,delimiter='\t'))
for a,n,m in[(7,38,56),(9,19,49)]:
 f=rd(d/f'a{a}-pair-fast.tsv');o=rd(d/f'a{a}-pair-oracle.tsv');key=lambda r:(int(r['b_rank']),int(r['b_offset']),int(r['c_rank']))
 O={key(r):r for r in o};by=collections.defaultdict(dict)
 for r in f:
  k=key(r);assert O[k]['status']==r['status'];by[k[:2]][k[2]]=r['status']
 cp=collections.defaultdict(list)
 for r in rd(d/f'a{a}-rank-pairs.tsv'):cp[int(r['b_rank'])].append((int(r['c_rank']),int(r['d_rank'])))
 rows=[];keys=set()
 for (b,bo),v in sorted(by.items()):
  for c,dd in cp[b]:
   if v[c]!='excluded'and v[dd]!='excluded':rows.append((b,bo,c,dd));keys.add((b,bo))
 assert len(rows)==m and len(keys)==n
 with (d/f'a{a}-survivors.tsv').open('w')as g:
  print('b_rank\tb_offset\tc_rank\td_rank',file=g)
  for r in rows:print(*r,sep='\t',file=g)
 print('A',a,'remaining B words',n,'residual rank pair instances',m)
