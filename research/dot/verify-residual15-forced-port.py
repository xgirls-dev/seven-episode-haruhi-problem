"""Prove one named physical seam mandatory by deleting it and replaying the local atlas."""
from pathlib import Path
import json,os,subprocess,sys
d=json.load(open(sys.argv[1]));p=sys.argv[2];seam=sys.argv[3].split(':')
r=d['rows']; assert len(seam)==2
assert [d['mask'],d['symbols'],d['borrow'],d['anchor']]==[2,[4,6],'6501234',['3650124','6501234']]
count=0
for row in r:
 if row[3][-1]!=seam[0]:continue
 e=[j for j in row[2] if r[j][3][0]!=seam[1]]
 count+=len(row[2])-len(e);row[2]=e
assert count>0
solver=Path(__file__).with_name('verify-residual15-tier-ports.js')
env=dict(os.environ,HARUHI_PORT_CELL=p,HARUHI_PORT_TIERS='0')
ret=json.loads(subprocess.check_output(['node',str(solver),'-','7000000'],input=json.dumps(d)+'\n',text=True,env=env))
v=ret[7]
assert len(v)==1 and v[0][0]==p and v[0][3]=='infeasible' and v[0][2]==v[0][1]+1, v
print(json.dumps({'deleted_seam':':'.join(seam),'deleted_row_arcs':count,'local_replay':v[0]}))
