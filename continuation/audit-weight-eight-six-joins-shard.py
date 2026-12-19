#!/usr/bin/env python3
"""Audit an exact root shard; record completed roots only, never capped roots."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("u",type=int,choices=(53,54))
p.add_argument("pattern",choices=("one-t5","two-t4"))
p.add_argument("lo",type=int)
p.add_argument("hi",type=int)
p.add_argument("census",type=Path)
p.add_argument("trace",type=Path)
p.add_argument("stdout",type=Path)
a=p.parse_args()
pins={53:"6db62f3f8cd4c7a17aea51710ed5e3497b8aaaa8a68db0c985959d26807d6836",
      54:"7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189"}
def require(x,msg):
    if not x: raise SystemExit(msg)
census=a.census.read_bytes()
require(sha256(census).hexdigest()==pins[a.u],"wrong census")
head,*roots=census.decode().splitlines()[4:]
trace=a.trace.read_text().splitlines()
out=a.stdout.read_text().splitlines()
require(out[:5]==census.decode().splitlines()[:5],"wrong transcript census")
require(not any(line.startswith("path ") for line in out),"terminal path found")
require(0<=a.lo<a.hi<=len(roots),"invalid root range")
old=[0]*7
done=[]; skipped=[]
require(len(trace)<=2*(a.hi-a.lo),"too many root events")
for i,(start,finish) in enumerate(zip(trace[::2],trace[1::2]),a.lo):
    bank=roots[i].split()[2]
    require(start==f"root-start {i} {bank}",f"wrong start {i}")
    fields=finish.split()
    require(fields[1:4]==[str(i),bank,"0"],f"wrong finish, or survivor at {i}")
    if fields[0]=="root-skip":
        require(len(fields)==5 and int(fields[4])>0,f"bad timeout at {i}")
        skipped.append(i)
        continue
    require(fields[0]=="root-done" and len(fields)==11,f"invalid completion {i}")
    cumulative=list(map(int,fields[4:]))
    v=[x-y for x,y in zip(cumulative,old)]
    require(v[0]==1 and v[-1]==0 and min(v)>=0,f"invalid counters at {i}")
    old=cumulative
    done.append("\t".join(map(str,(a.pattern,i,bank,*v))))
if len(trace)%2:
    i=a.lo+len(trace)//2
    require(i<a.hi and trace[-1]==f"root-start {i} {roots[i].split()[2]}","invalid interrupted root")
if len(trace)==2*(a.hi-a.lo):
    joins={"one-t5":"5 0 1","two-t4":"4 2 0"}[a.pattern]
    line=f"run {a.u} {a.u-40} {54-a.u} 7 {joins} visits "+" ".join(map(str,old))+" survivors 0"
    require(out[-1]==line,"wrong final summary")
else:
    require(not any(line.startswith("run ") for line in out),"premature summary")
print(f"{a.pattern} completed {len(done)}; skipped {len(skipped)}: {skipped}; examined [{a.lo},{a.lo+len(trace)//2})",file=sys.stderr)
if done:print("\n".join(done))
