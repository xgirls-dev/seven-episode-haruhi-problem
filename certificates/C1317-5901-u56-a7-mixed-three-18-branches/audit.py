from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);f=d/'a7-pair-fast.tsv';o=d/'a7-pair-oracle.tsv'
assert f.read_bytes()==o.read_bytes()and hashlib.sha256(f.read_bytes()).hexdigest()=='5ff866a157434f7a87f45fa44d5c73a3533ca84cf102b8dac474604562a9af68'
r=list(csv.DictReader(f.open(),delimiter='\t'));assert len(r)==1480 and all(x['status']=='excluded'for x in r)
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
cases=list(csv.DictReader((d/'a7-cases.tsv').open(),delimiter='\t'));assert len({key(x)for x in r})==len(cases)==1480 and {key(x)for x in r}=={key(x)for x in cases}
assert len({(x['b_rank'],x['b_offset'])for x in r})==18
print('All 18 selected three-singleton branches excluded.')
