#!/usr/bin/env python3
"""Exact full replay of W7/D5 at U46..50, including short-cycle cases."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from functools import lru_cache
from itertools import combinations_with_replacement
import os, subprocess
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
    (here/"w7d5-literal-small.patch","d360b4dce617c80dfc87136d4281da7d45f104e0258984367f2ca6cf13613a9e"),
    (here/"w7d5-normal.patch","cc0dc8401a2af9e9fb18342ed6e807a6ef8a58ecde17233ea660f2224f09277f")]:pin(path,h)
literal={
 (46,6,14):("165","4 0 1 0 165 74092 123521 8748 0 0","3 2 0 0 165 5742 29287 3942 0 0"),
 (46,5,7):("50","4 0 1 0 50 17030 10192 230 0 0","3 2 0 0 50 970 2075 113 0 0"),
 (46,4,0):("10","4 0 1 0 10 1141 153 0 0 0","3 2 0 0 10 41 38 0 0 0"),
 (47,7,13):("309","4 0 1 0 309 127654 126575 3268 0 0","3 2 0 0 309 11146 35934 2189 0 0"),
 (47,6,6):("43","4 0 1 0 43 8033 1619 2 0 0","3 2 0 0 43 563 778 6 0 0"),
 (48,7,5):("482","4 0 1 0 482 184721 345193 25056 0 0","3 2 0 0 482 15693 89628 10843 0 0"),
 (42,4,3):("33","4 0 1 0 33 8973 6072 259 0 0","3 2 0 0 33 438 1142 153 0 0"),
}
normal={
 (48,0):("1988","192","4 0 1 0 192 558822 1644427 226089 35 0","3 2 0 0 192 51062 458824 105624 7 0"),
 (49,0):("5290","298","4 0 1 0 298 1416772 3844532 367633 91 0","3 2 0 0 298 143857 1183494 195767 17 0"),
 (49,1):("945","104","4 0 1 0 104 277503 463614 17987 0 0","3 2 0 0 104 25810 134742 9530 0 0"),
 (50,1):("4792","314","4 0 1 0 314 1407630 3872453 408873 62 0","3 2 0 0 314 138484 1129123 197393 15 0"),
 (50,0):("20428","604","4 0 1 0 604 5336672 19038019 2894128 1571 0","3 2 0 0 604 572889 5991378 1475305 867 0"),
}
def audit(bank):
    p=set(); cycles=set(); repeats={}
    with bank.open() as f:
        for row in f:
            d,e,q,r,c=map(int,row.split()[:5])
            need(0<=e<=10 and d<=4+6*e,"block bound")
            if r:
                repeats[e]=max(repeats.get(e,0),d)
                need(e>=8,"repeat cost")
            else:p.add((d,e,q))
            if c and e<=9:
                need(r==0,"cycle repeat")
                cycles.add((d,e,q))
    need(repeats=={8:9,9:15,10:19},"repeat bounds")
    need(cycles=={(0,0,0),(2,7,0),(6,7,0),(8,5,0),(8,9,0),(18,8,0)},"cycle census")
    @lru_cache(None)
    def feasible(n,d,e,q):
        if min(d,e,q)<0:return False
        if n==0:return d==e==0
        return any(feasible(n-1,d-a,e-b,q-c) for a,b,c in p)
    survivors=set()
    for u in range(46,51):
        E=u-40;Q=60-u
        need(24+6*(E-6)<u,"long-cycle or cross-repeat/ordinary incidence bound")
        need(all(d+20+6*(E-e)<u for e,d in repeats.items() if e<=E),"internal repeat bound")
        for s in range(Q//7+1):
            for cc in combinations_with_replacement(sorted(cycles),s):
                dc=sum(x[0] for x in cc);ec=sum(x[1]+1 for x in cc);qc=sum(x[2] for x in cc)
                if feasible(6,u-dc,E-ec,Q-7*s-qc):survivors.add((u,s,dc,u-dc,E-ec,Q-7*s-qc))
    need(survivors==({(u,s,0,u,u-40-s,60-u-7*s) for u in range(46,51) for s in range((60-u)//7+1)}|{(50,1,8,42,4,3)}),"resource survivors")
    need({r[3:] for r in survivors}==(set(literal)|{(u,u-40-s,60-u-7*s) for u,s in normal}),"replay scope")
    print("All surviving cycle/path resource tuples reconciled.",flush=True)
with TemporaryDirectory(prefix="c1011-") as tmp:
    d=Path(tmp); bank=d/"bank.tsv"
    def apply(src,pa,dest):
        with pa.open("rb") as f:subprocess.run(["patch","-o",dest,src],stdin=f,check=True)
    cc=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-I",shared]
    subprocess.run([*cc,shared/"corridor-blocks.cpp","-o",d/"bank"],check=True)
    subprocess.run([d/"bank","10",bank],check=True)
    pin(bank,"2c3b13d73d4645cb7587afa4e7bf028c276cd1e5c3560d19ef009020939fd6c9")
    audit(bank)
    apply(source,here/"w7d5-literal-small.patch",d/"literal.cpp")
    prev=source
    for i,pa in enumerate([repo/"certificates/C1006-5901-weight-seven-four-joins-u57/check-paths-normal-u57.patch",*[cont/n for n in ["w7d4-stream-u58.patch","w7d4-orient-u58.patch","w7d4-list-u58.patch","w7d4-eligible-u59.patch","w7d4-eligible-u60.patch"]],here/"w7d5-normal.patch"]):
        nxt=d/f"normal{i}.cpp";apply(prev,pa,nxt);prev=nxt
    for src,name in [(d/"literal.cpp","literal"),(prev,"normal")]:
        subprocess.run([*cc,src,"-o",d/name],check=True)
    env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST"}}
    joins=["joins 3 8","joins 4 44","joins 5 296","joins 6 2312"]
    for args,(n,*ex) in literal.items():
        cmd=[d/"literal",bank,*map(str,args)]
        o=[l.strip() for l in subprocess.check_output(cmd,env=env,text=True).splitlines()]
        need(o==joins+["bank "+n]+ex,"literal mismatch")
        print("literal",args,"verified",flush=True)
    n,*ex=literal[(46,6,14)]
    o=[l.strip() for l in subprocess.check_output([d/"normal",bank,"46","0"],env=dict(env,NO_ORIENT="1"),text=True,stderr=subprocess.DEVNULL).splitlines()]
    need(o==joins+["bank "+n,"root census "+n+" "+n]+ex,"normalized control")
    for args,(n,k,*ex) in normal.items():
        cmd=[d/"normal",bank,*map(str,args)]
        o=[l.strip() for l in subprocess.check_output(cmd,env=env,text=True,stderr=subprocess.DEVNULL).splitlines()]
        need(o==joins+["bank "+n,"root census "+n+" "+k]+ex,"normal mismatch")
        print("normal",args,"verified",flush=True)
print("C1011 exact replay passed.")
