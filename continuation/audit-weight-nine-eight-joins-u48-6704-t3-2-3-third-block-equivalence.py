#!/usr/bin/env python3
"""Prove equality of two fixed-third-bridge suffix problems by literal replay.

Usage: python audit-third-equivalence.py census48.txt bank13q0.tsv
       [source-third-ledger.tsv]
The optional source ledger must be an independently audited exact replay.
The output with source ledger is only the equivalent missing third-interval row.
"""
import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

def need(ok, message):
    if not ok: raise SystemExit(message)

need(len(sys.argv)==4,"usage: census bank source-third-block-ledger")
census=Path(sys.argv[1]).read_bytes()
need(sha256(census).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
bank=Path(sys.argv[2])
digest=sha256()
with bank.open("rb") as f:
    for chunk in iter(lambda:f.read(1<<20),b""):digest.update(chunk)
need(digest.hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
root=6704
r=census.decode().splitlines()[5+root].split()
need(r[:3]==["root","6704","7191210"],"wrong root")
indices={7191210,7595997}
blocks={}
n=-1
for ln in bank.open():
    d,e,q,repeats,close,s=ln.split()
    if int(d)>48 or int(e)>13 or int(q)>0 or int(repeats):continue
    n+=1
    if n in indices:blocks[n]=(int(d),int(e),int(q),s)
    if n==max(indices):break
need(blocks[7595997]==(0,0,0,"5A5A5A5A5"),"wrong second block")
states=list(permutations(range(7)))
def cyc(t):
    i=t.index(0);return t[i:]+t[:i]
def walk(s,sp,occupied=None):
    need(occupied is None or cyc(s) not in occupied,"initial collision")
    m={cyc(s)} if occupied is None else set(occupied)|{cyc(s)}
    for op in sp:
        if op=="A": ss=[s[2:6]+(s[1],s[0],s[6])]
        elif op=="B":ss=[s[2:6]+(s[1],s[6],s[0])]
        elif op=="q":s=s[1:]+s[:1];continue
        else:
            need(op in "012345","invalid block instruction")
            ss=[];t=s
            for _ in range(int(op)):t=t[1:6]+(t[0],t[6]);ss.append(t)
        for s in ss:
            c=cyc(s);need(c not in m,"block collision");m.add(c)
    return s,m
def targets(s,j):
    out=[]
    for t in states:
        if t[:6-j]!=s[j:6]:continue
        w=s[:6]+t[6-j:6]
        if all(len(set(w[a:a+6]))<6 for a in range(1,j)):out.append(t)
    need(len(out)=={3:8,4:44}[j],"wrong bridge census")
    return out

s,m=walk(tuple(range(7)),r[-1])
need(len(m)==30+11*int(r[3])-6*int(r[4])+5*int(r[5]),"wrong root geometry")
arr=targets(s,3)
with Path(sys.argv[3]).open() as f:
    rows=list(csv.DictReader(f,delimiter="\t"))
for i in sorted(indices):
    problems=[]
    for k in (2,3):
        u,mm=walk(arr[k],blocks[7595997][3],m)
        t=targets(u,3)[2]
        end,occ=walk(t,blocks[i][3],mm)
        inv={v:j for j,v in enumerate(end)}
        sig=tuple(sorted(cyc(tuple(inv[v] for v in c)) for c in occ))
        problems.append(sig)
        print(i,k,"end",end,"normalized mask",sha256(repr(sig).encode()).hexdigest(),file=sys.stderr)
    if problems[0]!=problems[1]:
        print(i,"not equivalent",file=sys.stderr);continue
    found=[a for a in rows if (a["block_lo"],a["block_hi"])==(str(i),str(i+1))]
    need(len(found)==1,"source must contain exact block singleton")
    a=found[0]
    need([int(a[x]) for x in ("root","bank_offset","bridge_weight","bridge_index","target","second_index","third_key")]==[6704,7191210,3,3,states.index(arr[3]),7595997,2],"source scope mismatch")
    v=[int(a[f"depth_{j}"]) for j in range(1,10)]
    need(v[:3]==[1,1,1] and min(v)>=0 and v[-1]==0,"source not exact terminal-zero")
    print(6704,7191210,3,2,states.index(arr[2]),7595997,2,i,i+1,*v,sep="\t")

