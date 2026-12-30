#!/usr/bin/env python3
"""Verify the complete W7/D4/U58 oriented root ledger and optionally replay."""
import argparse
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys

p=argparse.ArgumentParser(description=__doc__)
m=p.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true",help="rebuild both ordered censuses and audit all ledger rows; no DFS")
m.add_argument("--slice",type=int,nargs=3,metavar=("PATTERN","LO","HI"))
p.add_argument("--bank",type=Path,help="use a checksum-matched restricted cap-13 bank instead of regenerating")
a=p.parse_args()
here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research/dot"; cont=repo/"continuation"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
normal=repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch"
ledgers=[cont/f"weight-seven-four-joins-u58-pattern{i}-roots.tsv" for i in range(3)]
def need(ok,msg):
    if not ok: raise SystemExit(msg)
def pin(path,h):
    with path.open("rb") as f:
        need(file_digest(f,"sha256").hexdigest()==h,"hash mismatch: "+str(path))
for path,h in [
    (shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e"),
    (shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c"),
    (source,"da6d1878edbd6a00c36851ebf2dbc9eca689f80e99c46bdeaac9afbaffb8f552"),
    (normal,"43dfc761cfea74bc2b3f5564d518f6b0f4688bf5aa7f8a3a416a867caef0eae6"),
    (cont/"w7d4-qcap.patch","4d5f905f09802559638b3a7aa446980e6bce199adfb2cf353229d406746468ab"),
    (cont/"w7d4-stream-u58.patch","4bdf86b1625ee6e426166f3d5c67d451415868dfe618ef5ddd1f6c4734e48019"),
    (cont/"w7d4-orient-u58.patch","32183ee0b2e4819520e8c5d2caa50cd47913fa6f120053be954c3edfd8390f89"),
    (cont/"audit-w7d4-census58.py","59f888b689340ab5d9a334412260a658b9cc6db6be2873a53597fe189646cc0a"),
    (cont/"audit-w7d4-roots58.py","3ae2f9fe63971739b54ed3084d12e82bdb6dee80c6daf3e8b9683cb41d83b37f"),
    (ledgers[0],"1c850998736bbcd58bc1e2379b73639e33b1c46ed7f9457c4983bf4b62fe2678"),
    (ledgers[1],"f6918429fb7b13966199376a405df83828c89162f81520b8e5a9f39cc69c50c7"),
    (ledgers[2],"19afd7dfa4a0a2926b291cf3b3438f8644aebe0ddf6ea574eb0aaa07702059d0")]: pin(path,h)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
with TemporaryDirectory(prefix="c1007-") as tmp:
    d=Path(tmp)
    def apply(src,patch,dest):
        with patch.open("rb") as f:
            subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    apply(shared/"corridor-blocks.cpp",cont/"w7d4-qcap.patch",d/"bank.cpp")
    apply(source,normal,d/"normal.cpp")
    apply(d/"normal.cpp",cont/"w7d4-stream-u58.patch",d/"stream.cpp")
    apply(d/"stream.cpp",cont/"w7d4-orient-u58.patch",d/"orient.cpp")
    for src,name in [(d/"bank.cpp","bank"),(d/"orient.cpp","exact")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    bank=a.bank.resolve() if a.bank else d/"bank13.tsv"
    if not a.bank: subprocess.run([d/"bank","13",bank,"2"],check=True)
    pin(bank,"d3b3ebf968015f0298707deef15ae2d07d57cee823f380ad9e6e0585e0c8a91c")
    cmd=[d/"exact",bank,"7","58"]
    census=d/"census58.txt"
    census.write_bytes(subprocess.check_output(cmd,env=dict(env,CENSUS="1")))
    pin(census,"a74c0adf1b53b718ea4c31005f092f29a94b260c89ffcb2ad93dd3825bc07659")
    subprocess.run([sys.executable,"-B",cont/"audit-w7d4-census58.py",bank,census],check=True)
    roots=census.read_text().splitlines()[6:]
    need(len(roots)==1327,"root count")
    counts=[]
    expected=[[1327,33350552,2719374,3037,0],[1327,6501013,3475247,5463,0],[1327,658383,194191,619,0]]
    for i,ledger in enumerate(ledgers):
        ls=ledger.read_text().splitlines()
        need(ls[0]=="pattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5","ledger header")
        rows=[list(map(int,l.split())) for l in ls[1:]]
        need(len(rows)==1327 and all(len(r)==8 and r[:3]==[i,j,int(roots[j].split()[2])] and r[3]==1 and r[-1]==0 and min(r)>=0 for j,r in enumerate(rows)),"invalid ledger")
        need([sum(r[k] for r in rows) for k in range(3,8)]==expected[i],"ledger totals")
        counts.append(rows)
    print("All 3981 exact root-pattern rows reconcile with both censuses.",flush=True)
    if not a.smoke:
        slices=[a.slice] if a.slice else [(p,0,1327) for p in range(3)]
        for p,lo,hi in slices:
            need(0<=p<3 and 0<=lo<hi<=1327,"invalid slice")
            r=subprocess.run([*cmd,str(p),str(lo),str(hi)],env=env,text=True,capture_output=True,check=True)
            out=d/"run.out"; err=d/"run.err"
            out.write_text(r.stdout);err.write_text(r.stderr)
            v=subprocess.check_output([sys.executable,"-B",cont/"audit-w7d4-roots58.py",str(p),str(lo),str(hi),census,out,err],text=True)
            rows=[list(map(int,l.split())) for l in v.splitlines()]
            need(rows==counts[p][lo:hi],"direct slice visit vectors mismatch")
            print(f"Exact pattern {p}, roots [{lo},{hi}) replay verified.",flush=True)
print("C1007 audit passed." if a.smoke else "C1007 exact replay passed.")
