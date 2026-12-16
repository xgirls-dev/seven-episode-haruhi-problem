#!/usr/bin/env python3
"""Exact six-block path search for W=8, D=5, U=50."""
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

profiles={}
with Path(sys.argv[1]).open() as f:
    for row in f:
        d,e,q,r,c,w=row.split()
        d,e,q,r=map(int,(d,e,q,r))
        if e>5:continue
        require(r==0,"unexpected low-excess repetition")
        profiles.setdefault((d,e,q),[]).append(w)

@lru_cache(None)
def feasible(n,d,e,q):
    if min(d,e,q)<0:return False
    if n==0:return d==e==0
    return any(feasible(n-1,d-x,e-y,q-z) for x,y,z in profiles)

kept=[(p,w) for p,words in profiles.items() for w in words
      if feasible(5,50-p[0],5-p[1],4-p[2])]
expected={(0,0,0):1,(2,0,0):1,(4,0,0):1,(6,1,0):4,(8,1,0):3,(10,1,0):2,(12,2,0):5,(14,2,0):3}
require(Counter(p for p,w in kept)==expected,"eligible spellings differ")
shapes=[]
for (d,e,q),word in kept:
    end,mask=spell(word)
    require(len(mask)==30+11*d-6*e+5*q,"block class count differs")
    shapes.append((end,sorted(mask)))

# All suffix-preserving targets are allowed, including any extra good
# intermediate windows. This is a superset of real long joins.
states=list(permutations(range(7)))
identity=states[0]
sid={s:i for i,s in enumerate(states)}
cid={k:1<<i for i,k in enumerate(x for x in states if x[0]==0)}
tables={}
for j in (3,4,5,6):
    table={}
    for i,s in enumerate(states):
        table.setdefault(s[:6-j],[]).append(i)
    tables[j]=table
blocks=[]
for p in states:
    transformed=[]
    for end,mask in shapes:
        present=0
        for c in mask:
            q=tuple(p[x] for x in c)
            present|=cid[cls(q)]
        require(present.bit_count()==len(mask),"bad transform")
        transformed.append((sid[tuple(p[x] for x in end)],present))
    blocks.append(transformed)

answers=[]
@lru_cache(None)
def choices(n,d,e,q):
    return tuple(k for k,((a,b,c),_) in enumerate(kept) if feasible(n-1,d-a,e-b,q-c))

def search(state,used,joins,d,e,q,depth):
    visits[depth]+=1
    if not joins:
        require(depth==5 and d==e==0 and used.bit_count()==700,"terminal resources differ")
        return
    p=states[state]
    opts=choices(len(joins),d,e,q)
    if not opts:return
    for j in sorted(set(joins)):
        left=list(joins);left.remove(j)
        for t in tables[j][p[j:6]]:
            opts_at_t=blocks[t]
            for k in opts:
                end,mask=opts_at_t[k]
                if not mask&used:
                    a,b,c=kept[k][0]
                    search(end,used|mask,left,d-a,e-b,q-c,depth+1)
for joins in ((3,3,3,3,6),(3,3,3,4,5),(3,3,4,4,4)):
    visits=[0]*6
    for k,(end,mask) in enumerate(blocks[sid[identity]]):
        a,b,c=kept[k][0]
        search(end,mask,joins,50-a,5-b,4-c,0)
    print(*joins,*visits,flush=True)
    answers.append(visits)
require(all(v[-1]==0 for v in answers),"complete path found")
