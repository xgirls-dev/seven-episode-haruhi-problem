#!/usr/bin/env python3
from pathlib import Path
import csv,collections,sys
p=Path(sys.argv[1]);rd=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
tuples=collections.defaultdict(list)
for x in rd('tuples.tsv'):tuples[int(x['b_rank']),int(x['m'])].append(tuple(map(int,x['ranks'].split(','))))
closed=collections.defaultdict(set);allkeys=set()
for m,n,nex,checks,disj in ((2,422,176,9344160,124),(3,1740,1618,292249440,8480),(4,48,48,89953920,0)):
 f,o=rd(f'm{m}-fast.tsv'),rd(f'm{m}-oracle.tsv');assert len(f)==len(o)==n
 assert all(a['status']==b['status'] and a['status']in ('possible','excluded')and (a['status']!='excluded'or all(a[k]==b[k]for k in a if k!='pack_nodes'))for a,b in zip(f,o))
 ex=[r for r in f if r['status']=='excluded'];assert len(ex)==nex and sum(int(r['pair_checks'])for r in ex)==checks and sum(int(r['disjoint_pairs'])for r in ex)==disj
 by=collections.defaultdict(dict)
 for r in f:
  b,bo=int(r['b_rank']),int(r['b_offset']);c=int(r['c_rank'])if m!=4 else 0;assert c not in by[b,bo];by[b,bo][c]=r['status']
 assert len(by)==48
 if not allkeys:allkeys=set(by)
 else:assert allkeys==set(by)
 for (b,bo),cs in by.items():
  if m==4:
   assert cs=={0:'excluded'};closed[b,bo].add(m)
  else:
   assert set(cs)=={r for t in tuples[b,m]for r in t}
   if all(any(cs[r]=='excluded'for r in t)for t in tuples[b,m]):closed[b,bo].add(m)
result={k for k,v in closed.items()if v=={2,3,4}}
assert len(result)==32 and collections.Counter(b for b,bo in result)=={84:4,85:4,86:4,87:4,88:4,120:4,160:2,174:6}
print('32 distinct alternate words excluded; five complete B modes and three partial modes.')
