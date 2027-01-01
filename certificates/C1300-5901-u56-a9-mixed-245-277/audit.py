from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);rd=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
for tag,n,h in [('three',2270,'e68f48eef928d11e8ed20c7d71d113ad473e17810db40e364adf141220365d0b'),('four',58,'8cbe7d51ec3ecffd158c0ddee1f070ef0ce3dc04cebad11d3fff861e38d32f4a')]:
 f=d/f'a9-{tag}-fast.tsv';o=d/f'a9-{tag}-oracle.tsv';assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rows=rd(f);assert len(rows)==n and all(x['status']=='excluded'for x in rows)
 assert len({(x['b_rank'],x['b_offset'])for x in rows})==58
 if tag=='three':assert {key(x)for x in rows}=={key(x)for x in rd(d/'a9-three.tsv')}
print('All 58 surviving words excluded at both multiplicities.')
