#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,csv
here=Path(__file__).resolve().parent;census=Path(sys.argv[1])
def rows(f):
 with f.open() as x:return {tuple(int(r[k]) for k in ('pattern','position','root','shard')):tuple(r.values()) for r in csv.DictReader(x,delimiter='\t')}
for m in sys.argv[2:]:
 with TemporaryDirectory() as td:
  prefix=Path(td)/'merged'
  subprocess.run([sys.executable,'-B',here/'merge-anchor-blocks.py',census,'6016133',here/f'adaptive-{m}-selected.txt',prefix,here/f'adaptive-{m}-intervals.tsv'],check=True)
  assert not Path(str(prefix)+'.missing.txt').read_text().strip()
  actual=Path(str(prefix)+'.shards.tsv');assert actual.read_bytes()==(here/f'adaptive-{m}-shards.tsv').read_bytes()
  full=rows(here/f'partition-{m}.tsv');nested=rows(actual)
  assert set(nested)<=set(full) and all(full[k]==v for k,v in nested.items())
  print(m,'audited',len(nested),'complete adaptive representative interval covers')
