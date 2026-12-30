#!/usr/bin/env python3
"""Verify the complete W7/D4/U60 oriented root ledger and optionally replay."""
import argparse
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys

p=argparse.ArgumentParser(description=__doc__)
m=p.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true",help="rebuild both ordered censuses and audit all ledger rows; no DFS")
m.add_argument("--slice",type=int,nargs=3,metavar=("PATTERN","LO","HI"))
p.add_argument("--bank",type=Path,help="use a checksum-matched eligible cap-15 bank instead of regenerating")
a=p.parse_args()
here=Path(__file__).resolve().parent
repo=here.parents[1]
shared=repo/"research/dot"; cont=repo/"continuation"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
normal=repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch"
ledgers=[cont/f"weight-seven-four-joins-u60-pattern{i}-roots.tsv" for i in range(3)]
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
    (cont/"w7d4-eligible-u60.patch","bfdb8167d56334683483159ab32553ae1daf51f4b3be923c831e68d4d95ceadb"),
    (cont/"profiles15-q0.tsv","7580ee436e613b7b6ac0127eb01c57f0165bd3f6b5190b882b82eb92ba4c12b7"),
    (cont/"eligible60.txt","6c169a1b9d868b7d83eaa4cc76f66b3bcb6a1fbe9b79b46c58eb86ce79cc9fcc"),
    (cont/"audit-w7d4-census60.py","80c3130b390723b9af78f0d94247c2261e56a626313fa9d69e555e4d368a2a9e"),
    (cont/"audit-w7d4-roots60.py","e86a0e67dc15fe5de47510ce5f7c9f724e44bcb6056b1a1f6fb3195c5dfb8369"),
    (ledgers[0],"79b0bc6f0d7def23acb7bee5873b135ea010e51db1f23940293368d37dc423d7"),
    (ledgers[1],"90077b850cc021cbaa933bdd9655d9ca6c13165f0fa8a5632c8d069b2274ab1b"),
    (ledgers[2],"9bcb7efab3c2a7bbb983e608dd121a97fa9a50242024d1102b9faadfb840db9a")]: pin(path,h)
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
with TemporaryDirectory(prefix="c1009-") as tmp:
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
    apply(d/"list.cpp",cont/"w7d4-eligible-u59.patch",d/"eligible59.cpp")
    apply(d/"eligible59.cpp",cont/"w7d4-eligible-u60.patch",d/"eligible.cpp")
    for src,name in [(d/"bank.cpp","bank"),(d/"eligible.cpp","exact")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    bank=a.bank.resolve() if a.bank else d/"bank15.tsv"
    profilefile=cont/"profiles15-q0.tsv"
    if not a.bank:
        full=d/"profiles.tsv"
        subprocess.run([d/"bank","15",full,"0","profiles"],check=True)
        pin(full,"7580ee436e613b7b6ac0127eb01c57f0165bd3f6b5190b882b82eb92ba4c12b7")
        profilefile=full
    selection=d/"eligible.txt"
    selection.write_bytes(subprocess.check_output([sys.executable,cont/"eligible-profiles.py","60","15","0",profilefile]))
    pin(selection,"6c169a1b9d868b7d83eaa4cc76f66b3bcb6a1fbe9b79b46c58eb86ce79cc9fcc")
    if not a.bank: subprocess.run([d/"bank","15",bank,"0",selection],check=True)
    pin(bank,"ea6faf2d614dba7aadd057395d3d08a2587bc9c6cc43a5b8035f9b725d705422")
    cmd=[d/"exact",bank,"7","60"]
    census=d/"census60.txt"
    census.write_bytes(subprocess.check_output(cmd,env=dict(env,CENSUS="1")))
    pin(census,"847a03d141301b32e77758a43e15530c218a9f0ef812507319496e8e739cbc32")
    subprocess.run([sys.executable,"-B",cont/"audit-w7d4-census60.py",bank,profilefile,census],check=True)
    roots=census.read_text().splitlines()[6:]
    need(len(roots)==2392,"root count")
    counts=[]
    expected=[[2392,168748547,23267310,78595,0],[2392,32190189,26513742,126242,0],[2392,3580351,1545875,15851,0]]
    for i,ledger in enumerate(ledgers):
        ls=ledger.read_text().splitlines()
        need(ls[0]=="pattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5","ledger header")
        rows=[list(map(int,l.split())) for l in ls[1:]]
        need(len(rows)==2392 and all(len(r)==8 and r[:3]==[i,j,int(roots[j].split()[2])] and r[3]==1 and r[-1]==0 and min(r)>=0 for j,r in enumerate(rows)),"invalid ledger")
        need([sum(r[k] for r in rows) for k in range(3,8)]==expected[i],"ledger totals")
        counts.append(rows)
    print("All 7176 exact root-pattern rows reconcile with both censuses.",flush=True)
    if not a.smoke:
        slices=[a.slice] if a.slice else [(p,0,2392) for p in range(3)]
        for p,lo,hi in slices:
            need(0<=p<3 and 0<=lo<hi<=2392,"invalid slice")
            r=subprocess.run([*cmd,str(p),str(lo),str(hi)],env=env,text=True,capture_output=True,check=True)
            out=d/"run.out"; err=d/"run.err"
            out.write_text(r.stdout);err.write_text(r.stderr)
            v=subprocess.check_output([sys.executable,"-B",cont/"audit-w7d4-roots60.py",str(p),str(lo),str(hi),census,out,err],text=True)
            rows=[list(map(int,l.split())) for l in v.splitlines()]
            need(rows==counts[p][lo:hi],"direct slice visit vectors mismatch")
            print(f"Exact pattern {p}, roots [{lo},{hi}) replay verified.",flush=True)
print("C1009 audit passed." if a.smoke else "C1009 exact replay passed.")
