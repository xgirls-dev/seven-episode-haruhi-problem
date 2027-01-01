#!/usr/bin/env python3
from pathlib import Path
import csv,sys,hashlib
from collections import defaultdict
d=Path(sys.argv[1]);expected={648:(1326,6,194),754:(4588,6,214),835:(12731,10,264),870:(20230,10,264),887:(27018,13,275)}
a=(d/'fast.tsv').read_bytes();b=(d/'oracle.tsv').read_bytes();assert a==b
assert hashlib.sha256(a).hexdigest()=='90946b48c492f5dc600a8b22be3be2d1344aa80da0d894b53930bb6a6e9d1703'
s=defaultdict(lambda:[0,0,0]);keys=set()
with (d/'fast.tsv').open()as f:
 for r in csv.DictReader(f,delimiter='\t'):
  k=(int(r['rank']),int(r['kept_offset']));assert k not in keys;keys.add(k)
  n,u=int(r['placements']),int(r['union_size']);assert r['status']=='excluded' and int(r['nodes'])==1 and u<370
  a=s[k[0]];a[0]+=1;a[1]=max(a[1],n);a[2]=max(a[2],u)
with (d/'selected.tsv').open()as f:assert keys=={(int(r['rank']),int(r['kept_offset']))for r in csv.DictReader(f,delimiter='\t')}
assert {k:tuple(v)for k,v in s.items()}==expected
for k,v in sorted(s.items()):print(k,*v,sep='\t')
print('Every B word leaves a union smaller than the required 370 classes.')
