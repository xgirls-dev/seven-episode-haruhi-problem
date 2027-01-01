from pathlib import Path
from collections import Counter
import csv,itertools,hashlib,sys
d=Path(sys.argv[1]);here=Path(__file__).resolve().parent
rank=sorted([tuple(map(int,l.split()))for l in (d/'meta.tsv').open()],key=lambda x:(x[-1],x[:3]))
rows=[tuple(map(int,l.split()))for l in (d/'tuples.tsv').open()]
assert len(rows)==len(set(rows))==99995 and rows==sorted(rows)
assert all(len(t)==6 and tuple(sorted(t))==t and sum(rank[z-1][0]for z in t)==56 and sum(rank[z-1][1]for z in t)==16 and sum(rank[z-1][2]for z in t)<=4 for t in rows)
counts=Counter(t[0]for t in rows)
assert counts==dict(tuple(map(int,l.split()))for l in (d/'counts.tsv').open())=={30:30315,56:20655,59:20637,64:21379,70:5270,102:1739}
pairs={tuple(int(x[k])for k in ('c_rank','d_rank'))for x in csv.DictReader((here/'pairs.tsv').open(),delimiter='\t')}
triples={tuple(int(x[k])for k in ('a_rank','b_rank','c_rank'))for x in csv.DictReader((here/'triples.tsv').open(),delimiter='\t')}
v1=[t for t in rows if not(set(itertools.combinations(t,2))&pairs)]
v2=[t for t in v1 if not(set(itertools.combinations(t,3))&triples)]
def digest(ts):return hashlib.sha256(''.join('\t'.join(map(str,t))+'\n'for t in ts).encode()).hexdigest()
assert len(v1)==91938 and digest(v1)=='938023ae2e50555c39275141b9f20f3cf9517fa49e398bb7d1c37757ff0e7c77'
assert len(v2)==90098 and digest(v2)=='2d901f48fd6d25aa6a554f912d7ec75b68a07781313c1b8ac69aeb1c8bfe630d'
print('Exact independent multiset census and overlap-aware filter counts:',len(rows),len(v1),len(v2))
