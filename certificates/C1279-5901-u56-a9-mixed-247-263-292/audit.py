from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);rd=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
for tag,n,h in [('three',846,'23fa5c7a4f226fc27d7759e42ca0cc1ffed6c11b78afc87ccc1c1998424761f6'),('four',72,'88163e277b259437a41bc73813fe50377d30b579c5f994e26a3e9d0cce2d473d')]:
 f=d/f'a9-{tag}-fast.tsv';o=d/f'a9-{tag}-oracle.tsv';assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rows=rd(f);assert len(rows)==n and all(x['status']=='excluded'for x in rows)
 assert len({(x['b_rank'],x['b_offset'])for x in rows})==72
 if tag=='three':assert {key(x)for x in rows}=={key(x)for x in rd(d/'a9-three.tsv')}
print('All 72 surviving words excluded at both multiplicities.')
