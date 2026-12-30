#!/usr/bin/env python3
"""Audit or exactly replay the complete U53 weight-seven/five-join exclusion."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse, os, subprocess, sys
here=Path(__file__).resolve().parent;repo=here.parents[1];cont=repo/"continuation"
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def pin(path,h):need(sha256(path.read_bytes()).hexdigest()==h,"hash mismatch: "+path.name)
a=argparse.ArgumentParser(description=__doc__)
m=a.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true")
m.add_argument("--slice",type=int,nargs=4,metavar=("S","PATTERN","LO","HI"))
a.add_argument("--work-dir",type=Path,help="optional persistent replay directory; pinned profile census may be reused")
a=a.parse_args()
# Exact ledger digests and totals are populated only after closure.
expected={(0, 0): ('e6389c0b0e9043227572787d401fed321818f981d1508ca23541b6f1bd34d3bd', [5188, 162890903, 606651664, 95211466, 119732, 0]), (0, 1): ('afb44f097f0b58e83cc7000c0a904902c7e92f93e1b8c578c2f0a906bb5731fc', [5188, 19605424, 214166154, 53482513, 80141, 0]), (1, 0): ('1c2f856853bc96ef448360201f200eeec873d7fd2952dc1c09679323e473b750', [1142, 22610063, 95333651, 11991343, 7098, 0]), (1, 1): ('c3c6fb9aca77a17b90616fd19640d4cd1d91d9372f969828cfb9487a1b2bfe5e', [1142, 2711978, 33509913, 6731051, 4348, 0])}
for (s,p),(h,totals) in expected.items():
 pin(cont/f"w7d5-53s{s}p{p}.tsv",h)
need(len(expected)==4,"certificate is not complete")
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST","FIRST_SPLIT","FIRST_CENSUS","FIRST_FROM","FIRST_TO","FIRST_LIST","FIRST_BLOCK_FROM","FIRST_BLOCK_TO","FIRST_PLAN","BLOCK_PLAN","FILTER_PARITY","END_EXACT"}}
def run(d):
 subprocess.run([sys.executable,"-B",cont/"verify-w7d5-53-special.py"],env=env,check=True)
 subprocess.run([sys.executable,"-B",cont/"build-w7d5-53.py",d],env=env,check=True)
 subprocess.run([sys.executable,"-B",cont/"audit-w7d5-53-ledgers.py",cont,d],env=env,check=True)
 rows={}
 for s,p in expected:
  lines=(cont/f"w7d5-53s{s}p{p}.tsv").read_text().splitlines()[1:]
  r=[list(map(int,l.split())) for l in lines];n=5188 if s==0 else 1142
  need(len(r)==n and [x[2] for x in r]==list(range(n)),"incomplete exact root ledger")
  need([sum(x[k] for x in r) for k in range(4,10)]==expected[s,p][1],"ledger visit totals")
  rows[s,p]=r
 print("All 12660 root-pattern pairs reconciled.",flush=True)
 if a.smoke:return
 slices=[a.slice] if a.slice else [(s,p,0,len(rows[s,p])) for s,p in rows]
 for s,p,lo,hi in slices:
  need((s,p) in rows and 0<=lo<hi<=len(rows[s,p]),"invalid slice")
  v=subprocess.run([d/"normal53",d/"bank53.tsv","53",str(s),str(p),str(lo),str(hi)],env=env,check=True,text=True,capture_output=True)
  log=d/"exact.log";log.write_text(v.stderr)
  audit=subprocess.check_output([sys.executable,"-B",cont/"audit-w7d5-53-roots.py",str(s),str(p),d/f"census53s{s}.txt",log],env=env,text=True)
  r=[list(map(int,l.split())) for l in audit.splitlines()[1:]]
  need(r==rows[s,p][lo:hi],"exact replay mismatch")
  print("Exact replay verified",s,p,lo,hi,flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);run(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix="c1014-") as d:run(Path(d))
print("C1014 full ledger audit passed." if a.smoke else "C1014 exact replay passed.")
