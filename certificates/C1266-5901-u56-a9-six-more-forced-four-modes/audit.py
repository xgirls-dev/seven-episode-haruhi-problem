#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);expected={9:(567,2085572160,23027,'fcc5204e3a570083670f24a4920436a0aeeadf0c4eab10a2682a0807a27a1ea1')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a,(n,pairs,disj,h)in expected.items():
 f=d/f'a{a}-pair-fast.tsv';o=d/f'a{a}-pair-oracle.tsv'
 assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rs=rd(f);assert len(rs)==n and all(r['status']=='excluded'for r in rs)
 assert sum(int(r['pair_checks'])for r in rs)==pairs and sum(int(r['disjoint_pairs'])for r in rs)==disj
 print('A',a,'full six-block pair packing',n,'additional words',pairs,'pair checks',disj,'disjoint pairs')
