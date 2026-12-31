#!/usr/bin/env python3
"""Audit and replay the grouped ranks 12–15 pattern-1 proof."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse, os, subprocess, sys
here=Path(__file__).resolve().parent
a=argparse.ArgumentParser(description=__doc__)
a.add_argument("--existing-bank",type=Path,help="exact U55 bank file (SHA-256 required)")
a.add_argument("--oracle",action="store_true",help="also replay all pattern-1 roots with the resource oracle")
a.add_argument("--smoke",action="store_true",help="skip full path replay; audit complete exact interval and representative coverage")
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
for n,h in {"w7d5_anchor_first_geometry.py":"68195a504327df6ba47fd986ccc2120a989cd52c30fa1fed787153ed3f87f5a2","w7d5_54_first_geometry.py":"04b2ae59a49e04284a60a9d31bccea61869c99f33c6adebae62e8d69f6434aa8","merge-w7d5-anchor-reps.py":"be308bbca6a7b3196be5191816c2b5cf20747909dcd74229e3cab36461369a42","merge-w7d5-anchor-blocks.py":"e427c60ecef12154224ed6a6793a067bd64b436c7453a71f360da8cd780ed313"}.items():pin(cont/n,h)
pin(here/"census.txt","24b9f7529f1226880c3d6e88500d5c9856a3e850833ded2d9f0a23e4d9c8ffee")
pin(here/"p1-ledger.tsv","55e0ebccd298fbebed9c1c7bd9a739e3cf2ec4a7522f6068af90aa38fbcc426d")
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
 group={"ANCHOR":"1","SPECIAL_LO":"12","SPECIAL_HI":"15"}
 with census.open("wb") as f:run([fast,bank,"55","0"],f,dict(group,CENSUS="1"))
 need(census.read_bytes()==(here/"census.txt").read_bytes(),"ordered census mismatch")
 python("audit-census.py",bank,census,12,15)
 pycont("merge-w7d5-anchor-blocks.py",census,6016133,here/"block-targets.txt",d/"blocks",here/"block-intervals.tsv")
 need(not (d/"blocks.missing.txt").read_text(),"interval gaps")
 pycont("merge-w7d5-anchor-reps.py",census,here/"selected.txt",d/"combined",here/"reps.tsv",d/"blocks.shards.tsv")
 need(not (d/"combined.missing.txt").read_text(),"representative gaps")
 need((d/"combined.reps.tsv").read_bytes()==(here/"reps.tsv").read_bytes(),"representative audit mismatch")
 need((d/"combined.roots.tsv").read_bytes()==(here/"partition-roots.tsv").read_bytes(),"partition root mismatch")
 python("merge-ledger.py",12,15,census,d/"audited.tsv",d/"open.tsv",here/"direct.tsv",d/"combined.roots.tsv")
 need((d/"audited.tsv").read_bytes()==(here/"p1-ledger.tsv").read_bytes(),"oracle ledger audit mismatch")
 lines=(d/"open.tsv").read_text().splitlines()[1:]
 need(len(lines)==354 and all(l.startswith("0\t") for l in lines),"pattern-1 ledger not exhaustive")
 print("All 354 pattern-1 oracle rows and 24 exact interval partitions audited.",flush=True)
 if a.smoke:return
 def replay(bin,stem,oracle=False):
  plan=d/(stem+".plan");lines=[]
  for j in (0,1,2):
   prefix=d/f"{stem}-p1j{j}";lst=prefix.with_suffix(".list")
   lst.write_text("".join(f"{i}\n" for i in range(118)))
   lines.append(f"1 {j} 0 {lst} {prefix.with_suffix('.log')} {prefix.with_suffix('.out')}")
  plan.write_text("\n".join(lines)+"\n")
  e=dict(group,ANCHOR_MAX_WORKERS="2",ANCHOR_LIST_PLAN=str(plan))
  if oracle:e["SPECIAL_VERIFY"]="1"
  run([bin,bank,"55","0"],extra=e)
  with (d/(stem+".tsv")).open("w") as f:python("audit-run.py",census,plan,output=f)
  need((d/(stem+".tsv")).read_bytes()==(here/"p1-ledger.tsv").read_bytes(),stem+" exact replay mismatch")
  print(stem+": all 354 exact depth vectors match, zero terminal paths",flush=True)
 replay(fast,"fast")
 if a.oracle:
  oracle_src=d/"oracle.cpp";oracle=d/"oracle"
  with (here/"oracle.patch").open("rb") as f:subprocess.run(["patch","-o",str(oracle_src),str(here/"check-paths.cpp")],stdin=f,check=True)
  run([*cc,oracle_src,"-o",oracle]);replay(oracle,"oracle",True)
 print("C1019 verified: complete grouped special-profile pattern-1 exclusion, not a new global bound.",flush=True)
if a.work_dir:
 a.work_dir.mkdir(parents=True,exist_ok=True);need(not any(a.work_dir.iterdir()),"work directory must be empty");check(a.work_dir.resolve())
else:
 with TemporaryDirectory(prefix="c1019-") as d:check(Path(d))
