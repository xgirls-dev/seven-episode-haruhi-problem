#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1])
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
a=d/'a9-three-fast.tsv';b=d/'a9-three-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='127398c7af7e6495f46fddb264cb01068c19c72c36c567daefb03f0e6e4d65fa'
r=read(a);assert len(r)==20 and all(x['status']=='excluded'and int(x['cd_unions'])==0 for x in r)
u={(x['c_rank'],x['d_rank']):x for x in r};assert len(u)==16 and sum(int(x['cd_checks'])for x in u.values())==378811440 and sum(int(x['cd_disjoint'])for x in u.values())==17168
a=d/'a9-four-fast.tsv';b=d/'a9-four-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='95dc827b2fda21c2dd743b8307714ae5ae2f0071fb13d0ff1e0c7fa2a01fd50d'
r=read(a);assert len(r)==128 and len({(x['b_rank'],x['b_offset'])for x in r})==128 and all(x['status']=='excluded'for x in r)
assert sum(int(x['pair_checks'])for x in r)==731445120 and sum(int(x['disjoint_pairs'])for x in r)==30894
print('All 20 count-three C/D rank-pair instances and all 128 count-four B word cases verified.')
