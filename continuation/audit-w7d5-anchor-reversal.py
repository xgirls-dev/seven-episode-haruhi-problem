from pathlib import Path
import random
def cl(s):
 i=s.index(0);return s[i:]+s[:i]
def rev(s):return s[:6][::-1]+s[6:]
def literal(s,w):
 m={cl(s)}
 for x in w:
  if x=='q':
   s=s[1:]+s[:1];assert cl(s) in m;continue
  if x=='A':s=tuple(s[i] for i in (2,3,4,5,1,0,6));assert cl(s) not in m;m.add(cl(s));continue
  if x=='B':s=tuple(s[i] for i in (2,3,4,5,1,6,0));assert cl(s) not in m;m.add(cl(s));continue
  for _ in range(int(x)):
   s=s[1:6]+s[:1]+s[6:];assert cl(s) not in m;m.add(cl(s))
 return s,m
rng=random.Random(53);sample=[]
for i,l in enumerate(Path("bank53-prefix.tsv").open()):
 if len(sample)<1200:sample.append(l.split()[-1])
 elif (j:=rng.randrange(i+1))<1200:sample[j]=l.split()[-1]
for w in sample:
 a=tuple(range(7));end,mask=literal(a,w)
 rend,rmask=literal(rev(end),w[::-1])
 assert rend==rev(a) and rmask=={cl(rev(c)) for c in mask}
print("literal reverse control",len(sample),"sampled words")
