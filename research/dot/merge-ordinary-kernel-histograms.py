from collections import Counter
from pathlib import Path
import re,sys
out,*files=sys.argv[1:]
assert len(files)>=2
def hash32(lines):
 h=2166136261
 for ch in "\n".join(lines).encode("ascii"):h=((h^ch)*16777619)&0xffffffff
 return format(h,"x")
hist=Counter();total=1
for f in files:
 rows=Path(f).read_text().splitlines()
 n,k=map(int,rows[0].split())
 assert k==len(rows)-2 and hash32(rows[1:-1])==rows[-1]
 subtotal=1
 for row in rows[1:-1]:
  p,c=row.split("="); assert re.fullmatch(r"\d+:\d+:\d+",p)
  count=int(c);assert count>0
  hist[p]+=count;subtotal+=count
 assert subtotal==n;total+=n-1
lines=[f"{p}={n}" for p,n in sorted(hist.items())]
assert total==sum(hist.values())+1
Path(out).write_text(f"{total} {len(lines)}\n"+"\n".join(lines)+"\n"+hash32(lines)+"\n")
