#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);expected={7:(463,261762480,18,'693cfcc5656a3c008ebde8dfaca97d51a7e71f31def994aaa6e9b9c690e5d0bd'),9:(158,99570240,11024,'3d4a017bbb607ec26fe33a4dc5cc66438bbcaff51e1a10d92c351dfdddd36424')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a,(n,pairs,disj,h)in expected.items():
 f=d/f'a{a}-pair-fast.tsv';o=d/f'a{a}-pair-oracle.tsv'
 assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rs=rd(f);assert len(rs)==n and all(r['status']=='excluded'for r in rs)
 assert sum(int(r['pair_checks'])for r in rs)==pairs and sum(int(r['disjoint_pairs'])for r in rs)==disj
 print('A',a,'full six-block pair packing',n,'additional words',pairs,'pair checks',disj,'disjoint pairs')
