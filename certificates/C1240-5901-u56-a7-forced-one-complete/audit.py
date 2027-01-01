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
 assert f==o and len(f)==n and digest(name+'-fast.tsv')==digest(name+'-oracle.tsv')==h
 assert all(x['status']in ('possible','excluded')for x in f)
 return f
t=collections.defaultdict(list)
for x in rd('tuples.tsv'):t[int(x['b_rank'])].append(tuple(int(x[k])for k in 'cdef'))
f=exact('bc',257,'4433ab014065c72539eef2339235001fb6e0ee2b0fc4da7e4c38a2288b01b0f8')
by=collections.defaultdict(dict)
for x in f:by[int(x['b_rank']),int(x['b_offset'])][int(x['c_rank'])]=x['status']
assert len(by)==34 and all(x['status']=='possible'for x in f)
res=[]
for (b,bo),cs in by.items():
 assert set(cs)=={r for row in t[b]for r in row}
 res.extend((b,bo,*row)for row in t[b]if all(cs[c]!='excluded'for c in row))
assert len(res)==245
write('triple-residual.tsv','b_rank\tb_offset\tc\td\te\tf',res)
assert digest('triple-residual.tsv')=='0f0146e01fcb77bc4fbe101dd31cc0f4d7aee8c058041a1f664bb242ea5480f0'
pairs={(b,bo,r,s)for b,bo,*row in res for r,s in itertools.combinations(row,2)};assert len(pairs)==543
write('triple-pairs.tsv','b_rank\tb_offset\tc_rank\td_rank',pairs);assert digest('triple-pairs.tsv')=='cdadb12940ac2cee8cfc4c6d497bd0d08bc2d810278aef6c77c24359c085d4e6'
if phase=='bc':sys.exit()
f=exact('triple',543,'a3db9b442a6d30e7b05e147cbf025a7c6d3b13f8ec7d4065c6c2840576cad1c0')
F={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank')):x['status']for x in f};assert set(F)==pairs
left=[(b,bo,*row)for b,bo,*row in res if all(F[b,bo,r,s]!='excluded'for r,s in itertools.combinations(row,2))]
assert len(left)==164 and len({(b,bo)for b,bo,*_ in left})==30
write('quad-residual.tsv','b_rank\tb_offset\tc\td\te\tf',left);assert digest('quad-residual.tsv')=='41f983b126f8da286ff7a916d6cef0091882fbaadaa631fe039bd4dbe8d3a238'
choose=lambda row:max(set(itertools.combinations(row,3)),key=lambda k:(sum(size(r)for r in k),-count(k[0])*count(k[1])*count(k[2]),k))
quad={(b,bo,*choose(row))for b,bo,*row in left};assert len(quad)==164
write('quad-pilot.tsv','b_rank\tb_offset\tc_rank\td_rank\te_rank',quad);assert digest('quad-pilot.tsv')=='1a3fe4aa56cd380e737362a3e36eb0f3686f14bc7153b7f2106502d5ec382a47'
if phase=='triple':sys.exit()
f=exact('quad',164,'17d2a304103d541e95abb726a9ce69e9d9b4df1481bd8879c190adfa828db768')
F={tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank')):x['status']for x in f};assert set(F)==quad
last=[(b,bo,*row)for b,bo,*row in left if F[b,bo,*choose(row)]!='excluded']
assert len(last)==4 and all(b==67 and tuple(row)==(103,103,103,301)for b,bo,*row in last)
write('quint-residual.tsv','b_rank\tb_offset\tc\td\te\tf',last);assert digest('quint-residual.tsv')=='f7aa333abf3c98f044a0924c9a483e014ec0c695be3ac63bdb5db75ac03ef97e'
quint={(b,bo,c,d,g,e)for b,bo,c,d,e,g in last}
write('quint-pilot.tsv','b_rank\tb_offset\tc_rank\td_rank\te_rank\tf_rank',quint);assert digest('quint-pilot.tsv')=='8692e3cd4a19527116238d3adf352b00b5a9d51d2b846c16726b68f4c83b28f9'
if phase=='quad':sys.exit()
f=exact('quint',4,'e4165be974a2fdf6b0df82cdf9a5917d0cba6a5bfe441d98e27bec27505bc3ba')
assert {tuple(int(x[k])for k in ('b_rank','b_offset','c_rank','d_rank','e_rank','f_rank'))for x in f}==quint and all(x['status']=='excluded'and int(x['cdef_disjoint'])==0 for x in f)
print('All 34 B words and all eleven forced-one A7 modes excluded.')
