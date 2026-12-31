#!/usr/bin/env python3
"""Audit and replay the dual required-special intervals P0 proof."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse, os, subprocess, sys
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__)
a.add_argument("--existing-bank",type=Path,help="exact U55 bank file (SHA-256 required)")
a.add_argument("--oracle",action="store_true",help="also replay all pattern-0 roots with the resource oracle")
a.add_argument("--smoke",action="store_true",help="skip full path replay; audit complete exact oracle coverage")
a.add_argument("--repo-root",type=Path,default=here.parents[1],help="repository root containing geometry and bank builder")
a.add_argument("--continuation",type=Path,help="directory with pinned independent geometry/partition audit scripts (default: repository continuation)")
a.add_argument("--work-dir",type=Path,help="output directory (must be empty)")
a=a.parse_args()
repo=a.repo_root.resolve()
cont=(a.continuation or repo/"continuation").resolve()
def need(ok,msg):
 if not ok:raise SystemExit(msg)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,"hash mismatch: "+str(p))
for row in (here/"SHA256SUMS").read_text().splitlines():
 h,name=row.split();need(Path(name).name==name,"manifest path");pin(here/name,h)
geometry=repo/"research/dot/u24-geometry.hpp"
pin(geometry,"be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(here/"census.txt","5818b859419a6d2dcfedb87115771e2494c6f589f61b37adfa5a4af83a9918e6")
pin(here/"p0-ledger.tsv","da21f4bbb7057922fd934b1fe34a6ad024a9ab3efd0b5e0386a44cac54487131")
env={k:v for k,v in os.environ.items() if not (k.startswith(("ANCHOR","ZERO","SPECIAL","ROOT_","FIRST_","FORK_","THIRD_")) or k in {"NO_ORIENT","CENSUS","CUT_PLAN","BLOCK_PLAN","FILTER_PARITY","END_EXACT"})}
def run(args,output=None,extra=None):
 return subprocess.run(list(map(str,args)),check=True,env=dict(env,**(extra or {})),stdout=output)
def python(name,*args,output=None):
 run([sys.executable,"-B",here/name,*args],output)
def pycont(name,*args):
 run([sys.executable,"-B",cont/name,*args])
def check(d):
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/"bank-build";build.mkdir()
  run([sys.executable,"-B",cont/"build-w7d5-55.py",build])
  bank=build/"bank55.tsv"
 pin(bank,"b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c")
 cc=[env.get("CXX","g++"),"-std=c++20","-O3","-I",geometry.parent]
 fast=d/"fast"
 run([*cc,here/"check-paths.cpp","-o",fast])
 census=d/"census.txt"
 group={"ANCHOR":"1","SPECIAL_LO":"12","SPECIAL_HI":"15","SPECIAL_SECOND_LO":"17","SPECIAL_SECOND_HI":"17"}
 with census.open("wb") as f:run([fast,bank,"55","0"],f,dict(group,CENSUS="1"))
 need(census.read_bytes()==(here/"census.txt").read_bytes(),"ordered census mismatch")
 python("audit-census.py",bank,census,12,15,17,17)
 python("merge-ledger.py",12,15,17,17,census,d/"audited.tsv",d/"open.tsv",here/"p0-ledger.tsv")
 need((d/"audited.tsv").read_bytes()==(here/"p0-ledger.tsv").read_bytes(),"oracle ledger audit mismatch")
 lines=(d/"open.tsv").read_text().splitlines()[1:]
 need(len(lines)==303 and all(l.startswith("1\t") for l in lines),"pattern-0 ledger not exhaustive")
 print("All 303 pattern-0 oracle rows audited.",flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+".plan");lines=[]
  for j in (0,1,2):
   prefix=d/f"{stem}-p0j{j}";lst=prefix.with_suffix(".list")
   lst.write_text("".join(f"{i}\n" for i in range(101)))
   lines.append(f"0 {j} 0 {lst} {prefix.with_suffix('.log')} {prefix.with_suffix('.out')}")
  plan.write_text("\n".join(lines)+"\n")
  e=dict(group,ANCHOR_MAX_WORKERS="2",ANCHOR_LIST_PLAN=str(plan))
  if oracle:e["SPECIAL_VERIFY"]="1"
  run([bin,bank,"55","0"],extra=e)
  with (d/(stem+".tsv")).open("w") as f:python("audit-run.py",census,plan,output=f)
  need((d/(stem+".tsv")).read_bytes()==(here/"p0-ledger.tsv").read_bytes(),stem+" exact replay mismatch")
  print(stem+": all 303 exact depth vectors match, zero terminal paths",flush=True)
 replay(fast,"fast")
 if a.oracle:
  oracle_src=d/"oracle.cpp";oracle=d/"oracle"
  with (here/"oracle.patch").open("rb") as f:subprocess.run(["patch","-o",str(oracle_src),str(here/"check-paths.cpp")],stdin=f,check=True)
  run([*cc,oracle_src,"-o",oracle]);replay(oracle,"oracle",True)
 print("C1022 verified: complete two-required-interval pattern-0 exclusion, not a new global bound.",flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),"work directory must be empty");check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix="c1022-") as d:check(Path(d))
