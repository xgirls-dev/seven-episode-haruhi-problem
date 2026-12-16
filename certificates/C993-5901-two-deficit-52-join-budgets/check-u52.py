#!/usr/bin/env python3
"""Exact path search for selected deficit-52 long-join budgets."""
from itertools import permutations
from pathlib import Path
import sys

def require(ok,msg):
    if not ok:
        raise SystemExit(msg)

def cls(x):
    i=x.index(0)
    return x[i:]+x[:i]

def spell(word):
    s=tuple(range(7))
    used={s}
    for a in word:
        if a=="A":
            s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6])
            k=cls(s)
            require(k not in used,"A collision")
            used.add(k)
        elif a=="q":
            s=s[1:]+s[:1]
            require(cls(s) in used,"q did not merge")
        elif a=="B":
            s=(s[2],s[3],s[4],s[5],s[1],s[6],s[0])
            k=cls(s)
            require(k not in used,"B collision")
            used.add(k)
        else:
            for _ in range(int(a)):
                s=(s[1],s[2],s[3],s[4],s[5],s[0],s[6])
                k=cls(s)
                require(k not in used,"O collision")
                used.add(k)
    return s,used

from collections import Counter
from functools import lru_cache

# Each literal bank row lists deficit, excess, merged seam count,
# internal repeats, closure and spelling.
rows=[]
with Path(sys.argv[1]).open() as f:
    for row in f:
        d,e,q,r,c,w=row.split()
        d,e,q,r,c=map(int,(d,e,q,r,c))
        if e<=7:rows.append(((d,e,q),r,c,w))
require(len(rows)==34350 and all(r==0 for p,r,c,w in rows),"block census differs")
maxd=[max(d for (d,f,q),r,c,w in rows if f==e) for e in range(8)]
require(maxd==[4,10,14,16,16,20,22,26],"low-excess maxima differ")
require(all(x<=4+6*i for i,x in enumerate(maxd)),"scalar deficit bound differs")

def prepare(n,U,E,Q):
    profiles={}
    for p,r,c,w in rows:
        if p[0]<=U and p[1]<=E and p[2]<=Q:
            profiles.setdefault(p,[]).append(w)
    @lru_cache(None)
    def feasible(n,d,e,q):
        if min(d,e,q)<0:return False
        if n==0:return d==e==0
        return any(feasible(n-1,d-a,e-b,q-c) for a,b,c in profiles)
    kept=[(p,w) for p,words in profiles.items() for w in words
          if feasible(n-1,U-p[0],E-p[1],Q-p[2])]
    return kept,feasible

# The only closed short-seam cycle which survives S=1's cost test.
_,cycle_path_feasible=prepare(5,52,7,1)
cycles=[(p,c,w) for p,r,c,w in rows if c and
        any(cycle_path_feasible(5,52-p[0],e,1-p[2]) for e in range(7-p[1]))]
require(cycles==[((0,0,0),1,"5A5A5A5A5")],"nonordinary short-seam cycle census differs")

states=list(permutations(range(7)))
identity=states[0]
sid={s:i for i,s in enumerate(states)}
cid={k:1<<i for i,k in enumerate(x for x in states if x[0]==0)}
ends={}
for j in (3,4,5,6):
    ends[j]=[]
    for t in states:
        if t[:6-j]!=identity[j:6]:continue
        s=identity[:6]+t[6-j:6]
        if all(len(set(s[k:k+6]))<6 for k in range(1,j)):
            ends[j].append(t)
require([len(ends[j]) for j in (3,4,5)]==[8,44,296],"reference join counts differ")

@lru_cache(None)
def targets(i,j):
    p=states[i]
    return tuple(sid[tuple(p[x] for x in t)] for t in ends[j])

def run(n,U,E,Q,patterns):
    kept,feasible=prepare(n,U,E,Q)
    print("bank",n,U,E,Q,len({p for p,w in kept}),len(kept),flush=True)
    shapes=[]
    for (d,e,q),word in kept:
        end,mask=spell(word)
        require(len(mask)==30+11*d-6*e+5*q,"block class count differs")
        shapes.append((end,sorted(mask)))

    @lru_cache(None)
    def transformed(i,k):
        p=states[i]
        end,mask=shapes[k]
        present=0
        for c in mask:
            q=tuple(p[x] for x in c)
            present|=cid[cls(q)]
        require(present.bit_count()==len(mask),"bad transform")
        return sid[tuple(p[x] for x in end)],present

    @lru_cache(None)
    def choices(n,d,e,q):
        return tuple(k for k,((a,b,c),_) in enumerate(kept) if feasible(n-1,d-a,e-b,q-c))

    def search(state,used,joins,d,e,q,depth):
        visits[depth]+=1
        if not joins:
            require(depth==n-1 and d==e==0 and used.bit_count()==30*n+11*U-6*E+5*(Q-q),"terminal resources differ")
            return
        opts=choices(len(joins),d,e,q)
        if not opts:return
        for j in sorted(set(joins)):
            left=list(joins);left.remove(j)
            for t in targets(state,j):
                for k in opts:
                    end,mask=transformed(t,k)
                    if not mask&used:
                        a,b,c=kept[k][0]
                        search(end,used|mask,left,d-a,e-b,q-c,depth+1)
    for joins in patterns:
        visits=[0]*n
        for k,((a,b,c),_) in enumerate(kept):
            end,mask=transformed(0,k)
            search(end,mask,joins,U-a,E-b,Q-c,0)
        print(*joins,*visits,flush=True)
        require(visits[-1]==0,"complete path found")

p7=((3,3,3,6),(3,3,4,5),(3,4,4,4))
p8=((3,3,3,3,6),(3,3,3,4,5),(3,3,4,4,4))
if sys.argv[2] in ("7","all"):
    run(5,52,7,8,p7)
    run(5,52,6,1,p7)
if sys.argv[2] in ("8","all"):
    run(6,52,7,2,p8)
