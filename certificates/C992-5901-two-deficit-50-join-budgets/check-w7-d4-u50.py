#!/usr/bin/env python3
"""Exact five-block path search for W=7, D=4, U=50."""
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

words=[]
maxd=[-1]*6
with Path(sys.argv[1]).open() as f:
    for line in f:
        d,e,q,r,c,w=line.split()
        d,e,q,r=map(int,(d,e,q,r))
        if e>5: continue
        maxd[e]=max(maxd[e],d)
        require(r==0,"unexpected repeating low-excess block")
        if (d,e)==(10,1):
            require(q==0,"unexpected q seam on an extremal block")
            words.append(w)
require(maxd==[4,10,14,16,16,20],"low-excess deficit census differs")
require(len(words)==2,"unexpected extremal spelling count")
shapes=[]
for word in words:
    end,mask=spell(word)
    require(len(mask)==134,"block class count differs")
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
def search(state,used,joins,depth):
    visits[depth]+=1
    if not joins:
        require(depth==4 and used.bit_count()==670,"terminal resources differ")
        return
    p=states[state]
    for j in sorted(set(joins)):
        left=list(joins);left.remove(j)
        for t in tables[j][p[j:6]]:
            for end,mask in blocks[t]:
                if not mask&used:
                    search(end,used|mask,left,depth+1)
for joins in ((3,3,3,6),(3,3,4,5),(3,4,4,4)):
    visits=[0]*5
    for end,mask in blocks[sid[identity]]:
        search(end,mask,joins,0)
    print(*joins,*visits,flush=True)
    answers.append(visits)
require(all(v[-1]==0 for v in answers),"complete path found")
