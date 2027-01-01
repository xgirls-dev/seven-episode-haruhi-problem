#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,sys
d=Path(sys.argv[1]);expected={7:(1950,280,16,150,'ba24ee60edd0908193ef75b023f24fffa08dc2a69c3d5c73a17c97d91ccc8ada'),9:(16416,9424,92,5020,'39b42a85657ba7cb0aca6c9639e69fc5f815abe3bbd5193360d1bee98c102fdd')}
for a,(n,excluded,full,fullwords,h) in expected.items():
 def read(p):
  with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
 f=read(d/f'a{a}-fast.tsv');o=read(d/f'a{a}-oracle.tsv');sel=read(d/f'a{a}-selected.tsv')
 def key(r):return int(r['rank']),int(r['kept_offset'])
 fields=['rank','kept_offset','placements','union_size','status']
 project=lambda rs:('\t'.join(fields)+'\n'+''.join('\t'.join(r[k]for k in fields)+'\n'for r in rs)).encode()
 assert len(f)==len(o)==len(sel)==n and {key(r)for r in f}=={key(r)for r in sel} and len({key(r)for r in f})==n
 assert project(f)==project(o) and hashlib.sha256(project(f)).hexdigest()==h
 c=collections.defaultdict(collections.Counter)
 for r in f:
  assert r['status']in ('excluded','possible');c[int(r['rank'])][r['status']]+=1
 assert sum(x['excluded']for x in c.values())==excluded
 fullr=[r for r,x in c.items()if not x['possible']];assert len(fullr)==full and sum(c[r]['excluded']for r in fullr)==fullwords
 print('A',a,'words',n,'excluded',excluded,'fully excluded ranks',full,'words in fully excluded ranks',fullwords,'remaining',n-excluded)
