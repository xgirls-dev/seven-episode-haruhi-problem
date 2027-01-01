from pathlib import Path
import csv,hashlib,sys
d=Path(sys.argv[1]);rd=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
key=lambda x:tuple(x[k]for k in ('b_rank','b_offset','c_rank','d_rank'))
for tag,n,h in [('three',774,'4c7388417ded7b9fa0d6a7ca3b190f3fdd528559a579732a11a90a00836fd524'),('four',98,'21eefe521fc596667d83f57e95dcb1f7858df00282e2eeadea1b34879aff500d')]:
 f=d/f'a9-{tag}-fast.tsv';o=d/f'a9-{tag}-oracle.tsv';assert f.read_bytes()==o.read_bytes() and hashlib.sha256(f.read_bytes()).hexdigest()==h
 rows=rd(f);assert len(rows)==n and all(x['status']=='excluded'for x in rows)
 assert len({(x['b_rank'],x['b_offset'])for x in rows})==98
 if tag=='three':assert {key(x)for x in rows}=={key(x)for x in rd(d/'a9-three.tsv')}
print('All 98 surviving words excluded at both multiplicities.')
