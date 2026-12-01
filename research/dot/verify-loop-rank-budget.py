#!/usr/bin/env python3
"""Exact spanning tree search for tight zero/low-slack ordinary six-cycle completion."""
from collections import Counter
from itertools import combinations,permutations
from collections import defaultdict
from pathlib import Path
from random import Random
import json
import sys

A='1234567';N=720
def canon(s):
    j=s.index(min(s));return s[j:]+s[:j]
C={('1'+''.join(s)):i for i,s in enumerate(permutations(A[1:]))}
L=[]; WORD=[]
for a in A:
    q=''.join(x for x in A if x!=a)
    for p in permutations(q[1:]):
        w=q[0]+''.join(p)
        WORD.append(w)
        L.append(tuple(sorted(C[canon(w[:i]+a+w[i:])] for i in range(1,7))))
assert len(L)==len(set(L))==840 and all(len(set(e))==6 for e in L)

def spell(w,closed):
    if not set(w)<=set(A):raise ValueError("not a sequence over the seven labels")
    n=len(w)
    if closed:w+=w[:5]
    s={w[i:i+6] for i in range(n if closed else n-5)}
    good={C[canon(p+next(x for x in A if x not in p))] for p in s if len(set(p))==6}
    bad={p for p in s if len(set(p))<6}
    return good,bad

def root_problem(path,cycles,slots):
    group=[spell(path,False)]+[spell(c,True) for c in cycles]
    # A common circular class or common repeated-letter state joins two
    # anchors. Closure is transitive and starts with all given pieces.
    while True:
        pair=next(((i,j) for i,(u,v) in enumerate(group)
                   for j in range(i+1,len(group)) if u&group[j][0] or v&group[j][1]),None)
        if pair is None:break
        i,j=pair;u,v=group[j];a,b=group[i];group[i]=(a|u,b|v);group.pop(j)
    covered=set().union(*(x[0] for x in group))
    k=len(group)
    n=k+N-len(covered)
    rank_slack=5*slots-(n-1)
    if not 0<=rank_slack<=4:
        return n,[],k,len(covered),5*slots-(N-len(covered))
    vertices={}
    for i,(v,_) in enumerate(group):
        for x in v:vertices[x]=i
    for i,x in enumerate(sorted(set(range(N))-covered),k):vertices[x]=i
    assert len(vertices)==N
    edges=[]
    for j,p in enumerate(L):
        q=tuple(sorted({vertices[x] for x in p}))
        if len(q)>=6-rank_slack:edges.append((j,q))
    return n,edges,k,len(covered),5*slots-(N-len(covered))

def rank_forest(n,edges,slots,limit=5000,separators=True):
    nodes=0
    stat=Counter()
    sys.setrecursionlimit(12000)
    def go(n,E,slots):
        nonlocal nodes
        if n==1:return [] if slots==0 else None
        nodes+=1
        if nodes>limit:raise TimeoutError()
        slack=5*slots-(n-1)
        assert 0<=slack<=4
        # Every component must be incident with a still-compatible line.
        near=[[] for _ in range(n)]
        for j,(_,p) in enumerate(E):
            for v in p:near[v].append(j)
        v=min(range(n),key=lambda u:len(near[u]))
        if not near[v]:
            stat['dead']+=1;return None
        adjacency=[[n+e for e in q]for q in near]+[list(p) for _,p in E]
        tin=[-1]*len(adjacency);low=[0]*len(adjacency);t=0
        bridges=set();bad=False
        def dfs(x,parent):
            nonlocal t,bad
            tin[x]=low[x]=t;t+=1
            sub=int(x<n);child_sum=residue=0
            for y in adjacency[x]:
                if y==parent:continue
                if tin[y]>=0:low[x]=min(low[x],tin[y]);continue
                c=dfs(y,x);sub+=c
                low[x]=min(low[x],low[y])
                if low[y]>=tin[x]:
                    if x<n:
                        child_sum+=c;residue+=(-c)%5
                    if x>=n:bridges.add(x-n)
            if x<n and residue+(-(n-1-child_sum))%5>slack:bad=True
            return sub
        dfs(0,-1)
        if t!=len(adjacency):
            stat['disconnected']+=1;return None
        if separators and bad:
            stat['class_separator_mod5']+=1;return None
        if separators and bridges:
            # Every such line is forced. Check the separated parts for
            # every forced line before choosing the next contraction.
            for bridge in sorted(bridges):
                gone=n+bridge
                covered={gone}
                endpoints=set(E[bridge][1])
                need=6-len(endpoints)
                for start in endpoints:
                    if start in covered:continue
                    seen={start};todo=[start];covered.add(start)
                    for u in todo:
                        for y in adjacency[u]:
                            if y not in covered:covered.add(y);seen.add(y);todo.append(y)
                    need+=(-(sum(x<n for x in seen)-len(seen&endpoints)))%5
                if need>slack:
                    stat['line_separator_mod5']+=1;return None
                assert len(covered)==len(adjacency)
            options=[min(bridges)];stat['forced_separator']+=1
        elif len(near[v])==1:
            options=near[v];stat['forced_degree']+=1
        else:
            options=near[v];stat['branches']+=1
        for j in options:
            label,line=E[j]
            group=set(line)
            d=len(line)-1;newSlack=slack-(5-d)
            if newSlack<0:continue
            leaders=[min(line) if x in group else x for x in range(n)]
            pr={x:i for i,x in enumerate(sorted(set(leaders)))}
            ids=[pr[y] for y in leaders]
            out=[]
            for k,(ll,q) in enumerate(E):
                if j==k:continue
                v2=tuple(sorted({ids[x] for x in q}))
                if len(v2)>=6-newSlack:out.append((ll,v2))
            rest=go(n-d,out,slots-1)
            if rest is not None:return [label]+rest
        return None
    try:return go(n,edges,slots),nodes,False,dict(stat)
    except TimeoutError:return None,nodes,True,dict(stat)

