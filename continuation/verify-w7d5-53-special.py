#!/usr/bin/env python3
"""Replay all U53 special S1 reductions other than the zero-deficit A/B rotor."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import os, subprocess, sys
cont=Path(__file__).resolve().parent
repo=cont.parent
shared=repo/"research/dot"
prev=repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50"
src=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
def need(v,msg):
 if not v:raise SystemExit(msg)
def pin(p,h):need(sha256(p.read_bytes()).hexdigest()==h,"hash mismatch "+p.name)
with TemporaryDirectory(prefix="w7d5-53-special-") as tmp:
 d=Path(tmp)
 def apply(source,patch,dest):
  with patch.open("rb") as f:subprocess.run(["patch","-o",dest,source],stdin=f,check=True)
 def build(source,name):subprocess.run([os.getenv("CXX","g++"),"-std=c++20","-O3","-I",shared,source,"-o",d/name],check=True)
 def run(name,*args):return subprocess.check_output([d/name,*map(str,args)],text=True)
 apply(shared/"corridor-blocks.cpp",cont/"w7d5-q0-census.patch",d/"q0.cpp")
 apply(d/"q0.cpp",cont/"w7d5-q0-repeat-filter.patch",d/"repeat-filter.cpp")
 apply(shared/"corridor-blocks.cpp",cont/"w7d4-qcap.patch",d/"qcap.cpp")
 apply(d/"qcap.cpp",cont/"w7d4-profiles.patch",d/"profiles.cpp")
 for a,b in [("q0.cpp","q0"),("repeat-filter.cpp","filter"),("profiles.cpp","profiles")]:build(d/a,b)
 print(run("q0",13,d/"q0.tsv"),end="")
 pin(d/"q0.tsv","78e914697987cc3648bff834b61c96977491de470760981f04525b34ad7e3a1e")
 subprocess.run([sys.executable,cont/"audit-w7d5-53-resource.py",d/"q0.tsv",d/"eligible.tsv"],check=True)
 print(run("filter",13,d/"repeat.tsv",d/"eligible.tsv"),end="")
 pin(d/"repeat.tsv","30774a0f5f1ebd83568aee9dcc41895ec95c8376ab91f2828b07ea3471114bf8")
 print(run("profiles",7,d/"small.tsv",0),end="")
 pin(d/"small.tsv","d55abb2e548cd3fa47092abcf9bb2678aa3dbdfbc68ef0507bafa7b1cba22b3f")
 apply(src,prev/"w7d5-literal-small.patch",d/"lit0.cpp")
 apply(d/"lit0.cpp",cont/"w7d5-literal51.patch",d/"lit1.cpp")
 apply(d/"lit1.cpp",cont/"w7d5-literal52.patch",d/"lit2.cpp")
 apply(d/"lit2.cpp",cont/"w7d5-literal53.patch",d/"literal.cpp")
 apply(d/"literal.cpp",cont/"w7d5-repeat53.patch",d/"repeat.cpp")
 apply(d/"literal.cpp",cont/"w7d5-one-overlap52.patch",d/"overlap.cpp")
 apply(d/"literal.cpp",cont/"w7d5-long-cycle52.patch",d/"c0.cpp")
 apply(d/"c0.cpp",cont/"w7d5-cycle53.patch",d/"cycle.cpp")
 for name in ["literal","repeat","overlap","cycle"]:build(d/(name+".cpp"),name)
 joins=["joins 3 8","joins 4 44","joins 5 296","joins 6 2312"]
 cases=[
 ("repeat","repeat.tsv",(53,13,1),["bank 223","4 0 1 0 223 43607 6802 9 0 0","3 2 0 0 223 2720 1953 13 0 0"]),
 ("overlap","small.tsv",(53,7,0),["bank 43","4 0 1 0 43 8057 184 0 0 0","3 2 0 0 43 516 194 0 0 0"]),
 ("literal","small.tsv",(52,5,0),["bank 10","4 0 1 0 10 867 16 0 0 0","3 2 0 0 10 31 8 0 0 0"]),
 ("literal","small.tsv",(45,7,0),["bank 499","4 0 1 0 499 234458 417987 30681 4 0","3 2 0 0 499 21768 118617 18012 6 0"]),
 ("literal","small.tsv",(35,4,0),["bank 43","4 0 1 0 43 7941 3989 722 10 0","3 2 0 0 43 545 1388 792 22 0"]),
 ("cycle","small.tsv",(),"""bank 43
visits 43 6091 168 0 0 0
4 34 3 0 3 0 0 4 0
4 40 4 0 2 0 1 4 0
4 40 4 0 3 0 0 12 0
4 45 7 0 3 0 0 4 0
5 44 4 0 4 0 0 4 0
closure signatures 5 surviving 0
visits 43 439 180 0 0 0
4 40 4 0 1 2 0 4 0
4 40 4 0 3 0 0 8 0
5 45 6 0 3 1 0 1 0
closure signatures 3 surviving 0""".splitlines())]
 for name,bank,args,expected in cases:
  result=[line.strip() for line in run(name,d/bank,*args).splitlines()]
  need(result==joins+expected,"replay mismatch: "+name+str(args))
  print("Verified",name,*args,flush=True)
print("U53 special reductions replayed; S0 and zero-deficit rotor remain separate.")
