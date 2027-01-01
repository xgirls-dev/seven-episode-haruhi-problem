#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1])
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
a=d/'a9-three-fast.tsv';b=d/'a9-three-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='086b58883644dbb4532227d1f10bc0bb1b47997f455751c85ba12664b07be66d'
r=read(a);assert len(r)==13 and all(x['status']=='excluded'and int(x['cd_unions'])==0 for x in r)
u={(x['c_rank'],x['d_rank']):x for x in r};assert len(u)==13 and sum(int(x['cd_checks'])for x in u.values())==132426000 and sum(int(x['cd_disjoint'])for x in u.values())==11678
a=d/'a9-four-fast.tsv';b=d/'a9-four-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='6be558859fd670d128bc21a355656ee9039a41a72dea781a37d66d792bda6b22'
r=read(a);assert len(r)==154 and len({(x['b_rank'],x['b_offset'])for x in r})==154 and all(x['status']=='excluded'for x in r)
assert sum(int(x['pair_checks'])for x in r)==502669440 and sum(int(x['disjoint_pairs'])for x in r)==9360
print('All 13 count-three C/D rank-pair instances and all 154 count-four B word cases verified.')
