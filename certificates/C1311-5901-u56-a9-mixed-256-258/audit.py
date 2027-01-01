from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);rd=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
for tag,n,h in [('three',2148,'ba0c7fe28e485900450626816418af5abd70b452424360aca56d1cf6299cc489'),('four',51,'cebb5e1d8c3289732cc9bbbec224efcad8abd1252e77d154b628d2738455d4e0')]:
 f=d/f'a9-{tag}-fast.tsv';o=d/f'a9-{tag}-oracle.tsv';assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rows=rd(f);assert len(rows)==n and all(x['status']=='excluded'for x in rows)
 assert len({(x['b_rank'],x['b_offset'])for x in rows})==51
 if tag=='three':assert {key(x)for x in rows}=={key(x)for x in rd(d/'a9-three.tsv')}
print('All 51 surviving words excluded at both multiplicities.')
