from pathlib import Path
import csv,itertools,collections,sys
p,meta=map(Path,sys.argv[1:3]);phase=sys.argv[3];rd=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));size=lambda r:30+11*rank[r-1][0]-6*rank[r-1][1]+5*rank[r-1][2];count=lambda r:rank[r-1][-1]
choose=lambda row:max(set(itertools.combinations(row,3)),key=lambda k:(sum(size(r)for r in k),-count(k[0])*count(k[1])*count(k[2]),k))
s,f,o=rd('scope.tsv'),rd('scope-fast.tsv'),rd('scope-oracle.tsv');assert len(s)==len(f)==len(o)==20
fields=('rank','kept_offset','placements','union_size','status')
assert all(all(x[k]==y[k]for k in fields)and x['status']in ('possible','excluded')for x,y in zip(f,o))
active=collections.defaultdict(set);full=collections.defaultdict(set);closed=collections.defaultdict(set)
for x,y in zip(s,f):
 b,bo,m=int(x['rank']),int(x['kept_offset']),int(x['min_a']);assert (b,bo)==(int(y['rank']),int(y['kept_offset']))
 full[b,bo].add(m)
 if y['status']=='possible':active[m].add((b,bo))
 else:closed[b,bo].add(m)
assert len(full)==10 and all(x=={1,2}for x in full.values())
t=collections.defaultdict(list)
for x in rd('tuples.tsv'):t[int(x['b_rank']),int(x['m'])].append(tuple(map(int,x['ranks'].split(','))))
for m in (1,2):
 f,o=rd(f'm{m}-fast.tsv'),rd(f'm{m}-oracle.tsv')
 assert len(f)==len(o)and all(x['status']==y['status']and x['status']in ('excluded','possible')and (x['status']!='excluded'or all(x[k]==y[k]for k in x if k!='pack_nodes'))for x,y in zip(f,o))
 cs=collections.defaultdict(dict)
 for x in f:
  b,bo,c=(int(x[k])for k in ('b_rank','b_offset','c_rank'));assert c not in cs[b,bo];cs[b,bo][c]=x['status']
 assert set(cs)==active[m]
 left=[]
 for (b,bo),z in cs.items():
  assert set(z)=={r for u in t[b,m]for r in u}
  ll=[u for u in t[b,m]if all(z[r]!='excluded'for r in u)]
  if not ll:closed[b,bo].add(m)
  left.extend((b,bo,*u)for u in ll)
 triples={(b,bo,c,d)for b,bo,*u in left for c,d in itertools.combinations(u,2)}
 with (p/f'triple{m}.tsv').open('w')as f:
  print('b_rank\tb_offset\tc_rank\td_rank',file=f)
  for x in sorted(triples):print(*x,sep='\t',file=f)
 if phase=='pair':continue
 f,o=rd(f'triple{m}-fast.tsv'),rd(f'triple{m}-oracle.tsv');assert f==o and len(f)==len(triples)
 z={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank')):x['status']for x in f};assert set(z)==triples and all(v in ('excluded','possible')for v in z.values())
 left=[(b,bo,*u)for b,bo,*u in left if all(z[b,bo,c,d]!='excluded'for c,d in itertools.combinations(u,2))]
 quad={(b,bo,*choose(u))for b,bo,*u in left}
 with (p/f'quad{m}.tsv').open('w')as f:
  print('b_rank\tb_offset\tc_rank\td_rank\te_rank',file=f)
  for x in sorted(quad):print(*x,sep='\t',file=f)
 if phase=='triple':continue
 f,o=rd(f'quad{m}-fast.tsv'),rd(f'quad{m}-oracle.tsv');assert f==o and len(f)==len(quad)
 assert {tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank'))for x in f}==quad and all(x['status']in ('excluded','possible')for x in f)
 z={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank')):x['status']for x in f}
 final=[(b,bo,*u)for b,bo,*u in left if z[b,bo,*choose(u)]!='excluded']
 if m==2:assert not final
 else:
  quint={(b,bo,*choose(u),*(collections.Counter(u)-collections.Counter(choose(u))).elements())for b,bo,*u in final}
  assert len(quint)==8
  with (p/'quint.tsv').open('w')as f:
   print('b_rank\tb_offset\tc_rank\td_rank\te_rank\tf_rank',file=f)
   for q in sorted(quint):print(*q,sep='\t',file=f)
  if phase=='quint':
   f,o=rd('quint-fast.tsv'),rd('quint-oracle.tsv');assert f==o and len(f)==len(quint) and all(x['status']=='excluded'for x in f)
   assert {tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank','f_rank'))for x in f}==quint
 for k in full:closed[k].add(m)
if phase=='quint':assert all(closed[k]==v for k,v in full.items());print('Every feasible multiplicity of all 10 words excluded.')
