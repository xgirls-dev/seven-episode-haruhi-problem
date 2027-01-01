#!/usr/bin/env python3
from pathlib import Path
import csv,collections,itertools,sys
p=Path(sys.argv[1]);phase=sys.argv[2];rd=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
s,f,o=rd('scope.tsv'),rd('scope-fast.tsv'),rd('scope-oracle.tsv')
fields=('rank','kept_offset','placements','union_size','status')
assert len(s)==len(f)==len(o) and all(all(x[k]==y[k]for k in fields)for x,y in zip(f,o))
allm=collections.defaultdict(set);closed=collections.defaultdict(set);active=collections.defaultdict(set)
for x,y in zip(s,f):
 b,bo,m=int(x['rank']),int(x['kept_offset']),int(x['min_a'])
 assert (b,bo)==(int(y['rank']),int(y['kept_offset'])) and y['status']in ('possible','excluded')
 allm[b,bo].add(m)
 if y['status']=='excluded':closed[b,bo].add(m)
 else:active[m].add((b,bo))
assert len(allm)==15
t=collections.defaultdict(list)
for x in rd('tuples.tsv'):t[int(x['b_rank']),int(x['m'])].append(tuple(map(int,x['ranks'].split(','))))
res={}
for m in (2,3,4):
 f,o=rd(f'm{m}-fast.tsv'),rd(f'm{m}-oracle.tsv');assert len(f)==len(o)
 assert all(a['status']==b['status']and a['status']in ('excluded','possible')and(a['status']!='excluded'or all(a[k]==b[k]for k in a if k!='pack_nodes'))for a,b in zip(f,o))
 by=collections.defaultdict(dict)
 for x in f:
  b,bo=int(x['b_rank']),int(x['b_offset']);c=int(x['c_rank'])if m!=4 else 0
  assert c not in by[b,bo];by[b,bo][c]=x['status']
 assert set(by)==active[m]
 for (b,bo),cs in by.items():
  if m==4:
   assert cs=={0:'excluded'};closed[b,bo].add(m)
  else:
   assert set(cs)=={r for row in t[b,m]for r in row}
   left=[row for row in t[b,m]if all(cs[r]!='excluded'for r in row)]
   if not left:closed[b,bo].add(m)
   else:res[b,bo,m]=left
quads=set()
for m in (2,3):
 pairs={(b,bo,r,s)for (b,bo,mm),rows in res.items()if mm==m for row in rows for r,s in itertools.combinations(row,2)}
 with (p/f'triple{m}.tsv').open('w')as f:
  print('b_rank\tb_offset\tc_rank\td_rank',file=f)
  for row in sorted(pairs):print(*row,sep='\t',file=f)
 if phase=='prepare':continue
 f,o=rd(f'triple{m}-fast.tsv'),rd(f'triple{m}-oracle.tsv');assert f==o
 assert {tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank'))for x in f}==pairs
 assert all(x['status'] in ('excluded','possible')for x in f)
 bad={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank'))for x in f if x['status']=='excluded'}
 for (b,bo,mm),rows in res.items():
  if mm==m:
   left=[row for row in rows if all((b,bo,r,s) not in bad for r,s in itertools.combinations(row,2))]
   if left:
    assert m==2 and all(len(row)==3 for row in left)
    quads.update((b,bo,*row)for row in left)
   else:closed[b,bo].add(m)
if phase=='prepare':
 print('Selected residual tuples and pair-of-outside ranks reconstructed.');sys.exit()
assert len(quads)==15
with (p/'quad.tsv').open('w')as f:
 print('b_rank\tb_offset\tc_rank\td_rank\te_rank',file=f)
 for row in sorted(quads):print(*row,sep='\t',file=f)
if phase=='quad':sys.exit()
f,o=rd('quad-fast.tsv'),rd('quad-oracle.tsv');assert f==o and len(f)==15 and all(x['status']=='excluded'for x in f)
assert {tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank'))for x in f}==quads
for b,bo,*_ in quads:closed[b,bo].add(2)
assert all(closed[k]==ms for k,ms in allm.items())
print('All 15 selected B words excluded at every feasible multiplicity.')
