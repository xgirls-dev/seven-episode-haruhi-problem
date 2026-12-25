#!/usr/bin/env python3
"""Aggregate previously independently audited fourth-bridge or third-block rows.
Fixed prefixes are counted once; disjoint suffix counts are summed.
"""
import sys,csv
from pathlib import Path
mode=sys.argv[1]
with Path(sys.argv[2]).open() as f:
    reader=csv.reader(f,delimiter='\t');h=next(reader);rows=[list(map(int,r)) for r in reader]
common=['root','bank_offset','bridge_weight','bridge_index','target','second_index','third_weight','third_index','third_target']
depth=[f'depth_{i}' for i in range(1,10)]
assert rows
if mode=='fourth':
    assert h==common+['third_index_fixed','fourth_weight','fourth_index','fourth_target']+depth
    assert len(rows)==52 and all(len(r)==22 for r in rows)
    ident=rows[0][:10];keys={(j,k) for j,n in ((3,8),(4,44)) for k in range(n)}
    assert {(r[10],r[11]) for r in rows}==keys
    assert all(r[:10]==ident and 0<=r[12]<5040 and r[13:16]==[1,1,1] and min(r[13:])>=0 and r[-1]==0 for r in rows)
    print(*ident[:9],ident[9],ident[9]+1,1,1,1,*[sum(r[i] for r in rows) for i in range(16,22)],sep='\t')
elif mode=='third-block':
    assert h==common+['third_lo','third_hi']+depth
    assert all(len(r)==20 for r in rows)
    ident=rows[0][:9];end=0
    for r in rows:
        assert r[:9]==ident and r[9]==end and r[10]>end and r[11:13]==[1,1] and min(r[11:])>=0 and r[-1]==0
        end=r[10]
    assert end==7309927
    print(*ident,1,1,*[sum(r[i] for r in rows) for i in range(13,20)],sep='\t')
else:raise ValueError(mode)
