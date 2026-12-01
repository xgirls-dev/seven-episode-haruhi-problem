#!/usr/bin/env python3
"""Replay capped flexible regrouping with every outside phase relaxed."""
from collections import Counter
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from pathlib import Path
import json,math,os,subprocess,sys,tempfile

p=spec_from_file_location("audit",Path(__file__).with_name("audit-relaxed-insertion-regroup.py"))
a=module_from_spec(p);p.loader.exec_module(a)
PIN="05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718"
def summarize(s,width,mode,brute=False):
    ss=s.splitlines()
    assert [r for r in ss if r.startswith("ROUTES ")]==[f"ROUTES {width} {mode} 0 {width*(width-1)*49}"]
    if brute:
        assert [r for r in ss if r.startswith("ROUTE_CONTROL ")]==[f"ROUTE_CONTROL {width} {math.factorial(width)*7**width}"]
    rows=[r.split() for r in ss if r.startswith('SCAN ')]
    assert len(rows)==98 and not any(r.startswith('RELAX_CASE ') for r in ss)
    tally=Counter()
    for i,r in enumerate(rows,1):
        assert r[:3]==['SCAN',str(width),mode] and Path(r[3]).stem.endswith(f"{i:03}")
        n,b,g,seams,cheap,pairs,afford,win,ties,strict=map(int,r[4:])
        assert n>=720 and b==5905 and afford==ties==strict==0 and win==-1
        tally.update({'groups':g,'positions':seams,'after_lower_bound':cheap,'endpoint_pairs':pairs})
    return dict(tally)
def main():
    if len(sys.argv) not in (4,6):
        raise SystemExit("usage: replay-relaxed-insertion-regroup.py CATALOGUE BINARY CENSUS [MODE WIDTH]")
    tape,engine,cert=map(Path,sys.argv[1:4]);b=tape.read_bytes()
    assert sha256(b).hexdigest()==PIN
    rows=b.decode("ascii").splitlines();assert len(rows)==98
    for w in rows:assert len(w)==5905 and len({w[i:i+7] for i in range(len(w)-6) if len(set(w[i:i+7]))==7})==5040
    m=json.loads(cert.read_text());assert m["catalogue_sha256"]==PIN
    jobs=[sys.argv[4:]] if len(sys.argv)==6 else product(("fragment","complete"),range(2,7))
    env={k:v for k,v in os.environ.items() if not k.startswith("HARUHI_FLEX_")}
    env["HARUHI_FLEX_VERIFY_ROUTES"]="1"
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        w=[]
        for k,entry in enumerate(rows,1):
            f=root/f"7-5905-{k:03}.txt";f.write_text(entry+"\n");w.append(str(f))
        for mode,k in jobs:
            k=int(k);name=f"{mode}-{k}"
            def call(seeds,keep,cap,tag):
                return subprocess.run([str(engine.resolve()),str(keep),str(k),str(cap),mode,str(root/tag),*seeds],
                       env=env,check=True,text=True,capture_output=True).stdout
            out=call(w[:1],8,5910,name+"-controls")
            observed=0
            for l in out.splitlines():
                if not l.startswith("RELAX_CASE "):continue
                _,f,line,o,pos,b,*r=l.split();assert f==w[0]
                assert a.score(rows[0],int(line),int(o),int(pos),list(map(int,r)))==int(b)
                observed+=1
            assert observed==8
            got=summarize(call(w,100,5904,name),k,mode,True)
            assert got==m["scopes"][name]
            print(name,json.dumps(got,sort_keys=True),flush=True)
if __name__=="__main__":main()
