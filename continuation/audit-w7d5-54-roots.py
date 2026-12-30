#!/usr/bin/env python3
"""Reconcile completed U54 root rows with the ordered census; do not credit caps."""
from pathlib import Path
from hashlib import sha256
import sys
s,p=map(int,sys.argv[1:3])
census=Path(sys.argv[3]).read_bytes()
assert sha256(census).hexdigest()=="7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d"
c=census.decode().splitlines()[6:]
assert s==0 and p in (0,1) and len(c)==8907
header="S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
rows={}
def check_offset(i,k):
    assert 0<=i<len(c)
    fields=c[i].split()
    assert fields[:3]==["root",str(i),str(k)]
def add_row(r):
    assert len(r)==8 and r[2]==1 and r[-1]==0 and min(r)>=0
    check_offset(*r[:2])
    assert r[0] not in rows
    rows[r[0]]=r
for path in sys.argv[4:]:
    lines=Path(path).read_text().splitlines()
    if lines and lines[0]==header:
        for line in lines[1:]:
            row=list(map(int,line.split("\t")))
            assert row[:2]==[s,p]
            add_row(row[2:])
        continue
    active=None
    for line in lines:
        if line.startswith("root-start "):
            assert active is None
            active=list(map(int,line.split()[1:]))
            assert len(active)==2
            check_offset(*active)
        elif line.startswith("root-skip "):
            assert list(map(int,line.split()[1:]))==active
            active=None
        elif line.startswith("root-done "):
            r=list(map(int,line.split()[1:]))
            assert r[:2]==active
            add_row(r)
            active=None
        else:
            raise SystemExit("unexpected log line: "+line)
print(header)
for _,r in sorted(rows.items()):
    print(s,p,*r,sep="\t")
print("exact",len(rows),"remaining",len(c)-len(rows),"totals",*[sum(v) for v in zip(*(r[2:] for r in rows.values()))],file=sys.stderr)
