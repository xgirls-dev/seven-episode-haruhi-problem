#!/usr/bin/env python3
"""Assemble an exact fixed-third-block row from a full fourth-bridge partition.
Rows must have been audited by audit-fourth.py.
Usage: python audit-fourth-aggregate.py census48.txt fourth-coverage.tsv
"""
from hashlib import sha256
from pathlib import Path
from itertools import permutations
import csv
import sys
def need(ok,msg):
    if not ok: raise SystemExit(msg)
raw=Path(sys.argv[1]).read_bytes()
need(sha256(raw).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
with Path(sys.argv[2]).open() as f:
    rd=csv.reader(f,delimiter="\t")
    header=next(rd)
    rows=[list(map(int,row)) for row in rd]
need(header==["root","bank_offset","bridge_weight","bridge_index","target","second_index","third_key","third_block_index","fourth_lo","fourth_hi"]+[f"depth_{i}" for i in range(1,10)],"wrong columns")
need(rows and all(len(a)==19 for a in rows),"empty or malformed ledger")
root,off,j,k,target,second,third,thirdblock=rows[0][:8]
need(0<=root<7233 and j==3 and 0<=k<8 and 0<=second<7954067 and 0<=third<52 and 0<=thirdblock<7954067,"invalid fixed scope")
r=raw.decode().splitlines()[5+root].split()
need(r[:3]==["root",str(root),str(off)],"root mismatch")
s=tuple(range(7))
for op in r[-1]:
    if op=="A":s=s[2:6]+(s[1],s[0],s[6])
    elif op=="B":s=s[2:6]+(s[1],s[6],s[0])
    elif op=="q":s=s[1:]+s[:1]
    else:
        need(op in "012345","bad spelling")
        for _ in range(int(op)):s=s[1:6]+(s[0],s[6])
ps=list(permutations(range(7)))
targets=[]
for t in ps:
    if t[:3]!=s[3:6]:continue
    w=s[:6]+t[3:6]
    if all(len(set(w[i:i+6]))<6 for i in (1,2)):targets.append(t)
need(len(targets)==8 and ps.index(targets[k])==target,"wrong first target")
cursor=0
sums=[0]*6
for a in sorted(rows,key=lambda a:a[8]):
    need(a[:8]==rows[0][:8] and a[8]==cursor and a[8]<a[9]<=52,"mixed scopes, gap or overlap")
    need(a[10:13]==[1,1,1] and min(a[13:])>=0 and a[-1]==0,"invalid exact visits")
    cursor=a[9]
    for i,v in enumerate(a[13:]):sums[i]+=v
need(cursor==52,"incomplete partition")
print(root,off,j,k,target,second,third,thirdblock,thirdblock+1,1,1,1,*sums,sep="\t")
