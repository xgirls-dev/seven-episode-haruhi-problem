#!/usr/bin/env python3
from pathlib import Path
import csv,collections,sys
d=Path(sys.argv[1])
def rd(f):return list(csv.DictReader(f.open(),delimiter='\t'))
for a,n,bcount,excluded in [(7,570,102,64),(9,98,35,16)]:
 f=rd(d/f'a{a}-pair-fast.tsv');o=rd(d/f'a{a}-pair-oracle.tsv');key=lambda r:(int(r['b_rank']),int(r['b_offset']),int(r['c_rank']))
 F={key(r):r for r in f};O={key(r):r for r in o};assert len(F)==len(O)==len(f)==len(o)==n and F.keys()==O.keys()
 exact=set()
 for k,r in F.items():
  s=O[k];assert r['status']==s['status'] and r['status']in ('excluded','possible')
  if r['status']=='excluded':
   assert all(r[z]==s[z]for z in r if z!='pack_nodes');exact.add(k)
 by=collections.defaultdict(set)
 for k in F:by[k[:2]].add(k[2])
 cp=collections.defaultdict(list)
 for r in rd(d/f'a{a}-rank-pairs.tsv'):cp[int(r['b_rank'])].append((int(r['c_rank']),int(r['d_rank'])))
 ex=set()
 for (b,bo),cs in by.items():
  assert cs=={r for pair in cp[b]for r in pair}
  if all((b,bo,c)in exact or (b,bo,dd)in exact for c,dd in cp[b]):ex.add((b,bo))
 assert len(by)==bcount and len(ex)==excluded
 full={b for b in {k[0]for k in by}if all(k in ex for k in by if k[0]==b)}
 assert full==({159,216,236}if a==7 else {187})
 print('A',a,'new exclusions',len(ex),'fully excluded B rank modes',sorted(full),'other survivors',bcount-len(ex))
