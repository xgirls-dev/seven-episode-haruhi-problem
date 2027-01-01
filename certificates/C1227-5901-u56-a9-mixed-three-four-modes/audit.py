#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1])
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
a=d/'a9-three-fast.tsv';b=d/'a9-three-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='0a66eaf4b8549c4204b9426d8121625ae2cef15f4b2971f28ec823a762891e33'
r=read(a);assert len(r)==14 and all(x['status']=='excluded'and int(x['cd_unions'])==0 for x in r)
u={(x['c_rank'],x['d_rank']):x for x in r};assert len(u)==13 and sum(int(x['cd_checks'])for x in u.values())==63483840 and sum(int(x['cd_disjoint'])for x in u.values())==1048
a=d/'a9-four-fast.tsv';b=d/'a9-four-oracle.tsv';assert a.read_bytes()==b.read_bytes()and hashlib.sha256(a.read_bytes()).hexdigest()=='cfe0d210869e169925da78d5a90bf516c87414b24aebd6eb1e6a94dfdf05e0a8'
r=read(a);assert len(r)==108 and len({(x['b_rank'],x['b_offset'])for x in r})==108 and all(x['status']=='excluded'for x in r)
assert sum(int(x['pair_checks'])for x in r)==62400240 and sum(int(x['disjoint_pairs'])for x in r)==11906
print('All 14 count-three C/D rank-pair instances and all 108 count-four B word cases verified.')
