#!/usr/bin/env python3
"""Audit U52 resource reduction and complete ledgers; optionally replay exact slices."""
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
    (cont/"audit-w7d5-51-roots.py","2af2cfc4057d31a8c553548839e27a74bc73030a48c379c0c9c6dbcd262028dd"),
    (cont/"w7d5-normal52.patch","b49606698f9804fc90e87d45c0d84a40217cba5b56edbc010ff60dbaf426636d"),
    (cont/"w7d5-literal52.patch","165c784503e615235748ed37e2b8a1947c4c3da175b9e072adff6e8a759b305b"),
    (cont/"w7d5-one-overlap52.patch","24713dd9f1e538e7db198a891316e8e01c0a6206ce7a8730cdb580c801b0a00a"),
    (cont/"w7d5-long-cycle52.patch","300da078245c1e19eaa559161a7f929a927a0fec988acefb614d35fae7e9cf05"),
    (cont/"audit-w7d5-52-census.py","1ab9cced62dd1841f96db3f969f69b68e357a8d3aecc25c18b259a37287b0cb7"),
    (cont/"audit-w7d5-52-roots.py","a284b04b62bf4ba6140b96b31845b4d61684e49f60908b8fe98cdc64cacb4703")]:pin(path,h)

a=argparse.ArgumentParser(description=__doc__)
m=a.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true")
m.add_argument("--slice",type=int,nargs=4,metavar=("S","PATTERN","LO","HI"))
a=a.parse_args()
prevdir=repo/"certificates/C1011-5901-weight-seven-five-joins-u46-u50"
expected={
 (0,0):("4cb7ad3d94fbcd4911af2b19e8297563b38edf51bac9deb2a66038dbc28b044f",[2517,53205006,200826102,32231194,53167,0]),
 (0,1):("8a2425f7c56ea0f84b97affe82394a43d7859d96ac4f3ebbddfa8d0dc88736ff",[2517,6156967,69096563,17591562,32358,0]),
 (1,0):("875291eff24c4a40445464b9c50e59a2428ee731e9ecd3a9b6f1e26e1255fa4c",[981,11828552,39940472,4627814,3173,0]),
 (1,1):("1917cdbfb59366d0930ac7a09dd22d1826b3f552aa470c0707337f15e97f7b30",[981,1316776,13155095,2449898,1889,0]),
}
def audit(bank):
    p=set();cycles=set();repeats=set()
    for row in bank.open():
        d,e,q,r,c=map(int,row.split()[:5])
        need(0<=e<=12 and d<=4+6*e,"block bound")
        if r:
            need(e>=8,"repeat cost")
            if r==1:repeats.add((d,e,q))
        else:p.add((d,e,q))
        if c and e<=11:
            need(r==0,"cycle repeat")
            cycles.add((d,e,q))
    need(cycles=={(0,0,0),(2,7,0),(6,7,0),(6,11,0),(8,5,0),(8,9,0),(16,10,0),(18,8,0),(20,10,0)},"cycle census")
    @lru_cache(None)
    def feasible(n,d,e,q):
        if min(d,e,q)<0:return False
        if n==0:return d==e==0
        return any(feasible(n-1,d-a,e-b,q-c) for a,b,c in p)
    need(not any(feasible(5,52-d,12-e,1-q) for d,e,q in repeats),"within-block repeat survivor")
    need(not any(feasible(6,52-d,e,1) for d in range(1,4) for e in range(7-2*d)),"positive-deficit O/q cycle")
    need({(d,e,q) for d,e,q in cycles if feasible(6,52-d,11-e,1-q)}=={(0,0,0),(6,7,0),(8,5,0),(18,8,0)},"short cycle survivors")
    need(feasible(6,52,12,8) and feasible(6,52,6,1),"S0/S1 resource")
    print("U52 resource reduction reconciled.",flush=True)
