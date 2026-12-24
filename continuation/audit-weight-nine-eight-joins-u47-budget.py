#!/usr/bin/env python3
"""Audit only exact completed roots from an uncapped W9/D8/U47 traversal."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("lo",type=int)
p.add_argument("hi",type=int)
p.add_argument("census",type=Path)
p.add_argument("stdout",type=Path)
p.add_argument("stderr",type=Path)
a=p.parse_args()
def need(ok,msg):
    if not ok: raise SystemExit(msg)
raw=a.census.read_bytes()
need(sha256(raw).hexdigest()=="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1","wrong ordered census")
c=raw.decode().splitlines()
need(c[:5]==["bridges 3 8","bridges 4 44","bridges 5 296","bank 7309927","root census 3473251 9444"],"wrong census")
roots=c[5:]
need(len(roots)==9444 and 0<=a.lo<a.hi<=len(roots),"wrong range")
out=a.stdout.read_text().splitlines()
log=a.stderr.read_text().splitlines()
need((not out or out[:min(5,len(out))]==c[:min(5,len(out))]) and not any(x.startswith("path ") for x in out),"wrong run header or found a terminal path")
need(len(log)<=2*(a.hi-a.lo),"extra log records")
prev=[0]*9
done=0
skipped=[]
for i in range(len(log)//2):
    root=a.lo+i
    r=roots[root].split()
    need(r[:2]==["root",str(root)],"wrong root ordinal")
    start,finish=log[2*i:2*i+2]
    w=finish.split()
    need(start==f"root-start {root} {r[2]}","wrong root start")
    if w[:3]==["root-skip",str(root),r[2]]:
        need(len(w)==5 and w[3]=="0" and int(w[4])>0,"capped root reported terminal or invalid tick")
        skipped.append(root)
        continue
    need(w[:4]==["root-done",str(root),r[2],"0"] and len(w)==13,"wrong root boundary or terminal")
    now=list(map(int,w[4:]))
    need(now[0]==done+1 and now[-1]==0 and all(x>=y for x,y in zip(now,prev)),"invalid cumulative visits")
    print(root,r[2],*(x-y for x,y in zip(now,prev)),sep="\t")
    prev=now
    done+=1
if len(log)%2:
    root=a.lo+len(log)//2
    need(log[-1]==f"root-start {root} {roots[root].split()[2]}","wrong interrupted root")
if done+len(skipped)==a.hi-a.lo:
    need(out[-1]==" ".join(map(str,["run",47,12,1,9,7,1,0,"visits",*prev,"survivors",0])),"wrong complete-run footer")
print(f"{done}/{a.hi-a.lo} exact roots; skipped {skipped}",file=sys.stderr)
