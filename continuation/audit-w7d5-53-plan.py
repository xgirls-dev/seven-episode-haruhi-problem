#!/usr/bin/env python3
"""Check multi-root shard plan execution and reconcile exact per-root logs."""
from pathlib import Path
from collections import defaultdict
import subprocess,sys
s,p=map(int,sys.argv[1:3]);census,plan,log,outdir=sys.argv[3:7]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
assert wanted and all(len(x)==2 for x in wanted) and wanted==sorted(set(wanted))
per_root=defaultdict(list);active=None;pos=0
for line in Path(log).read_text().splitlines():
 parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
 i,z=r[0],r[2];key=(i,z)
 if tag=="shard-start":
  assert active is None and len(r)==5 and pos<len(wanted) and key==wanted[pos]
  active=r;pos+=1
 elif tag=="shard-skip":
  assert active==r;active=None
 elif tag=="shard-done":
  assert active==r[:5] and len(r)==11 and r[5]==1 and r[-1]==0 and min(r)>=0
  active=None
 else:raise SystemExit("unexpected log line "+line)
 per_root[i].append(line)
out=Path(outdir);out.mkdir(parents=True,exist_ok=True)
audit=Path(__file__).resolve().parent/"audit-w7d5-53-shards.py"
for root,lines in sorted(per_root.items()):
 logpath=out/f"root{root}.err";logpath.write_text("\n".join(lines)+"\n")
 with (out/f"root{root}.tsv").open("w") as f:
  subprocess.run([sys.executable,audit,str(s),str(p),str(root),census,logpath],stdout=f,check=True)
print("Audited",len(per_root),"roots with",pos,"started shards of",len(wanted))
