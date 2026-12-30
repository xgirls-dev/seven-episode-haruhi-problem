"""Merge known complete rows with independently audited new root logs; output sorted exact ledger."""
from pathlib import Path
import sys,subprocess
s,p=map(int,sys.argv[1:3]);census,old=sys.argv[3:5]
header="S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
roots=Path(census).read_text().splitlines()[6:];assert len(roots)==(5188 if s==0 else 1142)
base=Path(old).read_text().splitlines();assert base[0]==header
audit=Path(__file__).resolve().parent/"audit-w7d5-53-roots.py"
out=subprocess.check_output([sys.executable,audit,str(s),str(p),census,*sys.argv[5:]],text=True).splitlines()
assert out[0]==header
rows={}
for line in base[1:]+out[1:]:
 r=list(map(int,line.split()));i=r[2]
 assert len(r)==10 and r[:2]==[s,p] and 0<=i<len(roots) and r[3]==int(roots[i].split()[2]) and r[4]==1 and r[-1]==0 and min(r)>=0
 if i in rows:assert rows[i]==r,"conflicting replay"
 rows[i]=r
print(header)
for i,r in sorted(rows.items()):print(*r,sep="\t")
print("Complete",len(rows),"remaining",len(roots)-len(rows),"totals",*[sum(r[k] for r in rows.values()) for k in range(4,10)],file=sys.stderr)
