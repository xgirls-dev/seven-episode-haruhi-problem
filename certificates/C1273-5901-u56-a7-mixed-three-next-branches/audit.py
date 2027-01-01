from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);f=d/'a7-pair-fast.tsv';o=d/'a7-pair-oracle.tsv'
assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='f4e2ec3fe62ba04d12d8efffedbf986d9120f33943074a0c6d898bc3c259d37b'
r=list(csv.DictReader(f.open(),delimiter='\t'));assert len(r)==963 and all(x['status']=='excluded'for x in r)
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
cases=list(csv.DictReader((d/'a7-cases.tsv').open(),delimiter='\t'));assert len({key(x)for x in r})==len(cases)==963 and {key(x)for x in r}=={key(x)for x in cases}
assert len({(x['b_rank'],x['b_offset'])for x in r})==32
print('All 32 selected three-singleton branches excluded.')
