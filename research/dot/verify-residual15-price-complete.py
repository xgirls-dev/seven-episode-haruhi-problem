"""Exact replay of selected ring anchors with targeted complete port tiers."""
import json,os,sys,subprocess
from importlib import import_module
from functools import lru_cache
from pathlib import Path
import numpy as np
a=import_module('verify-residual15-cell-prices')
bb=import_module('verify-residual15-price-branch')

def diffuse(data,sweeps=150):
 names,nbs,eid,mats,ct,esc,tags,n=data
 unit=1<<20; price=np.zeros(n,dtype=np.int64)
 edges=[(p,q,nbs[p].index(q),nbs[q].index(p)) for p,q in sorted(eid)]
 F={p:ct[p]*unit for p in names}
 rec=[]

 # maintain pattern residuals F and update only the two incident cells.
 def minima(p,j,ix):
  sign=tags[p][j][1];base=esc[p]*unit+sum(int(np.min(price[v]*s)) for v,s in tags[p] if v is not ix)
  a0=base+price[ix]*sign
  if len(F[p]):
   np.minimum.at(a0,mats[p][:,j]-ix[0],F[p])
  return a0
 for i in range(sweeps):
  for p,q,j,k in edges:
   ix=tags[p][j][0]
   assert np.array_equal(ix,tags[q][k][0])
   l=minima(p,j,ix)
   # tags uses separate arrays with the same values
   r=minima(q,k,tags[q][k][0])
   delta=(r-l)//2
   if len(delta):delta-=delta[0]
   price[ix]+=delta
   F[p]+=delta[mats[p][:,j]-ix[0]]
   F[q]-=delta[mats[q][:,k]-ix[0]]
  v,_=a.exact_prices(data,price,unit);rec.append(v)

 return v,unit,price.tolist(),rec

def replay(d,r):
 assert d['symbols']==[0,6]
 case=(d['mask'],d['borrow'])
 key=(d['anchor'][0],len(d['anchor']))
 nodes0={('1345620',2):9,('1345620',4):7,('1345620',5):7,('2134560',2):15,('2134560',3):7,('2134560',5):9,('2134560',6):9}
 singleton = {
  '1235460': (('1235460', '2354610'), 127, {'12345': 3, '12354': 3, '13452': 3, '14253': 2, '14532': 3}),
  '1623450': (('1623450', '6234510'), 135, {'12354': 2, '13452': 3}),
  '1635420': (('1635420', '6354210'), 27, {'13452': 3}),
  '2135640': (('4213560', '2135640'), 123, {'12354': 2, '13452': 3}),
  '4153620': (('2415360', '4153620'), 31, {'12354': 2, '13452': 3}),
  '5123640': (('4512360', '5123640'), 45, {'12354': 2, '13452': 3}),
  '6152340': (('4615230', '6152340'), 27, {'12354': 2, '13452': 3}),
  '1653240': (('1653240', '6532410'), 7, {'12354': 3, '13452': 3, '14235': 2, '15324': 3}),
  '6123540': (('4612350', '6123540'), 127, {'12345': 3, '12354': 3, '13452': 3, '14253': 2, '14532': 3}),
  '6145320': (('2614530', '6145320'), 11, {'12354': 3, '13452': 3, '14253': 2, '14532': 3}),
 }
 if case[0]==8 and case[1] in singleton:
  literal,expected,tiers=singleton[case[1]]
  assert tuple(d['anchor'])==literal
 elif case==(8,'1536420'):
  expected={('1536420',2):93,('1536420',3):15,('1536420',4):13,
            ('2153640',2):61,('2153640',3):53,('2153640',4):47,('2153640',5):17,
            ('4215360',3):61,('4215360',4):51,('4215360',5):9,('4215360',6):15}[key]
  tiers={'12354':2,'13452':3}
  if key in {('1536420',3),('4215360',5)}:tiers['15342']=3
 elif case==(7,'1345620'):
  expected=nodes0[key]; tiers={'12354':2,'13452':3,'15342':3}
 else:
  assert case==(8,'1356240')
  expected,tiers={('1356240', 2): (19, {'12354': 2, '13452': 3, '13524': 3, '14235': 2}), ('1356240', 3): (3, {'12354': 2, '13452': 3, '13524': 3}), ('1356240', 4): (39, {}), ('2413560', 3): (19, {'12354': 2, '13452': 3, '13524': 3}), ('2413560', 4): (1, {'12354': 2, '13452': 3, '13524': 3}), ('2413560', 5): (3, {'12354': 2, '13452': 3, '13524': 3}), ('2413560', 6): (35, {}), ('4135620', 2): (15, {'12354': 2, '13452': 3, '13524': 3}), ('4135620', 3): (1, {'12354': 2, '13452': 3, '13524': 3}), ('4135620', 4): (3, {'12354': 2, '13452': 3, '13524': 3}), ('4135620', 5): (33, {})}[key]
 original=a.build(d,r);names,ns,eid,_,_,_,_,z=original
 lb,scale,prices,_=diffuse(original)
 check,minima=a.exact_prices(original,prices,scale)
 assert check==lb
 slack=(120-r[5])*scale-lb
 assert slack>=0
 ext={}
 for p,k in tiers.items():
  env=dict(os.environ,HARUHI_PORT_CELL=p,HARUHI_PORT_TIERS=str(k))
  path=Path(__file__).with_name('verify-residual15-tier-ports.js')
  q=json.loads(subprocess.check_output(['node',str(path),'-','3000000'],input=json.dumps(d)+'\n',text=True,env=env))
  assert q[1:5]==r[1:5] and len(q[7])==1 and q[7][0][0]==p
  ext[p]=q[7][0]
 color=set(map(str,d['symbols']))
 @lru_cache(None)
 def cell(w):
  x=''.join(t for t in w if t not in color);return min(x[i:]+x[:i] for i in range(len(x)))
 @lru_cache(None)
 def pair(w):
  x,y=map(cell,w.split(':'));return tuple(sorted((x,y)))
 before=after=0
 more_counts={}
 for row in r[7]:
  p,n,b,kind,_,_,first,more=row
  if p in ext:
   t=ext[p]
   assert t[:4]==row[:4] and t[6]==first and t[7][:len(more)]==more and len(more)<len(t[7])==tiers[p]
   first,more=t[6:8]
   more_counts[p]=len(more[-1])
  if kind!='atlas':continue
  ix={tuple(sorted((p,q))):i for i,q in enumerate(ns[p])}
  def allow(sig,k):
   vec=[[] for _ in ns[p]]
   for t in sig.split('|') if sig else []:vec[ix[pair(t)]].append(t)
   tot=k*scale
   for q,options in zip(ns[p],vec,strict=True):
    ee=eid[tuple(sorted((p,q)))];i=ee.get(tuple(options),ee[('wildcard',)])
    tot+=prices[i]*(1 if p<q else -1)
   return tot<=minima[p]+slack
  kept=[]
  for k,opts in enumerate([first]+more):
   yes=[s for s in opts if allow(s,k)];kept.append(yes);before+=len(opts);after+=len(yes)
  row[6],row[7]=kept[0],kept[1:]
 dt=a.build(d,r)
 ans=bb.run(dt,120-r[5],[0]*dt[-1],1<<20,int(sys.argv[3]),12000)
 assert ans['status']=='unsat' and ans['counts']['nodes']==expected,ans
 return {'anchor':d['anchor'],'additional_patterns':more_counts,'before':before,'after':after,'lower_units':lb,**ans}

if __name__=='__main__':
 d,r=(json.load(open(p)) for p in sys.argv[1:3])
 print(json.dumps(replay(d,r)))
