from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);rd=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
for tag,n,h in [('three',312,'15d5d773d364c6b014af4f6d4795ab44d56f28b5c1c74a2138479caa7ab42943'),('four',72,'25cb26ea6bdef2eaaaa10215aae3c481691f956490cccf13f6f82de8ec18bd8b')]:
 f=d/f'a9-{tag}-fast.tsv';o=d/f'a9-{tag}-oracle.tsv';assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rows=rd(f);assert len(rows)==n and all(x['status']=='excluded'for x in rows)
 assert len({(x['b_rank'],x['b_offset'])for x in rows})==72
 if tag=='three':assert {key(x)for x in rows}=={key(x)for x in rd(d/'a9-three.tsv')}
print('All 72 surviving words excluded at both multiplicities.')
