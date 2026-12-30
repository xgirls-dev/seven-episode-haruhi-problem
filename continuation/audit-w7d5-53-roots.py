"""Reconcile completed root rows with the ordered census; do not credit caps."""
from pathlib import Path
import sys
s,p=map(int,sys.argv[1:3])
c=Path(sys.argv[3]).read_text().splitlines()[6:]
assert len(c)==(5188 if s==0 else 1142)
rows={}
for path in sys.argv[4:]:
    active=None
    for line in Path(path).read_text().splitlines():
        if line.startswith("root-start "):
            assert active is None
            active=list(map(int,line.split()[1:]))
            assert 0<=active[0]<len(c) and active[1]==int(c[active[0]].split()[2])
        elif line.startswith("root-skip "):
            assert list(map(int,line.split()[1:]))==active
            active=None
        elif line.startswith("root-done "):
            r=list(map(int,line.split()[1:]))
            assert len(r)==8 and r[:2]==active and r[2]==1 and r[-1]==0 and min(r)>=0
            assert r[0] not in rows
            rows[r[0]]=r;active=None
        else:
            raise SystemExit("unexpected log line: "+line)
print("S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6")
for _,r in sorted(rows.items()):
    print(s,p,*r,sep="\t")
print("exact",len(rows),"remaining",len(c)-len(rows),"totals",*[sum(v) for v in zip(*(r[2:] for r in rows.values()))],file=sys.stderr)

