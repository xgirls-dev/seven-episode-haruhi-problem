#!/usr/bin/env python3
"""Rebuild and audit the normalized U54 target-filtered bank/census in an empty output directory."""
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
subprocess.run([sys.executable,cont/"eligible-w7d5-prefix.py","54","14","6",d/"profiles13.tsv",d/"eligible54.tsv",d/"allowed54.tsv"],check=True)
apply(d/"profiles.cpp",cont/"w7d5-target-prefix.patch",d/"target.cpp")
subprocess.run([*cc,d/"target.cpp","-o",d/"target"],check=True)
subprocess.run([d/"target","14",d/"bank54.tsv","6",d/"eligible54.tsv",d/"allowed54.tsv"],check=True)
pin(d/"bank54.tsv","8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156")
subprocess.run([sys.executable,cont/"audit-w7d5-54-bank.py",d/"profiles13.tsv",d/"eligible54.tsv",d/"bank54.tsv"],check=True)
prev=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50/w7d5-normal.patch",*[cont/n for n in ["w7d5-normal51.patch","w7d5-normal52.patch","w7d5-normal53.patch","w7d5-normal53-lazy.patch","w7d5-normal53-coarse.patch","w7d5-normal53-split.patch","w7d5-normal53-split-list.patch","w7d5-normal53-split-block.patch","w7d5-normal53-first-memo.patch","w7d5-normal53-prefix.patch","w7d5-normal53-shard-plan.patch","w7d5-normal53-sparse.patch","w7d5-normal53-compact.patch","w7d5-normal53-block-plan.patch","w7d5-normal54.patch"]]]):
 nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
subprocess.run([*cc,prev,"-o",d/"normal54"],check=True)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST","FIRST_SPLIT","FIRST_CENSUS","FIRST_FROM","FIRST_TO","FIRST_LIST","FIRST_BLOCK_FROM","FIRST_BLOCK_TO","FIRST_PLAN","BLOCK_PLAN"}}
census=d/"census54s0.txt"
census.write_bytes(subprocess.check_output([d/"normal54",d/"bank54.tsv","54","0"],env=dict(env,CENSUS="1")))
pin(census,"7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d")
subprocess.run([sys.executable,cont/"audit-w7d5-54-census.py",d/"bank54.tsv","0",census],check=True)
print("U54 filtered bank/census audited; no root exclusion inferred.")
