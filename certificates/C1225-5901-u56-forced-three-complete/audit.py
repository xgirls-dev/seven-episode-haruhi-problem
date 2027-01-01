#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);expect={7:(38,56,4,29766240,866,'bc6b67a4366d8e7dced311b5b17c76a431d69419da4da10618a41551aa6080ad'),9:(19,49,3,11435760,24,'bc0221baf678e9850d8bedb26d93a5bbb5a4a8716dbf67aa728d498823a21d2d')}
def rd(p):return list(csv.DictReader(p.open(),delimiter='\t'))
for a,(n,m,ranks,checks,disj,h)in expect.items():
 f=d/f'a{a}-triple-fast.tsv';o=d/f'a{a}-triple-oracle.tsv'
 assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rr=rd(f);assert len(rr)==m and len({(r['b_rank'],r['b_offset'])for r in rr})==n
 keys=lambda x:{tuple(int(r[k])for k in ('b_rank','b_offset','c_rank','d_rank'))for r in x}
 assert keys(rr)==keys(rd(d/f'a{a}-survivors.tsv')) and len(keys(rr))==m
 unique={}
 for r in rr:
  assert r['status']=='excluded'and int(r['cd_unions'])==int(r['triple_checks'])==int(r['triple_disjoint'])==0
  k=(r['c_rank'],r['d_rank']);v=(int(r['cd_checks']),int(r['cd_disjoint']));assert k not in unique or unique[k]==v;unique[k]=v
 assert len(unique)==ranks and sum(x[0]for x in unique.values())==checks and sum(x[1]for x in unique.values())==disj
 print('A',a,'all remaining',n,'B words excluded using',ranks,'complete C/D rank pairs')
