#!/usr/bin/env python3
"""Combine 52 exact third-bridge rows into a singleton second-bank row.

Input rows must first be verified by audit-weight-nine-eight-joins-u47-third-series.py.
The first two visits (root and fixed second block) belong to all 52 partitions;
their counts are not summed. All deeper visits are disjoint by the third bridge.
"""
import csv
import sys
from pathlib import Path
root, first, singleton=map(int,sys.argv[1:4])
path=Path(sys.argv[4])
header=["root","bank_offset","bridge_weight","bridge_index","target","second_index","third_weight","third_index","third_target"]+[f"depth_{i}" for i in range(1,10)]
with path.open() as f:
    reader=csv.reader(f,delimiter="\t")
    assert next(reader)==header
    rows=[list(map(int,row)) for row in reader]
assert len(rows)==52 and all(len(row)==18 for row in rows)
identity=rows[0][:6]
assert identity[0]==root and identity[2:4]==[3,first] and identity[5]==singleton
expected={(j,k) for j,n in ((3,8),(4,44)) for k in range(n)}
assert {(r[6],r[7]) for r in rows}==expected
assert all(r[:6]==identity and r[9:11]==[1,1] and min(r[9:])>=0 and r[-1]==0 for r in rows)
assert all(0<=r[8]<5040 for r in rows)
totals=[1,1]+[sum(r[k] for r in rows) for k in range(11,18)]
print(*identity[:5],singleton,singleton+1,*totals,sep="\t")
