from pathlib import Path
from collections import defaultdict
from itertools import permutations
import subprocess,sys,time,random
here=Path(__file__).resolve().parent
perms=list(map(''.join,permutations('123456')))
canon=lambda z:min(z[i:]+z[:i] for i in range(len(z)))
neck=[s for s in map(''.join,permutations('1234567')) if s[0]=='1']
rank={p:i for i,p in enumerate(neck)}
classes={ (z+z)[i:i+6]:k for k,z in enumerate(neck) for i in range(7)}
rings=[]
for name in ['cycles-6.txt','cycles-12-12.txt']:
 for line in (here/name).read_text().splitlines():
  z,*nums=line.split();suffix=z+z[:5];states=frozenset(suffix[i:i+6] for i in range(len(z)))
  good=frozenset(classes[s] for s in states if s in classes)
  assert good==frozenset(map(int,nums))
  rings.append((z,good,frozenset(states-classes.keys())))
byMissing=[[] for _ in neck]
for i,(w,g,hubs) in enumerate(rings):
 if len(w)==6:
  for u in g:byMissing[u].append(i)
def euler(openword, selected):
 adj=defaultdict(list)
 for p in map(''.join,permutations('1234567')):adj[p[:6]].append(p[1:])
 for i in range(len(openword)-6):adj[openword[i:i+6]].append(openword[i+1:i+7])
 for e in selected:
  w=rings[e][0];ext=w+w[:6]
  for j in range(len(w)):adj[ext[j:j+6]].append(ext[j+1:j+7])
 stack=[openword[:6]];path=[]
 while stack:
  z=stack[-1]
  if adj[z]:stack.append(adj[z].pop())
  else:path.append(stack.pop())
 if any(adj.values()):return None
 path.reverse()
 w=path[0]+''.join(s[-1]for s in path[1:])
 if len({w[i:i+7] for i in range(len(w)-6) if len(set(w[i:i+7]))==7})!=5040:raise Exception('bad coverage')
 return w
def spelling(roots):
 w=perms[roots[0]]
 for a in roots[1:]:
  p=perms[a];d=next(j for j in range(7) if w.endswith(p[:6-j]));w+=p[6-d:]
 return w
def attempt(w, cap, report):
 states=[w[i:i+6]for i in range(len(w)-5)];roots={classes[s]for s in states if s in classes}
 m=len(roots);hubs=frozenset(states)-classes.keys();L=len(w)
 units=(864-L)//6
 if units<0 or m+5*units+3<720:return (0,0,0,0)
 optional=[];u=units;eligible=[]
 for i,(rw,g,rep) in enumerate(rings):
  if len(rw)==6:eligible.append(i);continue
  t=len(rw)//6
  if m+len(g-roots)+5*(u-t)<720:continue
  if not rep&hubs and not roots&g:continue
  optional.append(i)
 count=0;nodes=0;touched=0;maxdepth=6
 prev={}
 def go(sets,best,required,remaining,chosen,maximum):
  nonlocal nodes,touched
  nodes+=1
  if nodes>cap:return False
  if not required:
   touched+=1
   z=euler(w,chosen)
   if z and len(z)<=5904:
    (here/'euler-witness.txt').write_text(z+'\n');print('WIN',len(z),flush=True);return True
   return False
  u,opts=min(((p,[e for e in byMissing[p] if len(rings[e][1]&sets)<=1]) for p in required), key=lambda x:len(x[1]))
  for e in opts:
   s=rings[e][1]
   if len(s&sets)>1:continue
   ns=sets|s;nr=required-s
   if len(nr)>5*(remaining-1)+maximum:continue
   if remaining<=0:continue
   if go(ns,best,nr,remaining-1,chosen+[e],maximum):return True
  return False
 for e in optional:
  _,S,h=rings[e];N=roots|S;needed=720-len(N);rem=u-2
  if needed!=5*rem:continue
  # exact cover of omitted classes by oriented six-cycles; each selected
  # directed cycle brings five of its six classes. Host class may itself
  # be provided by another cycle, so it is chosen independently below.
  holes=set(range(720))-N
  options=[]
  for a in eligible:
   g=rings[a][1];inside=g&N
   if len(inside)>1:continue
   for host in (inside or g):
    options.append((a,host,g-{host}))
  mby=defaultdict(list)
  for k,(ei,host,mask) in enumerate(options):
   for p in mask:mby[p].append(k)
  count+=1
  def dlx(left,taken):
   nonlocal nodes,touched
   nodes+=1
   if nodes>cap:return False
   if not left:
    touched+=1
    z=euler(w,[e]+taken)
    if z and len(z)<=5904:
     (here/'euler-witness.txt').write_text(z+'\n');print('WIN',len(z),flush=True);return True
    return False
   best=None
   for p in left:
    rr=[k for k in mby[p] if options[k][2]<=left]
    if not rr:return False
    if best is None or len(rr)<len(best):best=rr
   for k in best:
    ei,host,mask=options[k]
    if dlx(left-mask,taken+[ei]):return True
   return False
  if dlx(holes,[]):return len(optional),count,nodes,touched
  if nodes>cap:break
 return len(optional),count,nodes,touched
def main():
 rng=random.Random(8145);routes=[]
 for fname in sys.argv[1:]:
  for line in Path(fname).read_text().splitlines():
   routes.append(tuple(map(int,line.split())))
 roots=list(set(routes));rng.shuffle(roots);out=[0]*4
 for j,r in enumerate(roots):
  w=spelling(r)
  d=attempt(w,50000,False);out=[x+y for x,y in zip(out,d)]
  if j%100==0:print(j,out,flush=True)
  if (here/'euler-witness.txt').exists():break
 print(len(roots),out,flush=True)
if __name__=='__main__':main()
