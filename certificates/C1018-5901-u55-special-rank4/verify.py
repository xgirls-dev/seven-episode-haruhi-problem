#!/usr/bin/env python3
"""Rebuild the special-profile rank-4 census and replay this entire certificate."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse, os, subprocess, sys
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__)
a.add_argument("--existing-bank",type=Path,help="exact U55 bank file (SHA-256 required)")
a.add_argument("--oracle",action="store_true",help="also replay with independent top-down resource oracle")
a.add_argument("--repo-root",type=Path,default=here.parents[1],help="repository root containing geometry and bank builder")
a.add_argument("--checker-dir",type=Path,help="C1016 certificate source directory (default: repository certificate)")
a.add_argument("--work-dir",type=Path,help="output directory (must be empty)")
a=a.parse_args()
repo=a.repo_root.resolve()
checker=(a.checker_dir or repo/"certificates/C1016-5901-u55-special-rank6").resolve()
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,"hash mismatch: "+str(p))
for row in (here/"SHA256SUMS").read_text().splitlines():
 h,name=row.split()
 need(Path(name).name==name,"manifest path")
 pin(here/name,h)
pin(checker/'check-paths.cpp','4cdd2bfd143531c76515c17835c5d067eeb3af875480f1fbbfe73392d30dc7ad')
pin(checker/'oracle.patch','b670eff87e8ca9667b9ce36bfc9c685ea1da0934c15fa9aa8fcb7df83638f63f')
pin(checker/'audit-census.py','fead6d4060a73d842e22dfb7d67f4d4aaea9f2f0de65fb5be5e6d6a1b79fdf32')
pin(checker/'audit-run.py','9afe7d1e55597a4abba255ec3343c50e0a53a7da5472b2e23fe1fc002c5d2750')
pin(checker/'merge-ledger.py','00c757738c91ebd742f230f1fe3b8ccb5767c4bcecd1702075ad0cc021d89bad')
geometry=repo/"research/dot/u24-geometry.hpp"
pin(geometry,"be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(here/"census.txt","b080f24f69fae6ff165e2600c0f0facac02cc146a76624ff967f96668f654ec6")
pin(here/"rank4-ledger.tsv","7bed0e2d76e3f13307273ba01a914d84efa1d9072ab77723b9482207643ca280")
env={k:v for k,v in os.environ.items() if not (k.startswith(("ANCHOR","ZERO","SPECIAL","ROOT_","FIRST_","FORK_","THIRD_")) or k in {"NO_ORIENT","CENSUS","CUT_PLAN","BLOCK_PLAN","FILTER_PARITY","END_EXACT"})}
def run(args,output=None,extra=None):
 return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def python(name,*args,output=None):
 run([sys.executable,"-B",checker/name,*args],output)
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/"bank-build";build.mkdir()
  run([sys.executable,"-B",repo/"continuation/build-w7d5-55.py",build])
  bank=build/"bank55.tsv"
 pin(bank,"b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c")
 cc=[env.get("CXX","g++"),"-std=c++20","-O3","-I",geometry.parent]
 fast=d/"fast"
 run([*cc,checker/"check-paths.cpp","-o",fast])
 census=d/"census.txt"
 with census.open("wb") as f:run([fast,bank,"55","0"],f,{"ANCHOR":"1","SPECIAL_RANK":"4","CENSUS":"1"})
 need(census.read_bytes()==(here/"census.txt").read_bytes(),"ordered census mismatch")
 python("audit-census.py",bank,census,4)
 python("merge-ledger.py",4,census,d/"audited.tsv",d/"open.tsv",here/"rank4-ledger.tsv")
 need((d/"audited.tsv").read_bytes()==(here/"rank4-ledger.tsv").read_bytes(),"ledger audit mismatch")
 need(len((d/"open.tsv").read_text().splitlines())==1,"ledger not exhaustive")
 def replay(bin,stem,oracle=False):
  plan=d/(stem+".plan");lines=[]
  for p in (0,1):
   for j in (0,1,2):
    prefix=d/f"{stem}-p{p}j{j}";lst=prefix.with_suffix(".list")
    lst.write_text("".join(f"{i}\n" for i in range(79)))
    lines.append(f"{p} {j} 0 {lst} {prefix.with_suffix('.log')} {prefix.with_suffix('.out')}")
  plan.write_text("\n".join(lines)+"\n")
  e={"ANCHOR":"1","SPECIAL_RANK":"4","ANCHOR_MAX_WORKERS":"2","ANCHOR_LIST_PLAN":str(plan)}
  if oracle:e["SPECIAL_VERIFY"]="1"
  run([bin,bank,"55","0"],extra=e)
  with (d/(stem+".tsv")).open("w") as f:python("audit-run.py",census,plan,output=f)
  need((d/(stem+".tsv")).read_bytes()==(here/"rank4-ledger.tsv").read_bytes(),stem+" exact replay mismatch")
  print(stem+": all 474 exact depth vectors match, zero terminal paths",flush=True)
 replay(fast,"fast")
 if a.oracle:
  oracle_src=d/"oracle.cpp";oracle=d/"oracle"
  with (checker/"oracle.patch").open("rb") as f:
   subprocess.run(["patch","-o",str(oracle_src),str(checker/"check-paths.cpp")],stdin=f,check=True)
  run([*cc,oracle_src,"-o",oracle])
  replay(oracle,"oracle",True)
 print("C1018 verified: complete rank-four special-profile exclusion, not a new global bound.",flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True)
 need(not any(a.work_dir.iterdir()),"work directory must be empty")
 check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix="c1018-") as d:check(Path(d))