def verify_tree(n,E,chosen,slots):
    D=dict(E)
    assert len(set(chosen))==len(chosen)==slots
    sets=[{i} for i in range(n)]
    for i in chosen:
        line=set(D[i])
        touched=[s for s in sets if s&line]
        assert len(touched)>=2
        sets=[s for s in sets if not s&line]+[set().union(*touched)]
    assert len(sets)==1

def brute(n,E,slots):
    # Independent literal connectivity after choosing the forced count.
    for group in combinations(E,slots):
        seen={0}
        while True:
            new=seen.union(*(set(v) for _,v in group if seen.intersection(v)))
            if new==seen:break
            seen=new
        if len(seen)==n:return True
    return False

def controls():
    rng=Random(281811)
    hist=Counter()
    for i in range(720):
        slots=2+i%2;slack=(i//2)%5;n=5*slots+1-slack
        E0={tuple(sorted(rng.sample(range(n),6)))for _ in range(rng.randrange(2,15))}
        if i%5==0:
            rest=list(range(1,n))
            chunks=[rest[j:j+5] for j in range(0,len(rest),5)]
            for q in chunks:
                x={0,*q}
                options=[v for v in range(n) if v not in x]
                E0.add(tuple(sorted(x|set(options[:6-len(x)]))))
        E=list(enumerate(sorted(E0)))
        expected=brute(n,E,slots)
        for filt in (False,True):
            found,nodes,capped,stats=rank_forest(n,E,slots,50000,filt)
            assert not capped and (found is not None)==expected
            if found is not None:verify_tree(n,E,found,slots)
            if filt:hist.update(stats)
        hist['positives' if expected else 'negatives']+=1
    # Explicit modular separator fixture: the only spanning bridge
    # touches two vertices of a six-vertex branch and four of a ten-vertex
    # branch. Their vertex counts have the wrong residues.
    V=[tuple(range(6)),(0,1,6,7,8,9),(6,7,8,9,10,11),(6,7,12,13,14,15)]
    assert rank_forest(16,list(enumerate(V)),3)[3].get('line_separator_mod5',0)+         rank_forest(16,list(enumerate(V)),3)[3].get('class_separator_mod5',0)>0
    print(json.dumps({'synthetic_controls':dict(hist)},sort_keys=True),flush=True)

def materialize(path,cycles,lines):
    edges=defaultdict(list);expected=0
    def add(w,close):
        nonlocal expected
        length=len(w)
        if close:w+=w[:6]
        for i in range(length if close else length-6):
            edges[w[i:i+6]].append(w[i+1:i+7]);expected+=1
    for p in permutations(A):add(''.join(p),False)
    add(path,False)
    for w in cycles:add(w,True)
    for i in lines:add(WORD[i],True)
    todo=[path[:6]];out=[]
    while todo:
        x=todo[-1]
        if edges[x]:todo.append(edges[x].pop())
        else:out.append(todo.pop())
    out.reverse()
    assert len(out)==expected+1 and all(x[1:]==y[:5] for x,y in zip(out,out[1:]))
    w=out[0]+''.join(x[-1] for x in out[1:])
    assert len(w)==5040+len(path)+sum(map(len,cycles))+6*len(lines)
    assert len({w[i:i+7]for i in range(len(w)-6)if len(set(w[i:i+7]))==7})==5040
    return w

def main():
    controls()
    for f in sys.argv[1:]:
        data=Path(f).read_text().splitlines();store=Counter()
        for j,s in enumerate(data,1):
            if f.endswith('.jsonl'):
                p=json.loads(s)
                if 'path' not in p:continue
                w=p['path'];c=p.get('circles',[p['circle']] if 'circle'in p else [])
                slots=p['ordinarySlots']
            else:
                w=s.strip();c=[];size=len(spell(w,False)[0]);slots=(720-size)//5
            n,E,k,a,slack=root_problem(w,c,slots)
            if not 0<=slack-(k-1)<=4:
                store['outside_rank_slack']+=1;continue
            store['tested']+=1
            res,nodes,cap,stats=rank_forest(n,E,slots,2000)
            store['nodes']+=nodes;store.update(stats)
            if cap:store['cap']+=1
            elif res is None:store['negative']+=1
            else:
                verify_tree(n,E,res,slots);materialize(path=w,cycles=c,lines=res);store['positive_connectivity']+=1
                print(json.dumps({'case':j,'n':n,'path':f,'anchors':k,'loops':slots,'class_cover':a,'witnessLines':res}),flush=True)
        print(json.dumps({'file':f,'summary':dict(store)},sort_keys=True),flush=True)
if __name__=="__main__":main()
