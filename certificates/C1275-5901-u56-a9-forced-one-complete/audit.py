#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,itertools,sys
p=Path(sys.argv[1]);meta=Path(sys.argv[2]);phase=sys.argv[3]
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]))
size=lambda r:30+11*rank[r-1][0]-6*rank[r-1][1]+5*rank[r-1][2];count=lambda r:rank[r-1][-1]
rd=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
def digest(n):return hashlib.sha256((p/n).read_bytes()).hexdigest()
def write(n,h,rows):
 with (p/n).open('w')as f:
  print(h,file=f)
  for x in sorted(rows):print(*x,sep='\t',file=f)
def exact(name,n,h):
 f,o=rd(name+'-fast.tsv'),rd(name+'-oracle.tsv')
 assert len(f)==len(o)==n
 if name=='bc':
  keys=('b_rank','b_offset','c_rank','status');assert [{k:x[k]for k in keys}for x in f]==[{k:x[k]for k in keys}for x in o]
 else:assert f==o and digest(name+'-fast.tsv')==digest(name+'-oracle.tsv')==h
 print(name,len(f),digest(name+'-fast.tsv'),digest(name+'-oracle.tsv'))
 assert all(x['status']in ('possible','excluded')for x in f)
 return f
t=collections.defaultdict(list)
for x in rd('tuples.tsv'):t[int(x['b_rank'])].append(tuple(int(x[k])for k in 'cdef'))
f=exact('bc',40,'9ae981776d96a8b98b8ba24fb3205f8e87e412c377196154647e9e04e30af')
by=collections.defaultdict(dict)
for x in f:by[int(x['b_rank']),int(x['b_offset'])][int(x['c_rank'])]=x['status']
assert len(by)==15 and all(x['status']=='possible'for x in f)
res=[]
for (b,bo),cs in by.items():
 assert set(cs)=={r for row in t[b]for r in row}
 res.extend((b,bo,*row)for row in t[b]if all(cs[c]!='excluded'for c in row))
assert len(res)==21
write('triple-residual.tsv','b_rank\tb_offset\tc\td\te\tf',res)
pairs={(b,bo,r,s)for b,bo,*row in res for r,s in itertools.combinations(row,2)};assert len(pairs)==50
write('triple-pairs.tsv','b_rank\tb_offset\tc_rank\td_rank',pairs)
if phase=='bc':sys.exit()
f=exact('triple',50,'c6a36380027d7254cfece1b94d533facd6cfcd2aa753f755101729fb6fd2e1bc')
F={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank')):x['status']for x in f};assert set(F)==pairs
left=[(b,bo,*row)for b,bo,*row in res if all(F[b,bo,r,s]!='excluded'for r,s in itertools.combinations(row,2))]
assert len(left)==15
write('quad-residual.tsv','b_rank\tb_offset\tc\td\te\tf',left)
choose=lambda row:max(set(itertools.combinations(row,3)),key=lambda k:(sum(size(r)for r in k),-count(k[0])*count(k[1])*count(k[2]),k))
quad={(b,bo,*choose(row))for b,bo,*row in left};assert len(quad)==15
write('quad-pilot.tsv','b_rank\tb_offset\tc_rank\td_rank\te_rank',quad)
if phase=='triple':sys.exit()
f=exact('quad',15,'fbd131b5a14ca8c94c3bc3f5a62b27d0616ec9a997ca3e9582172b1c5a5e70fa')
F={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank')):x['status']for x in f};assert set(F)==quad
last=[(b,bo,*row)for b,bo,*row in left if F[b,bo,*choose(row)]!='excluded']
assert not last
print('All 15 B words and all five forced-one A9 modes excluded.')
