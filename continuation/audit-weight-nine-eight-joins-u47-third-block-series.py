#!/usr/bin/env python3
"""Audit exact third-block intervals for one U47 third bridge."""
import argparse
import hashlib
from itertools import permutations
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
for name in ("root","first","singleton","third_weight","third_key"):p.add_argument(name,type=int)
for name in ("bank","census","series","stdout","stderr"):p.add_argument(name,type=Path)
a=p.parse_args()
def need(ok,msg):
    if not ok:raise SystemExit(msg)
raw=a.census.read_bytes()
need(hashlib.sha256(raw).hexdigest()=="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1","census hash")
need(0<=a.root<9444 and 0<=a.singleton<7309927,"root or index range")
row=raw.decode().splitlines()[a.root+5].split()
need(row[:2]==["root",str(a.root)],"wrong root")
off=int(row[2])
ps=list(permutations(range(7))); ids={t:i for i,t in enumerate(ps)}
def cyc(t):
    z=t.index(0);return t[z:]+t[:z]
def shape(s,spelling):
    m={cyc(s)}
    for op in spelling:
        if op=="A":seq=[s[2:6]+(s[1],s[0],s[6])]
        elif op=="B":seq=[s[2:6]+(s[1],s[6],s[0])]
        elif op=="q":s=s[1:]+s[:1];continue
        else:
            need(op in "012345","bad spelling");seq=[];t=s
            for _ in range(int(op)):t=t[1:6]+(t[0],t[6]);seq.append(t)
        for s in seq:
            c=cyc(s);need(c not in m,"repeated class");m.add(c)
    return s,m
def bridges(s,j):
    arr=[]
    for t in ps:
        if t[:6-j]!=s[j:6]:continue
        w=s[:6]+t[6-j:6]
        if all(len(set(w[i:i+6]))<6 for i in range(1,j)):arr.append(t)
    need(len(arr)=={3:8,4:44}[j],"wrong bridge geometry")
    return arr
s,m=shape(tuple(range(7)),row[-1])
need(len(m)==30+11*int(row[3])-6*int(row[4])+5*int(row[5]),"root mask")
need(0<=a.first<8,"first key")
t=bridges(s,3)[a.first];target=ids[t]
# Hash the complete bank before extracting a filtered index. Same exclusion
# criterion as verifier, independently streamed; do not trust its index log.
digest=hashlib.sha256(); idx=-1; block=None
with a.bank.open("rb") as fh:
    for line in fh:
        digest.update(line)
        d,e,q,r,close,spelling=line.split()
        if int(d)<=47 and int(e)<=12 and int(q)<=1 and int(r)==0:
            idx+=1
            if idx==a.singleton:block=(int(d),int(e),int(q),spelling.decode())
need(digest.hexdigest()=="50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5" and idx==7309926 and block,"bank hash/index mismatch")
end,m2=shape(t,block[-1])
need(not(m&m2) and len(m2)==30+11*block[0]-6*block[1]+5*block[2],"singleton overlap or mask count")
keys={ (j,k):ids[u] for j in (3,4) for k,u in enumerate(bridges(end,j)) }

j,k=a.third_weight,a.third_key
need((j,k) in keys,"bad third key")
spec=[tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(spec and all(0<=u<v<=7309927 for u,v in spec) and all(v<=w for (_,v),(w,_) in zip(spec,spec[1:])),"invalid third block series")
outs=a.stdout.read_text().splitlines();logs=a.stderr.read_text().splitlines()
need(outs[:5]==raw.decode().splitlines()[:5] and not any(l.startswith("path ") for l in outs),"wrong census or terminal")
markers=[[l for l in stream if l.startswith("third-block-")] for stream in (outs,logs)]
expected=[f"third-block-{event} {lo} {hi}" for lo,hi in spec for event in ("start","done")]
for m in markers:need(m==expected[:len(m)],"marker order")
need(abs(len(markers[0])-len(markers[1]))<=1,"marker mismatch")
count=min(map(len,markers))//2
for lo,hi in spec[:count]:
    start=f"third-block-start {lo} {hi}";stop=f"third-block-done {lo} {hi}"
    o=outs[outs.index(start)+1:outs.index(stop)]
    log=logs[logs.index(start)+1:logs.index(stop)]
    bounds=[l for l in log if not l.startswith("third-index ")]
    need(len(bounds)==6 and bounds[:4]==[f"root-start {a.root} {off}",f"bridge-start 3 {a.first} {target}",f"second-index {a.singleton}",f"third-bridge {j} {k} {keys[j,k]}"],"wrong nested selectors")
    d=bounds[4].split();need(d[:5]==["bridge-done","3",str(a.first),str(target),"0"] and len(d)==14,"bad result")
    v=list(map(int,d[5:]));need(v[:2]==[1,1] and min(v)>=0 and v[-1]==0,"bad vector")
    ix=[int(l.split()[1]) for l in log if l.startswith("third-index ")]
    need(len(ix)==v[2] and ix==sorted(set(ix)) and (not ix or lo<=ix[0]<=ix[-1]<hi),"third indices fail slice")
    vec=" ".join(d[5:]);need(bounds[5]==f"root-done {a.root} {off} 0 {vec}" and o==[f"run 47 12 1 9 7 1 0 visits {vec} survivors 0"],"summary mismatch")
    print(a.root,off,3,a.first,target,a.singleton,j,k,keys[j,k],lo,hi,*v,sep="\t")
print(f"{count}/{len(spec)} exact third block intervals",file=__import__("sys").stderr)
