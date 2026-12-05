"""Optimizer-free replay for first-interior (4,42) phase exclusions."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PRE = 'residual17-w102-315-interior-4-42'
PINS = {
    'pilot.json': '00c705e73f62e82a3c9fab67bbf9cf8101c84c37f02f9d1feef537a7bf151fc9',
    'reach.json': 'e3ac2a2e311e1dcd99ed6550003711c9c44c54058b6dd027e68816e1d435749b',
}
FIELDS = {'key', 'R', 'W', 'scale', 's', 't', 'method'}

def require(ok, why):
    if not ok:
        raise ValueError(why)

def read(path):
    if path.suffix == '.gz':
        with gzip.open(path,'rb') as archive:
            return json.load(archive)
    return json.loads(path.read_bytes())

def keyed(seq):
    rows = {r['key']: r for r in seq}
    require(len(rows) == len(seq), 'duplicate keys')
    return rows

def check(reach, data, dot, work, complete):
    root = dot / f'{PRE}-conditioned.cjs'
    restore = dot / 'residual17-w102-315-interior-6-40-restore.cjs'
    opened = keyed(reach['open'])
    closed = keyed(reach['closed'])
    require(len(opened)==1469 and len(closed)==4281 and not opened.keys() & closed.keys()
            and all(x['count']==128 for x in list(opened.values())+list(closed.values())), 'geometry census')
    require(type(data) is dict and data.keys() == {'single','paired','conditioned'}, 'proof lanes')
    singles, pairs = map(keyed,(data['single'],data['paired']))
    conditions = keyed(data['conditioned'])
    covered = set(singles) | set(pairs) | set(conditions)
    require(len(covered)==len(singles)+len(pairs)+len(conditions), 'proof lanes overlap')
    require(covered <= opened.keys(), 'certificate for unknown parent')
    require(not complete or covered == opened.keys(), 'missing required exterior proof')

    def put(n, x):
        (work/n).write_text(json.dumps(x,separators=(',',':')))
    def get(n):
        return read(work/n)
    def run(path,*args):
        out = subprocess.run(['node',str(path),*args],cwd=work,capture_output=True,
                             text=True,timeout=180)
        require(out.returncode==0, f'{path.name}: {out.stderr[-1500:]}')

    margins=[]
    def lane(program, flow, replay, scope, certs, R, width):
        require(scope.keys()==certs.keys(), 'missing or extraneous required root proof')
        keys=sorted(scope)
        for i in range(0,len(keys),width):
            batch=keys[i:i+width]
            compact=[certs[k] for k in batch]
            require(all(row.keys()==FIELDS and row['R']==R and row['method']=='dual'
                        for row in compact), 'compact certificate schema')
            put('input.json',[scope[k] for k in batch])
            put('compact.json',compact)
            run(program,flow,'input.json')
            run(restore,'flow.json','compact.json','restored.json')
            run(program,replay,'input.json','restored.json','checked.json')
            out=get('checked.json')
            require(not out['weak'] and not out['todo'] and keyed(out['c']).keys()==set(batch),
                    'replay did not certify every input key')
            for r in out['c']:
                e=r['exact']
                require(type(e['value']) is int and type(e['threshold']) is int
                        and e['threshold']==r['scale']*R and e['value']>e['threshold']
                        and e['rows']>0 and e['seams']>0, 'non-strict or inconsistent replay')
                margins.append(e['value']-e['threshold'])

    def states(src):
        return {k:opened[k] for k in src}
    lane(HERE/'single.cjs','flow','replay',states(singles),singles,74,12)
    lane(HERE/'direct-pair.cjs','pairflow','pairreplay',states(pairs),pairs,37,4)

    cs, cp, ss, sp = {}, {}, {}, {}
    for key, parent in sorted(conditions.items()):
        require(parent.keys()=={'key','single','paired'}, 'conditioned parent schema')
        state=opened[key]
        for _ in range(2):
            put('input.json',[state])
            run(root,'prefix','input.json')
            first, children=get('parents.json'),get('children.json')
            require(len(first)==1 and first[0]['key']==state['key']
                    and not first[0].get('defer'), 'forced-prefix scope')
            live=[x for x in first[0]['cases'] if x.get('child')]
            require(len(live)==len(children)==1 and len(live[0]['path'])==1
                    and live[0]['child']==children[0]['key']
                    and state['R']-1==children[0]['R'], 'non-forced successor')
            state=children[0]
        require(state['R']==72,'conditioned row budget')
        put('input.json',[state])
        run(root,'pickroot','input.json')
        part=get('root-partition.json')
        require(len(part['out'])==1 and part['out'][0]['key']==state['key'], 'root scope')
        branch=part['out'][0]['branches']
        require(sorted([b['root'] for b in branch])==sorted(state['rootList']), 'incomplete root partition')
        generated=keyed(part['states'])
        require(generated.keys()=={b['key'] for b in branch if b.get('key')}, 'root states')
        t1,t2=keyed(parent['single']),keyed(parent['paired'])
        require(not t1.keys() & t2.keys() and generated.keys()==t1.keys()|t2.keys(),
                'missing or extraneous required root proof')
        require(not generated.keys() & (ss.keys()|sp.keys()),'conditioned children overlap')
        for t, c, s in ((t1,cs,ss),(t2,cp,sp)):
            c.update(t)
            s.update({k:generated[k] for k in t})
    lane(root,'flow','replay',ss,cs,72,12)
    lane(dot/f'{PRE}-pair.cjs','pairflow','pairreplay',sp,cp,36,4)
    result={'reach':len(closed),'single':len(singles),'paired':len(pairs),'conditioned':len(conditions),
            'conditionedLeaves':len(cs)+len(cp),'orbits':len(covered)+len(closed),
            'exteriorPlacements':128*(len(covered)+len(closed)),'minMargin':min(margins,default=None)}
    print(json.dumps(result))
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('proof',type=Path,nargs='?',default=HERE/'proof.json.gz')
    parser.add_argument('--dot',type=Path,default=HERE.parents[1]/'research'/'dot')
    parser.add_argument('--sample',action='store_true',help='test a partial proof without claiming full closure')
    args=parser.parse_args()
    dot=args.dot.resolve()
    data=read(args.proof)
    with tempfile.TemporaryDirectory(prefix='haruhi-4-42-') as tmp:
        work=Path(tmp)
        for script, arg in (
            ('residual17-w102-315-interior-6-40-collect.cjs',
             [str(dot/'residual17-w102-nine-link-315-even-2-42-capD.txt'),'4','42','15000000']),
            (f'{PRE}-reach.cjs',['pilot.json']),
        ):
            subprocess.run(['node',str(dot/script),*arg],cwd=work,stdout=subprocess.DEVNULL,
                           timeout=180,check=True)
        for n, h in PINS.items():
            require(hashlib.sha256((work/n).read_bytes()).hexdigest()==h,f'geometry digest: {n}')
        check(read(work/'reach.json'),data,dot,work,not args.sample)

if __name__=='__main__':
    main()
