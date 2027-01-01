#!/usr/bin/env python3
import csv,sys
from pathlib import Path
census,ledger,oracle,frontier=map(Path,sys.argv[1:])
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
ls=census.read_text().splitlines();meta={int(t[1]):int(t[2]) for l in ls[6:] for t in [l.split()]};assert len(meta)==258
expected={(a,j,i,k) for a in (0,1) for j in range(3) for i,k in meta.items()}
def key(r):return tuple(int(r[n]) for n in ('pattern','position','root','kept_offset'))
assert ledger.read_bytes()==oracle.read_bytes()
rs=rows(ledger);actual={key(r) for r in rs}
assert len(actual)==len(rs) and actual<=expected
assert all(int(r['depth_1'])==1 and int(r['depth_6'])==0 and all(int(r[f'depth_{i}'])>=0 for i in range(1,7)) for r in rs)
remain=rows(frontier);assert len(remain)==len({key(r) for r in remain}) and {key(r) for r in remain}==expected-actual
print('Independently matched exact U56 hypotheses',len(actual),'of',len(expected),'remaining',len(remain))
