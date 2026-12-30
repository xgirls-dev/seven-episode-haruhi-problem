#!/usr/bin/env python3
"""Rebuild and audit the normalized U55 target-filtered bank/census in an empty output directory."""
from pathlib import Path
from hashlib import sha256
import os, subprocess, sys
cont=Path(__file__).resolve().parent
repo=cont.parent; shared=repo/"research/dot"
d=Path(sys.argv[1]).resolve();d.mkdir(parents=True,exist_ok=True)
def pin(path,h):
 if sha256(path.read_bytes()).hexdigest()!=h:raise SystemExit("hash mismatch: "+str(path))
def apply(src,pa,dest):
 with pa.open("rb") as f:subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
cc=[os.getenv("CXX","g++"),"-std=c++20","-O3","-I",shared]
apply(shared/"corridor-blocks.cpp",cont/"w7d4-qcap.patch",d/"qcap.cpp")
apply(d/"qcap.cpp",cont/"w7d4-profiles.patch",d/"profiles.cpp")
subprocess.run([*cc,d/"profiles.cpp","-o",d/"profiles"],check=True)
if not (d/"profiles13.tsv").exists():
 subprocess.run([d/"profiles","13",d/"profiles13.tsv","7","profiles"],check=True)
pin(d/"profiles13.tsv","3c1ceea74c201bbf4bc6ff23f38af931137b6a7de96e3ce46c4a11a4615db93a")
subprocess.run([sys.executable,cont/"eligible-w7d5-prefix.py","55","15","5",d/"profiles13.tsv",d/"eligible55.tsv",d/"allowed55.tsv"],check=True)
apply(d/"profiles.cpp",cont/"w7d5-target-prefix.patch",d/"target.cpp")
subprocess.run([*cc,d/"target.cpp","-o",d/"target"],check=True)
subprocess.run([d/"target","15",d/"bank55.tsv","5",d/"eligible55.tsv",d/"allowed55.tsv"],check=True)
pin(d/"bank55.tsv","b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c")
subprocess.run([sys.executable,cont/"audit-w7d5-55-bank.py",d/"profiles13.tsv",d/"eligible55.tsv",d/"bank55.tsv"],check=True)
prev=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50/w7d5-normal.patch",*[cont/n for n in ["w7d5-normal51.patch","w7d5-normal52.patch","w7d5-normal53.patch","w7d5-normal53-lazy.patch","w7d5-normal53-coarse.patch","w7d5-normal53-split.patch","w7d5-normal53-split-list.patch","w7d5-normal53-split-block.patch","w7d5-normal53-first-memo.patch","w7d5-normal53-prefix.patch","w7d5-normal53-shard-plan.patch","w7d5-normal53-sparse.patch","w7d5-normal53-compact.patch","w7d5-normal53-block-plan.patch","w7d5-normal54.patch","w7d5-normal55.patch"]]]):
 nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
subprocess.run([*cc,prev,"-o",d/"normal55"],check=True)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST","FIRST_SPLIT","FIRST_CENSUS","FIRST_FROM","FIRST_TO","FIRST_LIST","FIRST_BLOCK_FROM","FIRST_BLOCK_TO","FIRST_PLAN","BLOCK_PLAN"}}
census=d/"census55s0.txt"
census.write_bytes(subprocess.check_output([d/"normal55",d/"bank55.tsv","55","0"],env=dict(env,CENSUS="1")))
pin(census,"c3385283249ba9d47f684da2f6295e3d1c2ab5ae4327f736667ffe0d218da590")
subprocess.run([sys.executable,cont/"audit-w7d5-55-census.py",d/"bank55.tsv",census],check=True)
print("U55 filtered bank/census audited; no root exclusion inferred.")
