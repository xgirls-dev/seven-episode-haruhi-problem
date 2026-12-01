#!/usr/bin/env python3
"""Replay relaxed order edits and certify all surviving patterns independently."""
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,os,subprocess,sys,tempfile
s=spec_from_file_location("pair",Path(__file__).with_name("audit-visit-pair-conflicts.py"))
a=module_from_spec(s);s.loader.exec_module(a)
PIN="05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718"
def totals(log):
    rows=[x.split() for x in log.splitlines() if x.startswith("ORDER ")]
    assert len(rows)==98
    t=[0]*4;lo=[16000]*4;permit=[0]*4;audit=0
    for i,x in enumerate(rows,1):
        assert len(x)==17 and Path(x[1]).stem.endswith(f"{i:03}") and int(x[3])==5905
        audit+=int(x[4])
        for k in range(4):
            n,b,v=map(int,x[5+3*k:8+3*k])
            t[k]+=n;lo[k]=min(lo[k],b);permit[k]+=v
    p=[x.split() for x in log.splitlines() if x.startswith("PATTERN ")]
    assert len(p)==sum(permit)
    bank={}
    for x in p:
        assert int(x[-2])==5904
        y=Path(x[-1]).read_bytes();bank[sha256(y).hexdigest()]=y
    return {"tested":t,"min_relaxed":lo,"relaxed_survivors":permit,"audit":audit,"unique":len(bank)},bank
def check(m,bank):
    assert set(m["conflicts"])==set(bank)
    h=Counter()
    for key,z in bank.items():
        q=z.decode("ascii").splitlines()
        counts=Counter(q)
        assert len(counts)==720 and set(counts.values())<={1,2}
        one={c for c,n in counts.items() if n==1}
        p,r=a.relaxed(q,one)
        assert 5047-len(q)+min(p[-1])==5904
        x,y,b=m["conflicts"][key]
        b1=a.pair_bound(q,one,p,r,x,y)
        assert b1==b and b1>=5905
        h[b]+=1
    return h
def main():
    if len(sys.argv)!=4:
        raise SystemExit("usage: replay-visit-order-edits.py CATALOGUE ENGINE CENSUS")
    src,engine,cert=map(Path,sys.argv[1:])
    z=src.read_bytes();assert sha256(z).hexdigest()==PIN
    words=z.decode("ascii").splitlines();assert len(words)==len(set(words))==98
    m=json.loads(cert.read_text());assert m["catalogue_sha256"]==PIN
    with tempfile.TemporaryDirectory()as t:
        d=Path(t);paths=[]
        for i,w in enumerate(words,1):
            assert len(w)==5905 and len({w[i:i+7] for i in range(len(w)-6) if len(set(w[i:i+7]))==7})==5040
            f=d/f"7-5905-{i:03}.txt";f.write_text(w+"\n");paths.append(str(f))
        proc=subprocess.run([str(engine.resolve()),"5904","150",str(d/"patterns"),*paths],
            env={**os.environ,"HARUHI_ORDER_CONTROLS":"1"},check=True,capture_output=True,text=True)
        t,patterns=totals(proc.stdout)
        assert t==m["totals"],(t,m["totals"])
        h=check(m,patterns)
    print(json.dumps({"scope":t,"single_split_bounds":dict(h)},sort_keys=True))
if __name__=="__main__":main()
