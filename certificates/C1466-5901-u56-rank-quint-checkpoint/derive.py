#!/usr/bin/env python3
"""Reconstruct a complete selected rank-word census with a single bank pass.

The manifest pins the proposed profile-count table; this routine independently
counts every bank row and requires equality for every profile. Profile ranks
are reconstructed from counts and lexicographic profiles, not trusted offsets.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,sys
bank,meta,scope,out=map(Path,sys.argv[1:5]);width=int(sys.argv[5]);total=int(sys.argv[6])
counts={}
for x in csv.DictReader(meta.open(),delimiter='\t'):
 k=tuple(int(x[v])for v in ('d','e','q'));assert k not in counts;counts[k]=int(x['count'])
assert sum(counts.values())==total and len(counts) in (863,994)and all(v>0 for v in counts.values())
rank=sorted(counts,key=lambda x:(counts[x],x));rmap={x:i+1 for i,x in enumerate(rank)}
rows=list(csv.reader(scope.open(),delimiter='\t'));ts=[tuple(map(int,x))for x in rows[1:]]
assert len(ts)==len(set(ts)) and all(len(t)==width and t==tuple(sorted(t))and 1<=t[0]<=t[-1]<=len(rank)for t in ts)
need={r for t in ts for r in t};seen=Counter();selected=defaultdict(list)
# Byte keys eliminate repeated int parsing without changing rank arithmetic.
profmap={tuple(str(z).encode()for z in x):(x,rmap[x])for x in counts}
with bank.open('rb')as f:
 for off,line in enumerate(f):
  d,e,q,repeated,classes,word=line.split()
  assert repeated==b'0';prof,rr=profmap[d,e,q];seen[prof]+=1
  if rr in need:selected[rr].append((rr,off,*prof,word.decode('ascii')))
assert seen==counts and sum(seen.values())==total
assert all(len(selected[r])==counts[rank[r-1]]for r in need)
with out.open('w')as f:
 print('rank\toffset\td\te\tq\tword',file=f)
 for r in sorted(selected):
  for row in selected[r]:print(*row,sep='\t',file=f)
print('Complete independently counted rank-word census:',total,'words;',len(need),'selected ranks;',sum(map(len,selected.values())),'selected words.')
