"""Count relaxed Halfar piece profiles, not geometric realizations."""
import argparse
import hashlib
from collections import Counter
from itertools import combinations
from collections import defaultdict
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("table", type=Path)
p.add_argument("cost", type=int, choices=(136, 137))
p.add_argument("--inherit-k16", action="store_true")
p.add_argument("--frontier", type=Path, help="optional output path for geometric obligations")
a = p.parse_args()
B = 6*a.cost - 720
V = 720 - 5*a.cost
E = a.cost-134
assert hashlib.sha256(a.table.read_bytes()).hexdigest() == "61bd7df485a6847b458f829b14542293ab4fcace789eab56c022112efc2eda7e"
cap = {k.strip(): list(map(int, vs.split()))
       for k, vs in (line.split(":") for line in a.table.read_text().splitlines() if line)}
assert set(cap) == {str(i) for i in range(12)} | {"R"}
assert all(len(row)==97 for row in cap.values())
P = {}
# Increasing holes, then link count, makes both cuts acyclic.
for x in range(B+1):
    for s in range((B-x)//6+1):
        if str(s) in cap and x < len(cap[str(s)]):
            P[s,x] = cap[str(s)][x]
        elif s:
            P[s,x] = max(P[i,d]+P[s-1-i,x-d] for i in range(s) for d in range(x+1))
        else:
            P[0,x] = min(max(P[0,d]+P[0,x-d] for d in range(c,c+5))
                         for c in range(1,x-4))
        if a.inherit_k16 and x+6*s <= 96:
            P[s,x] = min(P[s,x], x+5*s+39)
# Each item: links (-1 for ring), piece weight, upper value, overlap
# allowance from borrowing, required item excess, value loss, weight loss.
kernel = [(s, x+6*s, rows-x-5*s, 0, 0, 0, 0) for (s,x),rows in P.items()]
extra = [(-1,x,min(P[0,x],cap["R"][x])-x,1,0,6,7) for x in range(8,B-6)]
shifts = [(0,11,13,1)] + [(g,5+5*g,6+6*g,0) for g in range(1,E+1)] + [
          (g,11+5*g,13+6*g,1) for g in range(1,E+1)]
for g,dv,dw,borrow in shifts:
    for (s,x),rows in P.items():
        if x+6*s+dw <= B:
            extra.append((s,x+6*s,rows-x-5*s,borrow,g,dv,dw))
extra = [p for p in extra if p[2]>p[5]]
bins = [[] for _ in range(B+1)]
for k in kernel: bins[k[1]].append(k)
# Upper envelope for a kernel plus any multiset of positive extras.
best = [[-10**6]*(E+1) for _ in range(B+1)]
for b in range(B+1):
    for e in range(E+1):
        best[b][e] = max([k[2] for k in bins[b]] + ([best[b-1][e]] if b else []) + [-10**6])
for b in range(1,B+1):
    for e in range(E+1):
        for l,w,v,o,g,dv,dw in extra:
            if w+dw<=b and g<=e:
                best[b][e] = max(best[b][e],best[b-w-dw][e-g]+v-dv)

# Published scope of section 2.9, §4.7 as-run sizes where indicated.
# Every ring retained has actual value >= 7 and holes >= 8.
rules = [
 ("T1",(7,7),0,50,84,1), ("T2",(7,),1,46,89,1),
 ("T3",(5,),2,52,82,2), ("T4",(4,4),1,56,77,2),
 ("T5",(3,3,3),0,60,72,2), ("T6",(2,),3,58,75,3),
 ("T7",(1,1),2,62,70,3), ("T8",(0,0,0),1,66,65,2),
 ("T9",(0,),4,64,68,4)]
by_size = defaultdict(list)
for row in rules:
    by_size[len(row[1])+row[2]].append(row)

seen = Counter()
left = Counter()
killed = Counter()
signatures = Counter()
maxpieces = 0
chosen = []
def rec(start, budget, avail, value, shift, added_cap):
    global maxpieces
    if value + best[budget][avail] < V: return
    for b in range(budget+1):
        for k in bins[b]:
            if value + k[2] < V: continue
            eps = E-avail
            seen[eps] += 1
            pieces = (k,*chosen)
            maxpieces=max(maxpieces,len(pieces))
            slack = added_cap+k[2]-shift-V
            if not a.inherit_k16 and any(p[0]>=0 and p[1]<=96 and p[2]-slack>=40 for p in pieces):
                killed["K"]+=1
                continue
            hit = None
            for size, group in by_size.items():
                for subset in combinations(pieces, size):
                    W = sum(p[1] for p in subset)
                    low = sum(p[2] for p in subset)-slack
                    overlap = sum(p[3] for p in subset)
                    ls = sorted(p[0] for p in subset if p[0]>=0)
                    for label, caps, nr, V0, W0, B0 in group:
                        if (len(ls)+nr==size and len(ls)==len(caps) and low>=V0 and W<=W0 and overlap<=B0
                                and all(x<=y for x,y in zip(ls,caps))):
                            hit = label
                            break
                    if hit: break
                if hit: break
            if hit:
                killed[hit]+=1
            else:
                left[eps]+=1
                signature = (tuple(sorted(p[0] for p in pieces)),V+shift,
                             sum(p[1] for p in pieces),sum(p[3] for p in pieces))
                signatures[signature]+=1
    for i in range(start,len(extra)):
        z=extra[i]
        l,w,v,o,g,dv,dw=z
        b=budget-w-dw
        if b<0 or g>avail or value+v-dv+best[b][avail-g]<V: continue
        chosen.append(z)
        rec(i,b,avail-g,value+v-dv,shift+dv,added_cap+v)
        chosen.pop()
rec(0,B,E,0,0,0)
print("total by excess:", sorted(seen.items()))
print("removed:", sum(killed.values()), dict(sorted(killed.items())))
print("residual by excess:", sorted(left.items()), "total",sum(left.values()))
print("residual signatures:",len(signatures),"max pieces",maxpieces)
if a.cost==136 and not a.inherit_k16:
    assert seen=={0:46647,1:63570,2:21219} and not left
if a.cost==137:
    assert list(seen[e] for e in range(4)) == (
           [404809,674001,356259,58175] if a.inherit_k16 else [406042,675519,357000,58207])
# A weaker obligation has lower V, higher W and overlap budget, and
# componentwise higher sorted link caps. Keep its profile provenance count only
# in signatures: dominance can cover a profile but does not eliminate it.
def grouping(key):
    ls=key[0]
    return (len(ls),ls.count(-1))
def order(key):
    ls,v,w,o=key
    return (grouping(key),v,-w,-o,-sum(ls),ls)
fronts=defaultdict(list)
for sig in sorted(signatures,key=order):
    ls,v,w,o=sig
    group=fronts[grouping(sig)]
    if any(v0<=v and w0>=w and o0>=o and all(a>=b for a,b in zip(ls0,ls))
           for ls0,v0,w0,o0 in group):
        continue
    group.append(sig)
print("dominance frontier:",sorted((k,len(v)) for k,v in fronts.items()),
      "total",sum(map(len,fronts.values())))
for sig in signatures:
    ls,v,w,o=sig
    assert any(v0<=v and w0>=w and o0>=o and all(a>=b for a,b in zip(ls0,ls))
               for ls0,v0,w0,o0 in fronts[grouping(sig)])
if a.cost==137 and a.inherit_k16:
    assert left=={0:404809,1:611140,2:273014,3:24323}
    assert len(signatures)==3314 and sum(killed.values())==179958
if a.frontier:
    lines=["links(-1=ring)\tmin_value\tmax_weight\tmax_overlap"]
    for ls,v,w,o in [s for group in fronts.values() for s in group]:
        lines.append(",".join(map(str,ls))+f"\t{v}\t{w}\t{o}")
    a.frontier.write_text("\n".join(lines)+"\n")
