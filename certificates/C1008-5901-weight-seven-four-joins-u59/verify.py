#!/usr/bin/env python3
"""Verify the complete W7/D4/U59 oriented root ledger and optionally replay."""
import argparse
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys

p=argparse.ArgumentParser(description=__doc__)
m=p.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true",help="rebuild both ordered censuses and audit all ledger rows; no DFS")
m.add_argument("--slice",type=int,nargs=3,metavar=("PATTERN","LO","HI"))
p.add_argument("--bank",type=Path,help="use a checksum-matched eligible cap-14 bank instead of regenerating")
a=p.parse_args()
here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research/dot"; cont=repo/"continuation"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
normal=repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch"
ledgers=[cont/f"weight-seven-four-joins-u59-pattern{i}-roots.tsv" for i in range(3)]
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
    (cont/"w7d4-profiles.patch","06ee7975d5f8d4c23edba32cb690f5206dee4542a220cf39b81d85ce7b58b502"),
    (cont/"eligible-profiles.py","6c645815a33e9b6c104050b6b999cb4be6a92d104be0163049573fde1aff0358"),
    (cont/"w7d4-list-u58.patch","beee048472763dfcab32eade86a437e149b808a3e6d1043ebaa5e8aef2948ca5"),
    (cont/"w7d4-eligible-u59.patch","02922f6a614052b8ef8501579699aab2bb5f4b8c2f8fee20bf1b7be368c5cb4a"),
    (cont/"profiles14-q1.tsv","a98bbcc9174a16671ded8cc00b9bc1bab8e0b30f226c627808825730f0b0d65a"),
    (cont/"eligible59.txt","d50a85b968cdb6905c9e69b6c9b9678918be6c37f4483fa7ef9b596e38236f16"),
    (cont/"audit-w7d4-census59.py","71570715c4e0b2f1c36956b52de063e11c2018d9ae19e65fdc4ca5d007f2ce36"),
    (cont/"audit-w7d4-roots59.py","de6d000d98861421f160a07c7c539892a92e9796b68993eb2a7c9fdda34ca3b3"),
    (ledgers[0],"b3d1dada1ea8add1abbcba05239cdde78596db7613a2f99435a43873254bb973"),
    (ledgers[1],"1c16193ee427ee9c6b2f76cfefad369e5e1cb7d53b646e689760e0fd1d0c47e6"),
    (ledgers[2],"9c60a464426032b8ca78d2b62ce89028377681e666841081a987e3823a950126")]: pin(path,h)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
with TemporaryDirectory(prefix="c1008-") as tmp:
    d=Path(tmp)
    def apply(src,patch,dest):
        with patch.open("rb") as f:
            subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    apply(shared/"corridor-blocks.cpp",cont/"w7d4-qcap.patch",d/"qcap.cpp")
    apply(d/"qcap.cpp",cont/"w7d4-profiles.patch",d/"bank.cpp")
    apply(source,normal,d/"normal.cpp")
    apply(d/"normal.cpp",cont/"w7d4-stream-u58.patch",d/"stream.cpp")
    apply(d/"stream.cpp",cont/"w7d4-orient-u58.patch",d/"orient.cpp")
    apply(d/"orient.cpp",cont/"w7d4-list-u58.patch",d/"list.cpp")
    apply(d/"list.cpp",cont/"w7d4-eligible-u59.patch",d/"eligible.cpp")
    for src,name in [(d/"bank.cpp","bank"),(d/"eligible.cpp","exact")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    bank=a.bank.resolve() if a.bank else d/"bank14.tsv"
    profilefile=cont/"profiles14-q1.tsv"
    if not a.bank:
        full=d/"profiles.tsv"
        subprocess.run([d/"bank","14",full,"1","profiles"],check=True)
        pin(full,"a98bbcc9174a16671ded8cc00b9bc1bab8e0b30f226c627808825730f0b0d65a")
        profilefile=full
    selection=d/"eligible.txt"
    selection.write_bytes(subprocess.check_output([sys.executable,cont/"eligible-profiles.py","59","14","1",profilefile]))
    pin(selection,"d50a85b968cdb6905c9e69b6c9b9678918be6c37f4483fa7ef9b596e38236f16")
    if not a.bank: subprocess.run([d/"bank","14",bank,"1",selection],check=True)
    pin(bank,"0329d8b1bdb0e1bf56c6c59cbd7e141ff123dcc2a98f8257511f71c31889e1de")
    cmd=[d/"exact",bank,"7","59"]
    census=d/"census59.txt"
    census.write_bytes(subprocess.check_output(cmd,env=dict(env,CENSUS="1")))
    pin(census,"780b2265576c231291e38b86855eccccbe8f08dec074db176226a66981ced73b")
    subprocess.run([sys.executable,"-B",cont/"audit-w7d4-census59.py",bank,profilefile,census],check=True)
    roots=census.read_text().splitlines()[6:]
    need(len(roots)==2093,"root count")
    counts=[]
    expected=[[2093,88339511,7246480,4427,0],[2093,17142583,8731828,8717,0],[2093,1794994,503241,1247,0]]
    for i,ledger in enumerate(ledgers):
        ls=ledger.read_text().splitlines()
        need(ls[0]=="pattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5","ledger header")
        rows=[list(map(int,l.split())) for l in ls[1:]]
        need(len(rows)==2093 and all(len(r)==8 and r[:3]==[i,j,int(roots[j].split()[2])] and r[3]==1 and r[-1]==0 and min(r)>=0 for j,r in enumerate(rows)),"invalid ledger")
        need([sum(r[k] for r in rows) for k in range(3,8)]==expected[i],"ledger totals")
        counts.append(rows)
    print("All 6279 exact root-pattern rows reconcile with both censuses.",flush=True)
    if not a.smoke:
        slices=[a.slice] if a.slice else [(p,0,2093) for p in range(3)]
        for p,lo,hi in slices:
            need(0<=p<3 and 0<=lo<hi<=2093,"invalid slice")
            r=subprocess.run([*cmd,str(p),str(lo),str(hi)],env=env,text=True,capture_output=True,check=True)
            out=d/"run.out"; err=d/"run.err"
            out.write_text(r.stdout);err.write_text(r.stderr)
            v=subprocess.check_output([sys.executable,"-B",cont/"audit-w7d4-roots59.py",str(p),str(lo),str(hi),census,out,err],text=True)
            rows=[list(map(int,l.split())) for l in v.splitlines()]
            need(rows==counts[p][lo:hi],"direct slice visit vectors mismatch")
            print(f"Exact pattern {p}, roots [{lo},{hi}) replay verified.",flush=True)
print("C1008 audit passed." if a.smoke else "C1008 exact replay passed.")
