"""Generate or verify exact covering certificates for ordinary-ring forests."""
import argparse
import json
import subprocess
from collections import Counter
from itertools import combinations
from pathlib import Path

N = 720
DIR = Path(__file__).resolve().parent

def load_rings(path):
    js = "console.log(JSON.stringify(require(process.argv[1]).rings))"
    rings = json.loads(subprocess.check_output(["node", "-e", js, str(path.resolve())]))
    assert len(rings) == len({tuple(r) for r in rings}) == 840
    assert all(len(r) == len(set(r)) == 6 and min(r) >= 0 and max(r) < N for r in rings)
    return rings

def instance(mask, rings):
    assert 0 < mask < 1 << N
    outside = [i for i in range(N) if not mask >> i & 1]
    vertex = {v: j+1 for j, v in enumerate(outside)}
    es = [tuple(sorted(vertex.get(v, 0) for v in r)) for r in rings
          if sum(v not in vertex for v in r) <= 1]
    assert len(outside) % 5 == 0 and outside
    return len(outside)+1, len(outside)//5, es

def check(es, n, k, cert):
    y, pair_rows, d = cert["y"], cert["z"], cert["d"]
    assert type(d) is int and d > 0
    assert len(y) == n and all(type(t) is int and t >= 0 for t in y)
    z = {}
    for u, v, amount in pair_rows:
        assert all(type(t) is int for t in (u, v, amount))
        assert 0 <= u < v < n and amount >= 0 and (u, v) not in z
        z[u,v] = amount
    assert all(sum(y[v] for v in e)-sum(z.get(p, 0) for p in combinations(e, 2)) <= d
               for e in es)
    return sum(y)-sum(z.values()) > d*k

def propose(es, n, pair):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    pair_count = Counter(p for e in es for p in combinations(e, 2))
    pp = sorted(p for p, count in pair_count.items() if count >= 2) if pair else []
    ids = {p:n+i for i,p in enumerate(pp)}
    entries = [(i,v,1) for i,e in enumerate(es) for v in e]
    entries += [(i,ids[p],-1) for i,e in enumerate(es)
                for p in combinations(e, 2) if p in ids]
    rr,cc,values = zip(*entries)
    A=coo_matrix((values,(rr,cc)),shape=(len(es),n+len(pp))).tocsc()
    r=linprog([-1]*n+[1]*len(pp), A_ub=A,b_ub=np.ones(len(es)),
              bounds=(0,1),method="highs")
    if not r.success:
        return None
    scale=1000000
    y=[max(0,int(np.floor(t*scale))) for t in r.x[:n]]
    z={p:max(0,int(np.ceil(t*scale))) for p,t in zip(pp,r.x[n:])}
    d=max([scale]+[sum(y[v] for v in e)-sum(z.get(p,0) for p in combinations(e,2))
                   for e in es])
    return dict(y=y,z=[[*p,t] for p,t in z.items() if t],d=d)

def positive_controls(rings):
    used=set()
    selected=[]
    for ring in rings:
        if not used.intersection(ring):
            selected.append(ring)
            used.update(ring)
    for k in (1,2,8,24,48,72):
        assert len(selected)>=k
        outside={v for r in selected[:k] for v in r[1:]}
        mask=((1<<N)-1) ^ sum(1<<v for v in outside)
        assert len(outside)==5*k
        # Every selected ring attaches once to the contracted root.
        yield mask

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rings-js",type=Path,default=DIR/"verify-u22-ring.js")
    p.add_argument("--controls",type=Path,default=DIR/"ring-cover-controls.tsv")
    p.add_argument("--write-certificates",type=Path)
    p.add_argument("--check-certificates",type=Path)
    a=p.parse_args()
    rings=load_rings(a.rings_js)
    if a.check_certificates:
        rows=json.loads(a.check_certificates.read_text())
        for row in rows:
            n,k,es=instance(int(row["mask"],16),rings)
            assert check(es,n,k,row["cert"])
        print("exact certificates verified:",len(rows))
        return
    groups={"positive":list(positive_controls(rings))}
    for line in a.controls.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        group,h=line.split("\t")
        groups.setdefault(group,[]).append(int(h,16))
    certificates=[]
    for group, masks in groups.items():
        outcomes=[0,0]
        for mask in masks:
            n,k,es=instance(mask,rings)
            for mode in (0,1):
                cert=propose(es,n,bool(mode))
                if cert is not None and check(es,n,k,cert):
                    outcomes[mode]+=1
                    certificates.append(dict(group=group,mask=format(mask,"x"),mode=mode,cert=cert))
        if group=="positive":
            assert outcomes==[0,0]
        print(group,"cases",len(masks),"cover",outcomes[0],"cover+pair",outcomes[1])
    if a.write_certificates:
        a.write_certificates.write_text(json.dumps(certificates,separators=(",",":"))+"\n")

if __name__=="__main__":
    main()
