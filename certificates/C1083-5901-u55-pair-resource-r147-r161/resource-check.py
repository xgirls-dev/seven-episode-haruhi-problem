#!/usr/bin/env python3
"""Independent five-block resource test after exact A/B pair compatibility."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import csv,sys
here=Path(__file__).resolve().parent;bank=Path(sys.argv[1])
def need(x,m):
 if not x:raise SystemExit(m)
h=sha256();p=Counter();n=0
with bank.open('rb') as f:
 for l in f:
  h.update(l);a,b,c,r,_,_=l.split();need(int(r)==0,'repeat row');p[int(a),int(b),int(c)]+=1;n+=1
need(n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c','bank hash or count')
ranked=sorted(p,key=lambda k:(p[k],k));need(len(ranked)==863 and set(ranked[6:8])=={(2,0,0),(4,0,0)} and all(p[k]==1 for k in ranked[6:8]),'A profiles')
rank={k:i+1 for i,k in enumerate(ranked)};wanted={7,8,147,161};offsets=defaultdict(list)
with bank.open() as f:
 for i,l in enumerate(f):
  d,e,q,r,c,w=l.split();z=rank[int(d),int(e),int(q)]
  if z in wanted:offsets[z].append(i)
pairs=defaultdict(dict)
for r in csv.DictReader((here/'pairs.tsv').open(),delimiter='\t'):
 a,ao,b,bo,count=[int(r[k]) for k in ('a_rank','a_offset','b_rank','b_offset','disjoint_relabels')]
 need(a in (7,8) and ao in offsets[a] and b in (147,161) and bo in offsets[b] and 0<=count<=5040,'pair row')
 need(a not in pairs[b,bo],'duplicate pair');pairs[b,bo][a]=count
need(set(pairs)=={(b,bo) for b in (147,161) for bo in offsets[b]} and all(set(v)=={7,8} for v in pairs.values()),'incomplete pair census')
U,E,Q=55,15,5;limit=(1<<(U+1))-1
def feasible(b,compatible):
 dd,e,q=ranked[b-1];rem=(U-dd,E-e,Q-q)
 if not compatible:return False
 allowed=[(d,e,q,int(j in compatible)) for j,(d,e,q) in enumerate(ranked,1) if j in compatible or j>=b]
 dp=[[[[0,0]for _ in range(Q+1)]for _ in range(E+1)]for _ in range(6)];dp[0][0][0][0]=1
 for n in range(1,6):
  for d,e,q,tag in allowed:
   for ee in range(e,E+1):
    for qq in range(q,Q+1):
     dp[n][ee][qq][tag]|=(dp[n-1][ee-e][qq-q][0]<<d)&limit
     dp[n][ee][qq][1]|=(dp[n-1][ee-e][qq-q][1]<<d)&limit
 return any(dp[5][rem[1]][qq][1]>>rem[0]&1 for qq in range(rem[2]+1))
rows=[]
for (b,bo),v in sorted(pairs.items()):
 compatible={a for a,count in v.items() if count};bits=sum(1<<(a-7) for a in compatible);f=int(feasible(b,compatible));need(not f,'compatible resource completion survives')
 rows.append((b,bo,bits,f))
expected='b_rank\tb_offset\tcompatible_a_bits\tresource_feasible\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)
need((here/'filtered.tsv').read_text()==expected,'filtered ledger mismatch')
print(f'All {len(rows)} B words excluded by independent compatible-A resource recurrence.')
