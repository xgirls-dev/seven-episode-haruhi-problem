import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

def need(ok, message):
    if not ok: raise SystemExit(message)

need(len(sys.argv)==4,"usage: census bank direct-fourth-ledger")
census=Path(sys.argv[1]).read_bytes()
need(sha256(census).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
bank=Path(sys.argv[2])
digest=sha256()
with bank.open("rb") as f:
    for chunk in iter(lambda:f.read(1<<20),b""):digest.update(chunk)
need(digest.hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
root=7026; index=7595997
r=census.decode().splitlines()[5+root].split()
need(r[:3]==["root","7026","7595997"],"wrong root")
second=None
n=-1
for ln in bank.open():
    d,e,q,repeats,close,s=ln.split()
    if int(d)>48 or int(e)>13 or int(q)>0 or int(repeats):continue
    n+=1
    if n==index:second=(int(d),int(e),int(q),s);break
need(second==(0,0,0,"5A5A5A5A5"),"wrong second block")
states=list(permutations(range(7)))
def cyc(t):
    i=t.index(0);return t[i:]+t[:i]
def walk(s,sp,occupied=None):
    need(occupied is None or cyc(s) not in occupied,"initial collision")
    m={cyc(s)} if occupied is None else set(occupied)|{cyc(s)}
    for op in sp:
        if op=="A": ss=[s[2:6]+(s[1],s[0],s[6])]
        elif op=="B":ss=[s[2:6]+(s[1],s[6],s[0])]
        elif op=="q":s=s[1:]+s[:1];continue
        else:
            need(op in "012345","invalid block instruction")
            ss=[];t=s
            for _ in range(int(op)):t=t[1:6]+(t[0],t[6]);ss.append(t)
        for s in ss:
            c=cyc(s);need(c not in m,"block collision");m.add(c)
    return s,m
def targets(s,j):
    out=[]
    for t in states:
        if t[:6-j]!=s[j:6]:continue
        w=s[:6]+t[6-j:6]
        if all(len(set(w[a:a+6]))<6 for a in range(1,j)):out.append(t)
    need(len(out)=={3:8,4:44}[j],"wrong bridge census")
    return out
s,m=walk(tuple(range(7)),r[-1])
need(len(m)==30+11*int(r[3])-6*int(r[4])+5*int(r[5]),"wrong root geometry")
arr=targets(s,3)
u,mm=walk(arr[0],second[3],m)
need(len(mm)==60,"wrong occupied class count")
v,mmm=walk(targets(u,3)[0],second[3],mm)
need(len(mmm)==90,"wrong third block class count")
groups={}
for j in (3,4):
    for key,t in enumerate(targets(v,j)):
        inv={v:i for i,v in enumerate(t)}
        sig=(j,tuple(sorted(cyc(tuple(inv[v] for v in c)) for c in mmm)),cyc(t) in mmm)
        groups.setdefault(sig,[]).append(key+(0 if j==3 else 8))
# Equal normalized masks at the same fourth-join type induce the same
# continuation under a bijective relabeling, including the blocked flag.
need(len(groups)==26 and all(len(g)==2 for g in groups.values()),"wrong symmetry census")
with Path(sys.argv[3]).open() as f:
    rows=list(csv.DictReader(f,delimiter="\t"))
direct={}
for a in rows:
    k=int(a["fourth_lo"])
    need(0<=k<52 and int(a["fourth_hi"])==k+1 and k not in direct,"invalid singleton source")
    need([int(a[x]) for x in ("root","bank_offset","bridge_weight","bridge_index","target","second_index","third_key","third_block_index")]==[7026,7595997,3,0,864,7595997,0,7595997],"wrong scope")
    v=[int(a[f"depth_{i}"]) for i in range(1,10)]
    need(v[:3]==[1,1,1] and min(v)>=0 and v[-1]==0,"invalid exact visit counts")
    direct[k]=v
controls=0; nonzero=0
for (j,sig,blocked),(a,b) in groups.items():
    if blocked:
        for k in (a,b):
            if k in direct:need(not any(direct[k][3:]),"blocked source has a continuation")
    if a in direct and b in direct:
        need(direct[a]==direct[b],"independent counts disagree")
        controls+=1
        nonzero+=bool(any(direct[a][3:]))
    elif a in direct or b in direct:
        src,dst=(a,b) if a in direct else (b,a)
        print(7026,7595997,3,0,864,7595997,0,7595997,dst,dst+1,*direct[src],sep="\t")
need(controls>=2 and nonzero>=1,"two independent controls including nontrivial required")
print(f"26 paired normalized masks, {controls} independent controls",file=sys.stderr)
