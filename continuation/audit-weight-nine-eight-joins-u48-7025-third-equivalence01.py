#!/usr/bin/env python3
"""Prove equality of two fixed-third-bridge suffix problems by literal replay.

Usage: python audit-third-equivalence.py census48.txt bank13q0.tsv
       source-third-ledger.tsv direct-controls.tsv
The source ledger and fifty independent controls must be exact audited replays.
The output with source ledger is only the equivalent missing third-interval row.
"""
import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

def need(ok, message):
    if not ok: raise SystemExit(message)

need(len(sys.argv)==5,"usage: census bank source-ledger direct-controls")
census=Path(sys.argv[1]).read_bytes()
need(sha256(census).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
bank=Path(sys.argv[2])
digest=sha256()
with bank.open("rb") as f:
    for chunk in iter(lambda:f.read(1<<20),b""):digest.update(chunk)
need(digest.hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
root=7025; index=7595997
r=census.decode().splitlines()[5+root].split()
need(r[:3]==["root","7025","7595996"],"wrong root")
second=None
n=-1
for ln in bank.open():
    d,e,q,repeats,close,s=ln.split()
    if int(d)>48 or int(e)>13 or int(q)>0 or int(repeats):continue
    n+=1
    if n==index:second=(int(d),int(e),int(q),s);break
need(second==(0,0,0,"5A5A5A5A5"),"wrong second block")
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
# Both first joins have weight 3, with the identical first and second block
# depletion profiles. For each possible third join compare the actual
# suffix state, not visit counts. Same type implies the same remaining
# join counts and costs. Equal normalized occupied class sets at the target determine
# the remaining search, including whether the target is already occupied.
blocked_keys=[]
for j in (3,4):
    for key in range({3:8,4:44}[j]):
        problems=[]
        for k in (0,1):
            u,mm=walk(arr[k],second[3],m)
            t=targets(u,j)[key]
            blocked=cyc(t) in mm
            inv={v:i for i,v in enumerate(t)}
            sig=tuple(sorted(cyc(tuple(inv[v] for v in c)) for c in mm))
            problems.append((sig,blocked))
        need(problems[0]==problems[1],f"suffix states differ at {j}/{key}")
        blocked_keys.append(problems[0][1])
need(len(blocked_keys)==52,"wrong third census")
with Path(sys.argv[3]).open() as f:
    rows=list(csv.DictReader(f,delimiter="\t"))
controls={}
with Path(sys.argv[4]).open() as f:
    for a in csv.DictReader(f,delimiter="\t"):
        lo,hi=int(a["third_lo"]),int(a["third_hi"])
        need(0<=lo<52 and hi==lo+1 and lo not in controls,"bad control")
        need([int(a[x]) for x in ("root","bank_offset","bridge_weight","bridge_index","target","second_index")]==[root,7595996,3,1,states.index(arr[1]),index],"wrong control scope")
        controls[lo]=[int(a[f"depth_{i}"]) for i in range(1,10)]
need(len(controls)==50 and any(any(v[2:]) for v in controls.values()),"missing independent controls")
cursor=0
for a in rows:
    lo,hi=int(a["third_lo"]),int(a["third_hi"])
    need(lo==cursor and lo<hi<=52,"gap or overlap in source")
    need(int(a["root"])==root and int(a["bank_offset"])==7595996 and int(a["bridge_weight"])==3 and int(a["bridge_index"])==0 and int(a["second_index"])==index and int(a["target"])==states.index(arr[0]),"source scope mismatch")
    v=[int(a[f"depth_{i}"]) for i in range(1,10)]
    need(v[:2]==[1,1] and min(v)>=0 and v[-1]==0,"source not exact terminal-zero")
    need(not all(blocked_keys[lo:hi]) or not any(v[2:]),"all-blocked range must have zero continuation")
    cursor=hi
    need(hi==lo+1,"source must consist of singleton keys")
    if lo in controls:need(controls[lo]==v,"control visit vector differs")
    print(root,7595996,3,1,states.index(arr[1]),index,lo,hi,*v,sep="\t")
need(cursor==52,"source not complete")
print("All 52 exact suffix states and blocked flags match, source intervals cover every key.",file=sys.stderr)
