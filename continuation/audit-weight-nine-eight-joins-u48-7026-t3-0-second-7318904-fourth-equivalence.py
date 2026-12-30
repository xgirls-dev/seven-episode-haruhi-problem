import csv
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

def need(ok, message):
    if not ok: raise SystemExit(message)

need(len(sys.argv)==5,"usage: census bank direct-fourth-key0 direct-fourth-key1")
census=Path(sys.argv[1]).read_bytes()
need(sha256(census).hexdigest()=="f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc","wrong census")
bank=Path(sys.argv[2])
digest=sha256()
with bank.open("rb") as f:
    for chunk in iter(lambda:f.read(1<<20),b""):digest.update(chunk)
need(digest.hexdigest()=="f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224","wrong bank")
root=7026; index=7318904
r=census.decode().splitlines()[5+root].split()
need(r[:3]==["root","7026","7595997"],"wrong root")
second=None; thirdblock=None
n=-1
for ln in bank.open():
    d,e,q,repeats,close,s=ln.split()
    if int(d)>48 or int(e)>13 or int(q)>0 or int(repeats):continue
    n+=1
    if n==index:second=(int(d),int(e),int(q),s)
    if n==7595997:thirdblock=(int(d),int(e),int(q),s);break
need(second==(2,0,0,"5A5A5A5A3A5A5A5A5"),"wrong second block")
need(thirdblock==(0,0,0,"5A5A5A5A5"),"wrong third block")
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
need(len(mm)==82,"wrong occupied class count")

# Both third joins use type 3, the same bank block and the same resources.
# The fourth continuation is invariant under global symbol relabeling;
# compare normalized occupied classes and the blocked flag for each ordinal.
groups={}
for k in (0,1):
    t=targets(u,3)[k]
    v,mmm=walk(t,thirdblock[3],mm)
    need(len(mmm)==112,"wrong third block class count")
    keys=[]
    for j in (3,4):
        for a in targets(v,j):
            inv={x:i for i,x in enumerate(a)}
            keys.append((j,tuple(sorted(cyc(tuple(inv[x] for x in c)) for c in mmm)),cyc(a) in mmm))
    groups[k]=keys
need(len(groups[0])==52 and groups[0]==groups[1],"fourth masks differ")
direct=[]
for k,fn in enumerate(sys.argv[3:]):
    with Path(fn).open() as f:
        rows=list(csv.DictReader(f,delimiter="	"))
    vals={}
    for a in rows:
        i=int(a["fourth_lo"])
        need(0<=i<52 and int(a["fourth_hi"])==i+1 and i not in vals,"invalid singleton source")
        need([int(a[x]) for x in ("root","bank_offset","bridge_weight","bridge_index","target","second_index","third_key","third_block_index")]==[7026,7595997,3,0,864,7318904,k,7595997],"wrong scope")
        v=[int(a[f"depth_{j}"]) for j in range(1,10)]
        need(v[:3]==[1,1,1] and min(v)>=0 and v[-1]==0,"invalid exact visit counts")
        if groups[k][i][2]:need(not any(v[3:]),"blocked fourth choice has continuation")
        vals[i]=v
    direct.append(vals)
controls=set(direct[0]) & set(direct[1])
need(len(controls)>=4 and all(direct[0][i]==direct[1][i] for i in controls),"independent controls disagree")
for i in sorted(set(direct[1])-set(direct[0])):
    print(7026,7595997,3,0,864,7318904,0,7595997,i,i+1,*direct[1][i],sep="	")
print(f"52 ordinal-wise equal normalized masks, {len(controls)} independent controls",file=sys.stderr)
