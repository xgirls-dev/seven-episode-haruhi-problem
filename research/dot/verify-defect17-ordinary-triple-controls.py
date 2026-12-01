from itertools import permutations,combinations
from pathlib import Path
P=list(permutations(range(7)))
classes=[p for p in P if p[0]==0];ix={p:i for i,p in enumerate(classes)}
def action(p,j):
 q=tuple(p[i] for i in classes[j]);z=q.index(0);return ix[q[z:]+q[:z]]
def orbit(a,b):return {tuple(sorted((action(p,a),action(p,b)))) for p in P}
x=orbit(0,1)
neg=next((0,b,c) for b,c in combinations(range(2,720),2) if not any(tuple(sorted(pair)) in x for pair in combinations((0,b,c),2)))
pos=(0,1,2)
# A+B has placements, but no pair of unused holes can receive the second two-class footprint.
two_orbit=orbit(0,2)
last=None
for z,t in combinations(range(2,80),2):
 H=(0,1,z,t)
 if all(tuple(sorted(set(H)-set(a))) not in two_orbit for a in combinations(H,2) if a in x):
  last=H
  break
assert last
controls=[(neg,[0,1],[0]),(pos,[0,1],[0]),(last,[0,1],[0,2])]
L=[str(len(controls))]
for i,(holes,b,c) in enumerate(controls):
 L.append(f'{i} -1')
 for q in ([i for i in range(720) if i not in holes],b,c):
  L.extend((f'{len(q)} 1',' '.join(map(str,q))))
Path('defect17-triple-controls.txt').write_text('\n'.join(L)+'\n')
