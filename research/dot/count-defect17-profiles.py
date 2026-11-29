"""Count relaxed Halfar piece profiles, not geometric realizations."""
import argparse
import hashlib
from collections import defaultdict
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("table", type=Path)
p.add_argument("cost", type=int, choices=(136, 137))
p.add_argument("--inherit-k16", action="store_true")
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
kernels = [(x+6*s, rows-x-5*s) for (s,x), rows in P.items()]
extras = [(x+7, 0, min(P[0,x],cap["R"][x])-x-6) for x in range(B-6)]
shifts = [(0,11,13)] + [(g,5+5*g,6+6*g) for g in range(1,E+1)] + [
          (g,11+5*g,13+6*g) for g in range(1,E+1)]
for g,dv,dw in shifts:
    for (s,x),rows in P.items():
        if x+6*s+dw <= B:
            extras.append((x+6*s+dw,g,rows-x-5*s-dv))
extras = [z for z in extras if z[2]>0]
# Extras are distinct item types, even if their resources agree.
# Processing one type at a time, in ascending weight, counts multisets once.
# Clamp accumulated extra value only once it is sufficient for even the
# lowest-valued kernel (which is kept even when its table value is negative).
top = V-min(v for w,v in kernels)
dp = [[defaultdict(int) for _ in range(E+1)] for _ in range(B+1)]
dp[0][0][0] = 1
for w,g,v in extras:
    for b in range(w,B+1):
        for e in range(g,E+1):
            for iv,n in dp[b-w][e-g].items():
                dp[b][e][min(top,iv+v)] += n
by = [0]*(E+1)
for w,v in kernels:
    for e in range(E+1):
        by[e] += sum(n for b in range(B-w+1) for iv,n in dp[b][e].items() if iv+v>=V)
print("cost",a.cost,"kernel16",a.inherit_k16,"extra types",len(extras),
      "by retained excess",by,"total",sum(by))
expect = {
    (136,False): [46647,63570,21219],
    (137,False): [406042,675519,357000,58207],
    (137,True): [404809,674001,356259,58175],
}
if (a.cost,a.inherit_k16) in expect:
    assert by == expect[a.cost,a.inherit_k16]
