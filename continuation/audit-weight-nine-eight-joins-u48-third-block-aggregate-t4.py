#!/usr/bin/env python3
"""Assemble an exact fixed-third-bridge row from a full third-block index partition.
Rows must have been audited by audit-third-block.py.
Usage: python audit-third-block-aggregate.py census48.txt third-block-coverage.tsv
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
need(header==["root","bank_offset","bridge_weight","bridge_index","target","second_index","third_key","block_lo","block_hi"]+[f"depth_{i}" for i in range(1,10)],"wrong columns")
need(rows and all(len(a)==18 for a in rows),"empty or malformed ledger")
root,off,j,k,target,second,third=rows[0][:7]
need(0<=root<7233 and j in (3,4) and 0<=k<{3:8,4:44}[j] and 0<=second<7954067 and 0<=third<52,"invalid fixed scope")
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
    if t[:6-j]!=s[j:6]:continue
    w=s[:6]+t[6-j:6]
    if all(len(set(w[i:i+6]))<6 for i in range(1,j)):targets.append(t)
need(len(targets)=={3:8,4:44}[j] and ps.index(targets[k])==target,"wrong first target")
cursor=0
sums=[0]*7
for a in sorted(rows,key=lambda a:a[7]):
    need(a[:7]==rows[0][:7] and a[7]==cursor and a[7]<a[8]<=7954067,"mixed scopes, gap or overlap")
    need(a[9:11]==[1,1] and min(a[11:])>=0 and a[-1]==0,"invalid exact visits")
    if j==4 and third>=8:need(not any(a[11:]),"T4 already used")
    cursor=a[8]
    for i,v in enumerate(a[11:]):sums[i]+=v
need(cursor==7954067,"incomplete partition")
print(root,off,j,k,target,second,third,third+1,1,1,*sums,sep="\t")
