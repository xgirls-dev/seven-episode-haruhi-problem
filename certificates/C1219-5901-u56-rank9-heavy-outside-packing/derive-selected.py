#!/usr/bin/env python3
"""Independently derive the five complete B rank word lists and exact resource remainder."""
from pathlib import Path
from collections import Counter
import sys,hashlib
bank,out=map(Path,sys.argv[1:]); qrank={0:887,1:870,2:835,3:754,4:648};p=Counter();h=hashlib.sha256();selected=Counter();a=[]
with bank.open('rb')as f,out.open('wb')as g:
 g.write(b'rank\tkept_offset\td\te\tq\tword\n')
 for i,l in enumerate(f):
  h.update(l);d,e,q,rep,c,w=l.split();x=(int(d),int(e),int(q));assert rep==b'0';p[x]+=1
  if x==(4,0,0):a.append((i,w))
  if x[:2]==(36,16):
   rank=qrank[x[2]];selected[rank]+=1
   g.write(b'\t'.join((str(rank).encode(),str(i).encode(),d,e,q,w))+b'\n')
assert i+1==18150641 and len(p)==994 and h.hexdigest()=='15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac'
ranked=sorted(p,key=lambda x:(p[x],x));ranks={x:i+1 for i,x in enumerate(ranked)}
assert a==[(15293570,b'5A5A5A5A3A5A5A5A3A5A5A5A5')] and ranks[(4,0,0)]==9
expected={648:1326,754:4588,835:12731,870:20230,887:27018}
assert selected==expected
for q,b in qrank.items():
 assert ranks[(36,16,q)]==b and p[(36,16,q)]==expected[b]
 admissible={x for x in p if (ranks[x]==9 or ranks[x]>=b) and x[0]<=20 and x[1]==0 and x[2]<=4-q}
 assert admissible=={(4,0,0)},(b,admissible)
print('All 65,893 selected words; the five remaining blocks must each have profile (4,0,0).')
assert hashlib.sha256(out.read_bytes()).hexdigest()=='7ff3e74e22e09ec9079e77757a89a815c7f36dfee7bade4f06d5553324396d54'
