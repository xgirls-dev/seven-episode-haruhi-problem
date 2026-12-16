#!/usr/bin/env python3
"""Exact four-block path exclusion for W=7, D=3, U=60."""
from itertools import combinations_with_replacement, permutations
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

with Path(sys.argv[1]).open() as f:
    profiles={}
    for line in f:
        d,e,q,r,c,w=line.split()
        if q==r=="0":
            profiles.setdefault((int(d),int(e)),[]).append(w)

# Exhaust eligible resource profiles with four bounded blocks. The fourth
# is forced numerically after a sorted triple.
keys=sorted(profiles)
tuples=[]
for triple in combinations_with_replacement(keys,3):
    z=(60-sum(a for a,b in triple),10-sum(b for a,b in triple))
    if z>=triple[-1] and z in profiles:
        tuples.append((*triple,z))
require(tuples==[((14,2),(14,2),(16,3),(16,3))],"unexpected resource pattern")
shapes=[]
for t in [(14,2),(16,3)]:
    require(len(profiles[t])==3,"unexpected spelling count")
    for word in profiles[t]:
        end,mask=spell(word)
        require(len(mask)==30+11*t[0]-6*t[1],"block class count")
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
def search(state, used, joins, remain, depth):
    visits[depth]+=1
    if not joins:
        require(remain==(0,0) and used.bit_count()==720,"terminal resources")
        return
    p=states[state]
    for j in sorted(set(joins)):
        left=list(joins);left.remove(j)
        for t in tables[j][p[j:6]]:
            for side in (0,1):
                if not remain[side]:
                    continue
                left_blocks=tuple(x-(i==side) for i,x in enumerate(remain))
                for k in range(3*side,3*side+3):
                    end,mask=blocks[t][k]
                    if not mask&used:
                        search(end,used|mask,left,left_blocks,depth+1)
for joins in ((3,4,6),(3,5,5),(4,4,5)):
    visits=[0]*4
    for i,(end,mask) in enumerate(blocks[sid[identity]]):
        search(end,mask,joins,(1,2) if i<3 else (2,1),0)
    print(*joins,*visits,flush=True)
    answers.append(visits)
require(all(v[-1]==0 for v in answers),"complete path found")