with TemporaryDirectory(prefix="c1013-") as tmp:
    d=Path(tmp); bank=d/"bank.tsv"
    def apply(src,pa,dest):
        with pa.open("rb") as f:subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    subprocess.run([*cc,shared/"corridor-blocks.cpp","-o",d/"bank"],check=True)
    subprocess.run([d/"bank","12",bank],check=True)
    pin(bank,"50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5")
    audit(bank)
    apply(source,prevdir/"w7d5-literal-small.patch",d/"lit0.cpp")
    apply(d/"lit0.cpp",cont/"w7d5-literal51.patch",d/"lit1.cpp")
    apply(d/"lit1.cpp",cont/"w7d5-literal52.patch",d/"literal.cpp")
    apply(d/"literal.cpp",cont/"w7d5-one-overlap52.patch",d/"overlap.cpp")
    apply(d/"literal.cpp",cont/"w7d5-long-cycle52.patch",d/"cycle.cpp")
    prev=source
    for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],prevdir/"w7d5-normal.patch",cont/"w7d5-normal51.patch",cont/"w7d5-normal52.patch"]):
        nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
    for src,name in [(d/"literal.cpp","literal"),(d/"overlap.cpp","overlap"),(d/"cycle.cpp","cycle"),(prev,"normal")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
    joins=["joins 3 8","joins 4 44","joins 5 296","joins 6 2312"]
    literal={
        (46,4,1):["bank 10","4 0 1 0 10 1141 153 0 0 0","3 2 0 0 10 41 38 0 0 0"],
        (44,6,1):["bank 251","4 0 1 0 251 115443 278425 44887 4 0","3 2 0 0 251 9537 70429 20156 2 0"],
        (34,3,1):["bank 50","4 0 1 0 50 17021 22787 8154 92 0","3 2 0 0 50 967 4766 3468 54 0"],
        (52,6,1):["bank 50","4 0 1 0 50 14100 2562 8 0 0","3 2 0 0 50 776 605 5 0 0"],
    }
    for args,ex in literal.items():
        o=[l.strip() for l in subprocess.check_output([d/"literal",bank,*map(str,args)],env=env,text=True).splitlines()]
        need(o==joins+ex,"literal cycle mismatch")
    o=[l.strip() for l in subprocess.check_output([d/"overlap",bank,"52","6","1"],env=env,text=True).splitlines()]
    need(o==joins+["bank 50","4 0 1 0 50 17711 3228 10 0 0","3 2 0 0 50 894 727 5 0 0"],"overlap mismatch")
    o=[l.strip() for l in subprocess.check_output([d/"cycle",bank],env=env,text=True).splitlines()]
    need(o==joins+"""bank 50
visits 50 14100 2562 8 0 0
3 34 4 1 2 0 0 6 0
3 40 6 1 1 0 1 1 0
4 34 3 1 3 0 0 4 0
4 36 4 1 3 0 0 4 0
4 38 4 1 3 0 0 16 0
4 40 4 1 2 0 1 4 0
4 40 4 1 3 0 0 24 0
4 44 6 1 3 0 0 4 0
4 48 6 1 3 0 0 8 0
5 44 4 1 4 0 0 4 0
closure signatures 10 surviving 0
visits 50 776 605 5 0 0
3 40 6 1 0 2 0 1 0
4 28 2 1 3 0 0 4 0
4 36 4 1 2 1 0 2 0
4 40 4 1 1 2 0 4 0
4 40 4 1 3 0 0 6 0
5 44 5 1 3 1 0 1 0
5 48 5 1 3 1 0 1 0
closure signatures 7 surviving 0""".splitlines(),"split long-cycle mismatch")
    print("All special S1 cases replayed.",flush=True)
    rows={}
    for s,h in [(0,"692a2a64e584e667ef67c8e8d51482bd88eba2b6c8ad99a238e582e1fdf8faa9"),(1,"ae069a15b5b6e87790da3fd7f2e6ee6014b6dc66d7a10f549623618849a6245c")]:
        census=d/f"census{s}.txt"
        census.write_bytes(subprocess.check_output([d/"normal",bank,"52",str(s)],env=dict(env,CENSUS="1")))
        pin(census,h)
        subprocess.run([sys.executable,cont/"audit-w7d5-52-census.py",bank,str(s),census],check=True)
        roots=census.read_text().splitlines()[6:]
        for p in (0,1):
            ledger=cont/f"w7d5-52s{s}-p{p}.tsv"
            h,totals=expected[s,p]
            pin(ledger,h)
            lines=ledger.read_text().splitlines()
            need(lines[0]=="S	pattern	root	kept_offset	depth_1	depth_2	depth_3	depth_4	depth_5	depth_6","header")
            r=[list(map(int,l.split())) for l in lines[1:]]
            need(len(r)==len(roots) and all(len(v)==10 and v[:4]==[s,p,i,int(roots[i].split()[2])] and v[4]==1 and v[-1]==0 and min(v)>=0 for i,v in enumerate(r)),"incomplete ledger")
            need([sum(v[k] for v in r) for k in range(4,10)]==totals,"ledger totals")
            rows[s,p]=r
    print("All 6996 root-pattern rows reconciled.",flush=True)
    if not a.smoke:
        slices=[a.slice] if a.slice else [(s,p,0,len(rows[s,p])) for s,p in rows]
        for s,p,lo,hi in slices:
            need((s,p) in rows and 0<=lo<hi<=len(rows[s,p]),"invalid slice")
            v=subprocess.run([d/"normal",bank,"52",str(s),str(p),str(lo),str(hi)],env=env,check=True,text=True,capture_output=True)
            log=d/"exact.err";log.write_text(v.stderr)
            auditrows=subprocess.check_output([sys.executable,cont/"audit-w7d5-52-roots.py",str(s),str(p),d/f"census{s}.txt",log],text=True)
            out=[list(map(int,l.split())) for l in auditrows.splitlines()[1:]]
            need(out==rows[s,p][lo:hi],"exact slice mismatch")
            print("Exact replay verified",s,p,lo,hi,flush=True)
print("C1013 audit passed." if a.smoke else "C1013 exact replay passed.")
