#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);expected={9:(691,6804821520,43976,'17c41787fb0fe80353c0643a146eb168e7f3d707a8c33cebca82c0d95f00963c')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a,(n,pairs,disj,h)in expected.items():
 f=d/f'a{a}-pair-fast.tsv';o=d/f'a{a}-pair-oracle.tsv'
 assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rs=rd(f);assert len(rs)==n and all(r['status']=='excluded'for r in rs)
 assert sum(int(r['pair_checks'])for r in rs)==pairs and sum(int(r['disjoint_pairs'])for r in rs)==disj
 print('A',a,'full six-block pair packing',n,'additional words',pairs,'pair checks',disj,'disjoint pairs')
