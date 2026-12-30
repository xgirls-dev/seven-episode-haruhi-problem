#!/usr/bin/env python3
"""Audit U51 resource reduction and complete ledgers; optionally replay exact slices."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from functools import lru_cache
from itertools import combinations_with_replacement
import os, subprocess, sys, argparse
here=Path(__file__).resolve().parent
repo=here.parents[1]; shared=repo/"research/dot"; cont=repo/"continuation"
source=repo/"certificates/C994-5901-close-weight-eight-five-joins/check-paths.cpp"
def need(ok,msg):
    if not ok: raise SystemExit(msg)
def pin(path,h):
    need(sha256(path.read_bytes()).hexdigest()==h,"hash mismatch: "+str(path))
for path,h in [
    (shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e"),
    (shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c"),
    (source,"da6d1878edbd6a00c36851ebf2dbc9eca689f80e99c46bdeaac9afbaffb8f552"),
    (repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch","43dfc761cfea74bc2b3f5564d518f6b0f4688bf5aa7f8a3a416a867caef0eae6"),
    (cont/"w7d4-stream-u58.patch","4bdf86b1625ee6e426166f3d5c67d451415868dfe618ef5ddd1f6c4734e48019"),
    (cont/"w7d4-orient-u58.patch","32183ee0b2e4819520e8c5d2caa50cd47913fa6f120053be954c3edfd8390f89"),
    (cont/"w7d4-list-u58.patch","beee048472763dfcab32eade86a437e149b808a3e6d1043ebaa5e8aef2948ca5"),
    (cont/"w7d4-eligible-u59.patch","02922f6a614052b8ef8501579699aab2bb5f4b8c2f8fee20bf1b7be368c5cb4a"),
    (cont/"w7d4-eligible-u60.patch","bfdb8167d56334683483159ab32553ae1daf51f4b3be923c831e68d4d95ceadb"),
    (repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50/w7d5-literal-small.patch","d360b4dce617c80dfc87136d4281da7d45f104e0258984367f2ca6cf13613a9e"),
    (repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50/w7d5-normal.patch","cc0dc8401a2af9e9fb18342ed6e807a6ef8a58ecde17233ea660f2224f09277f"),
    (cont/"w7d5-normal51.patch","f0ec83b727c6d9629ec3bc0b79e03c07e51750786acc888b90b74c85d62a4772"),
    (cont/"w7d5-literal51.patch","cb9f8190296311689c89be84f7b01de086cc65b16af5d7953c7d15ab888f88bf"),
    (cont/"audit-w7d5-51-census.py","ebe6f8d19f702fec56a74997cb5f4e490682d7b719eccf372c96a526d2370f43"),
    (cont/"audit-w7d5-51-roots.py","2af2cfc4057d31a8c553548839e27a74bc73030a48c379c0c9c6dbcd262028dd")]:pin(path,h)

a=argparse.ArgumentParser(description=__doc__)
m=a.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true")
m.add_argument("--slice",type=int,nargs=4,metavar=("S","PATTERN","LO","HI"))
a=a.parse_args()
prevdir=repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50"
expected={
 (0,0):("45072f52da16ddaf547dba19c28e4c1d4ac34c2605ddb536d96a97c62267c837",[1380,16537141,56264274,7663703,3795,0]),
 (0,1):("ba8e6c9fdd41825c77f253c67648ee2ae9218e600f088d48eedbf4f76f8c426b",[1380,1843024,18480837,4156325,1950,0]),
 (1,0):("2b602a2113e575fda19c52abc152d42741b0f269b80a1063db62c855b6c48427",[559,3817760,10388325,840240,203,0]),
 (1,1):("e13872e087b5cedbbdbf20eb6ef724291aef0be1341acb2b6bda1056e9af655d",[559,399130,3273827,450513,41,0]),
}
def audit(bank):
    profiles=set();cycles=set();repeats={}
    for row in bank.open():
        d,e,q,r,c=map(int,row.split()[:5])
        need(0<=e<=11 and d<=4+6*e,"block bound")
        if r:
            repeats[e]=max(repeats.get(e,0),d)
            need(e>=8,"repeat cost")
        else:profiles.add((d,e,q))
        if c and e<=10:
            need(r==0,"cycle repeat")
            cycles.add((d,e,q))
    need(repeats=={8:9,9:15,10:19,11:21},"repeat bounds")
    need(all(d+20+6*(11-e)<51 for e,d in repeats.items()),"internal repeat bound")
    need(cycles=={(0,0,0),(2,7,0),(6,7,0),(8,5,0),(8,9,0),(16,10,0),(18,8,0),(20,10,0)},"cycle census")
    @lru_cache(None)
    def feasible(n,d,e,q):
        if min(d,e,q)<0:return False
        if n==0:return d==e==0
        return any(feasible(n-1,d-a,e-b,q-c) for a,b,c in profiles)
    need(not any(feasible(6,51,e,2) for e in range(6)),"long or incidence case")
    need(not any(feasible(6,51-d,e,2) for d in range(3) for e in range(6-2*d)),"O/q cycle")
    need({(d,e,q) for d,e,q in cycles if feasible(6,51-d,10-e,2-q)}=={(0,0,0),(8,5,0)},"short cycle survivors")
    need(feasible(6,51,11,9),"S0 resource")
    print("U51 resource reduction reconciled.",flush=True)
with TemporaryDirectory(prefix="c1012-") as tmp:
    d=Path(tmp); bank=d/"bank.tsv"
    def apply(src,pa,dest):
        with pa.open("rb") as f:subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    subprocess.run([*cc,shared/"corridor-blocks.cpp","-o",d/"bank"],check=True)
    subprocess.run([d/"bank","11",bank],check=True)
    pin(bank,"c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1")
    audit(bank)
    apply(source,prevdir/"w7d5-literal-small.patch",d/"lit0.cpp")
    apply(d/"lit0.cpp",cont/"w7d5-literal51.patch",d/"literal.cpp")
    prev=source
    for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],prevdir/"w7d5-normal.patch",cont/"w7d5-normal51.patch"]):
        nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
    for src,name in [(d/"literal.cpp","literal"),(prev,"normal")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
    joins=["joins 3 8","joins 4 44","joins 5 296","joins 6 2312"]
    o=[l.strip() for l in subprocess.check_output([d/"literal",bank,"43","5","2"],env=env,text=True).splitlines()]
    need(o==joins+["bank 13","4 0 1 0 13 1637 393 2 0 0","3 2 0 0 13 113 266 6 0 0"],"literal cycle mismatch")
    rows={}
    for s,h in [(0,"1b921336818609b3881b87a371613a9f2789ef7c8a0a346bd91f51854ea98e51"),(1,"2e7f88e200dd33b9aecf8a72b931b26c029577777b1928653c61370e62da8156")]:
        census=d/f"census{s}.txt"
        census.write_bytes(subprocess.check_output([d/"normal",bank,"51",str(s)],env=dict(env,CENSUS="1")))
        pin(census,h)
        subprocess.run([sys.executable,cont/"audit-w7d5-51-census.py",bank,str(s),census],check=True)
        roots=census.read_text().splitlines()[6:]
        for p in (0,1):
            ledger=cont/f"w7d5-51s{s}-p{p}.tsv"
            h,totals=expected[s,p]
            pin(ledger,h)
            lines=ledger.read_text().splitlines()
            need(lines[0]=="S	pattern	root	kept_offset	depth_1	depth_2	depth_3	depth_4	depth_5	depth_6","header")
            r=[list(map(int,l.split())) for l in lines[1:]]
            need(len(r)==len(roots) and all(len(v)==10 and v[:4]==[s,p,i,int(roots[i].split()[2])] and v[4]==1 and v[-1]==0 and min(v)>=0 for i,v in enumerate(r)),"incomplete ledger")
            need([sum(v[k] for v in r) for k in range(4,10)]==totals,"ledger totals")
            rows[s,p]=r
    print("All 3878 root-pattern rows reconciled.",flush=True)
    if not a.smoke:
        slices=[a.slice] if a.slice else [(s,p,0,len(rows[s,p])) for s,p in rows]
        for s,p,lo,hi in slices:
            need((s,p) in rows and 0<=lo<hi<=len(rows[s,p]),"invalid slice")
            v=subprocess.run([d/"normal",bank,"51",str(s),str(p),str(lo),str(hi)],env=env,check=True,text=True,capture_output=True)
            log=d/"exact.err";log.write_text(v.stderr)
            auditrows=subprocess.check_output([sys.executable,cont/"audit-w7d5-51-roots.py",str(s),str(p),d/f"census{s}.txt",log],text=True)
            out=[list(map(int,l.split())) for l in auditrows.splitlines()[1:]]
            need(out==rows[s,p][lo:hi],"exact slice mismatch")
            print("Exact replay verified",s,p,lo,hi,flush=True)
print("C1012 audit passed." if a.smoke else "C1012 exact replay passed.")
