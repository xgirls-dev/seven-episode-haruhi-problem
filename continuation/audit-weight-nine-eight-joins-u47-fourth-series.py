#!/usr/bin/env python3
"""Audit exact fourth-bridge partitions of a fixed third-bank index."""
import argparse
import hashlib
from itertools import permutations
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
for name in ("root","first","singleton","third_weight","third_key","third_single"):p.add_argument(name,type=int)
for name in ("bank","census","series","stdout","stderr"):p.add_argument(name,type=Path)
a=p.parse_args()
def need(ok,msg):
    if not ok:raise SystemExit(msg)
raw=a.census.read_bytes()
need(hashlib.sha256(raw).hexdigest()=="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1","census hash")
need(0<=a.root<9444 and 0<=a.singleton<7309927 and 0<=a.third_single<7309927,"root or index range")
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
digest=hashlib.sha256(); idx=-1; block=None; block3=None
with a.bank.open("rb") as fh:
    for line in fh:
        digest.update(line)
        d,e,q,r,close,spelling=line.split()
        if int(d)<=47 and int(e)<=12 and int(q)<=1 and int(r)==0:
            idx+=1
            if idx==a.singleton:block=(int(d),int(e),int(q),spelling.decode())
            if idx==a.third_single:block3=(int(d),int(e),int(q),spelling.decode())
need(digest.hexdigest()=="50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5" and idx==7309926 and block and block3,"bank hash/index mismatch")
end,m2=shape(t,block[-1])
need(not(m&m2) and len(m2)==30+11*block[0]-6*block[1]+5*block[2],"singleton overlap or mask count")

j3,k3=a.third_weight,a.third_key
need(j3 in (3,4) and 0<=k3<len(bridges(end,j3)),"bad third bridge")
t3=bridges(end,j3)[k3];target3=ids[t3]
end3,m3=shape(t3,block3[-1])
need(not((m|m2)&m3) and len(m3)==30+11*block3[0]-6*block3[1]+5*block3[2],"third singleton overlap or mask count")
keys={(j,k):ids[u] for j in (3,4) for k,u in enumerate(bridges(end3,j))}
spec=[tuple(map(int,l.split())) for l in a.series.read_text().splitlines()]
need(spec and len(set(spec))==len(spec) and all(k in keys for k in spec),"bad series")
outs=a.stdout.read_text().splitlines();logs=a.stderr.read_text().splitlines()
need(outs[:5]==raw.decode().splitlines()[:5] and not any(l.startswith("path ") for l in outs),"wrong census or terminal")
markers=[[l for l in stream if l.startswith("fourth-series-")] for stream in (outs,logs)]
expected=[f"fourth-series-{event} {a.third_single} {j} {k}" for j,k in spec for event in ("start","done")]
for m in markers:need(m==expected[:len(m)],"marker order")
need(abs(len(markers[0])-len(markers[1]))<=1,"marker mismatch")
count=min(map(len,markers))//2
for j,k in spec[:count]:
    start=f"fourth-series-start {a.third_single} {j} {k}";stop=f"fourth-series-done {a.third_single} {j} {k}"
    o=outs[outs.index(start)+1:outs.index(stop)]
    log=logs[logs.index(start)+1:logs.index(stop)]
    need(len(log)==8 and log[:6]==[f"root-start {a.root} {off}",f"bridge-start 3 {a.first} {target}",f"second-index {a.singleton}",f"third-bridge {j3} {k3} {target3}",f"third-index {a.third_single}",f"fourth-bridge {j} {k} {keys[j,k]}"],"wrong nested selectors")
    d=log[6].split();need(d[:5]==["bridge-done","3",str(a.first),str(target),"0"] and len(d)==14,"bad result")
    v=list(map(int,d[5:]));need(v[:3]==[1,1,1] and min(v)>=0 and v[-1]==0,"bad vector")
    vec=" ".join(d[5:]);need(log[7]==f"root-done {a.root} {off} 0 {vec}" and o==[f"run 47 12 1 9 7 1 0 visits {vec} survivors 0"],"summary mismatch")
    print(a.root,off,3,a.first,target,a.singleton,j3,k3,target3,a.third_single,j,k,keys[j,k],*v,sep="\t")
print(f"{count}/{len(spec)} exact fourth keys",file=__import__("sys").stderr)
