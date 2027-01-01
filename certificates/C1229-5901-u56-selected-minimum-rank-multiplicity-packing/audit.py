#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,sys
d,expected=map(Path,sys.argv[1:])
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
total=exc=full=0
for x in rd(expected):
 a=int(x['a_rank']);w=d/f'a{a}-words.tsv';s=d/f'a{a}-selected.tsv';assert h(w)==x['a_words_sha256'] and h(s)==x['selected_sha256']
 f=rd(d/f'a{a}-fast.tsv');o=rd(d/f'a{a}-oracle.tsv');fields=['rank','kept_offset','placements','union_size','status']
 proj=lambda rs:('\t'.join(fields)+'\n'+''.join('\t'.join(r[k]for k in fields)+'\n'for r in rs)).encode()
 assert proj(f)==proj(o) and hashlib.sha256(proj(f)).hexdigest()==x['projection_sha256']
 assert len(f)==len(o)==len(rd(s))==int(x['words']) and len({(r['rank'],r['kept_offset'])for r in f})==len(f)
 by=collections.defaultdict(collections.Counter)
 for r in f:assert r['status']in ('possible','excluded');by[int(r['rank'])][r['status']]+=1
 e=sum(x['excluded']for x in by.values());fr=sum(x['excluded']>0 and x['possible']==0 for x in by.values());assert e==int(x['excluded'])and fr==int(x['full_ranks'])
 total+=len(f);exc+=e;full+=fr
print('Verified',total,'selected words with',exc,'packing exclusions and',full,'complete outside rank modes.')
assert exc==53 and full==10
