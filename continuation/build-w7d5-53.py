#!/usr/bin/env python3
"""Rebuild and audit the normalized U53 bank/censuses in an empty output directory."""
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
subprocess.run([sys.executable,cont/"eligible-w7d5-53.py",d/"profiles13.tsv",d/"eligible53.tsv"],check=True)
subprocess.run([sys.executable,cont/"eligible-w7d5-prefix.py","53","13","7",d/"profiles13.tsv",d/"target-eligible53.tsv",d/"allowed53.tsv"],check=True)
if (d/"target-eligible53.tsv").read_bytes()!=(d/"eligible53.tsv").read_bytes():raise SystemExit("eligible profile list differs")
apply(d/"profiles.cpp",cont/"w7d5-target-prefix.patch",d/"target.cpp")
subprocess.run([*cc,d/"target.cpp","-o",d/"target"],check=True)
subprocess.run([d/"target","13",d/"bank53.tsv","7",d/"eligible53.tsv",d/"allowed53.tsv"],check=True)
pin(d/"bank53.tsv","0240d6977bc94f2c4c656b146f54ea9722533aaf1cde0a4e4ee6feaa37cc5741")
subprocess.run([sys.executable,cont/"eligible-w7d5-53.py",d/"profiles13.tsv",d/"eligible53.tsv",d/"bank53.tsv"],check=True)
prev=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50/w7d5-normal.patch",*[cont/n for n in ["w7d5-normal51.patch","w7d5-normal52.patch","w7d5-normal53.patch","w7d5-normal53-lazy.patch","w7d5-normal53-coarse.patch","w7d5-normal53-split.patch","w7d5-normal53-split-list.patch","w7d5-normal53-split-block.patch","w7d5-normal53-first-memo.patch","w7d5-normal53-prefix.patch","w7d5-normal53-shard-plan.patch","w7d5-normal53-sparse.patch","w7d5-normal53-compact.patch","w7d5-normal53-block-plan.patch"]]]):
 nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
subprocess.run([*cc,prev,"-o",d/"normal53"],check=True)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST","FIRST_SPLIT","FIRST_CENSUS","FIRST_FROM","FIRST_TO","FIRST_LIST","FIRST_BLOCK_FROM","FIRST_BLOCK_TO","FIRST_PLAN","BLOCK_PLAN"}}
for s,h in [(0,"72dc9ac4976dbefe8b4c8ab7f190501d8530c9e87c5446124f15f4052a8cfd1e"),(1,"67fc12aa4262e3f9fe5b83b212f9c5bc7c89921a900cb5896065f41701b3dc23")]:
 census=d/f"census53s{s}.txt"
 census.write_bytes(subprocess.check_output([d/"normal53",d/"bank53.tsv","53",str(s)],env=dict(env,CENSUS="1")))
 pin(census,h)
 subprocess.run([sys.executable,cont/"audit-w7d5-53-census.py",d/"bank53.tsv",str(s),census],check=True)
print("U53 filtered bank/censuses audited. Exact root exclusions require exact searches.")
