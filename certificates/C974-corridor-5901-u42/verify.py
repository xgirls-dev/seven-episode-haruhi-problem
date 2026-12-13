"""Replay the computer-assisted R=855, U=41, E=11 exclusion."""
from hashlib import sha256
from pathlib import Path
import argparse
import os
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "research" / "dot"
GAPS = (1334400,1369888,2169840,2197928,2230438,2689031,2704358,
        2723037,2763435,2879278,2894330,2921597,2924564)
HEADER = b"R U K paths marked T4 repeating supported distinct"
BANKS = {
 5: (3046, "694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad"),
 6: (10144, "73397bc54fccfdbe87cfcd47caad5a8c66be089a7b49efed5cd748b8a1a31bb5"),
 9: (375080, "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e"),
 10: (1180617, "2c3b13d73d4645cb7587afa4e7bf028c276cd1e5c3560d19ef009020939fd6c9"),
 11: (3641065, "c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1"),
}

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def digest(b):
    return sha256(b).hexdigest()

def census(work, name, *args):
    return run([work/name, *map(str,args)], cwd=work, check=True,
               capture_output=True).stdout

def verify(work, smoke):
    for entry in ("SHA256SUMS", "SOURCE-SHA256SUMS"):
        for line in (HERE/entry).read_text().splitlines():
            h, file = line.split()
            d = HERE if entry == "SHA256SUMS" else SRC
            require(digest((d/file).read_bytes()) == h, f"changed source {file}")
    manifest = {}
    at = 0
    gaps = []
    for line in (HERE/"t3-checkpoints.tsv").read_text().splitlines()[1:]:
        lo, hi, h = line.split()
        lo, hi = map(int,(lo,hi))
        require(lo < hi and at <= lo, "overlapping or invalid shard")
        gaps.extend(range(at,lo))
        manifest[(lo,hi)] = h
        at = hi
    require(at == 3641065 and tuple(gaps) == GAPS, "coverage ledger")

    def build(source, name):
        run([os.getenv("CXX","g++"), "-O3", "-std=c++20", "-pthread",
             "-I", SRC, source, "-o", work/name], check=True)

    build(SRC/"corridor-blocks.cpp","blocks")
    for name in ("t3", "one-t4", "rank", "cycles", "exception-path", "exception-match"):
        build(HERE/(name+".cpp"),name)
    for e,(n,h) in BANKS.items():
        if smoke and e not in (5,9,11):
            continue
        bank=work/f"bank{e}.tsv"
        census(work,"blocks",e,bank)
        b=bank.read_bytes()
        require(b.count(b"\n")==n and digest(b)==h,f"bad bank {e}")
    zeros=sorted(int(x.split()[0]) for x in (work/"bank5.tsv").read_text().splitlines()
                 if x.split()[1]=="0")
    require(zeros==[0,2,4],"zero-excess controls")
    masks=work/"control.masks"
    c=census(work,"t3","bank9.tsv",856,9,9,masks,297500,298000,"t3-scalar")
    require(c.splitlines()==[b"left 1194223 right 642739",HEADER,
            b"856 34 0 2 0 0 0 0 0",b"856 34 1 2 0 0 0 0 0"] and not masks.stat().st_size,
            "nonzero path control")
    for lo, hi in [(0,5000),(3639565,3641065)]:
        c=census(work,"t3","bank11.tsv",855,11,11,masks,lo,hi,"t3-scalar")
        require(digest(c)==manifest[(lo,hi)] and not masks.stat().st_size, "bulk control")
    c=census(work,"exception-path","bank5.tsv",41,5,2,10,masks)
    require(len(c.splitlines())==2 and not masks.stat().st_size,"O/q complement")
    if smoke:
        print("Bank, path, interval and O/q controls passed.")
        return

    m=work/"one-t4.masks"
    c=census(work,"one-t4","bank6.tsv",855,11,11,m)
    require(c.splitlines()==[b"left 192330270 right 1383469",HEADER]
            and not m.stat().st_size,"one T4 census")
    c=census(work,"rank","bank5.tsv",855,5,5,m,0,3046,"t3-scalar")
    require(len(c.splitlines())==2 and not m.stat().st_size,"extra rank census")
    cycle=census(work,"cycles","bank10.tsv",855,855)
    require(digest(cycle)=="d53433c2953df2a978b12cff3a106fc1d00b5019fee89621dac8caf0e78afef1",
            "cycle census")
    (work/"cycles-e11.tsv").write_bytes(cycle)
    ab=set()
    for line in (work/"bank10.tsv").read_text().splitlines():
        d,e,q,r,c,_=line.split()
        d,e,q,r,c=map(int,(d,e,q,r,c))
        if c and 5<=e<=10:
            ab.add((41-d,10-e,q,30+11*d-6*e+5*q+35*r))
    require(len(ab)==7,"A/B profiles")
    for k in sorted(ab):
        c=census(work,"exception-path","bank5.tsv",*k,m)
        require(len(c.splitlines())==2 and not m.stat().st_size,"A/B complement")
    from collections import Counter
    groups=Counter()
    for line in cycle.splitlines():
        f,e,d,z,h,*_=line.split()
        if f==b"2":
            groups[(41-int(d),5-int(e),int(h),int(z))]+=1
    rows=[]
    for key,n in sorted(groups.items()):
        d=work/("exception-t3-"+"-".join(map(str,key))+".done")
        d.mkdir()
        c=census(work,"exception-path","bank5.tsv",*key,d/"masks")
        m=(d/"masks").read_bytes()
        lines=c.splitlines()
        require(len(lines)>=2 and lines[1]==b"path-deficit K budget-paths distinct-masks",
                "path profile format")
        counts=[tuple(map(int,row.split())) for row in lines[2:]]
        require(sum(v[3] for v in counts)==len(m.splitlines()),"path mask count")
        rows.append((*key,n,sum(v[2] for v in counts),len(m.splitlines()),digest(c),digest(m)))
    summary=("".join("\t".join(map(str,x))+"\n" for x in rows)).encode()
    require(len(rows)==330 and sum(x[5] for x in rows)==60 and sum(x[6] for x in rows)==50
            and digest(summary)=="4b2d052be36deb7e9e01f7f4aa3216c7fff657cee6f07069c4d13224e9a432bd",
            "profile census")
    c=census(work,"exception-match","cycles-e11.tsv",".")
    require(digest(c)=="f0ee7fc3a418ce7e6af7917b6bad28da33c8eb60644e6b11fa73d2d09ba35812",
            "T3 exceptional pair census")

    print("Checking all disjoint T3 anchors without partition restrictions.",flush=True)
    m=work/"t3.masks"
    r=census(work,"t3","bank11.tsv",855,11,11,m,0,3641065,"t3-scalar")
    require(r.splitlines()[1:]==[HEADER,b"855 41 0 2 0 0 0 0 0"]
            and not m.stat().st_size,"disjoint T3 census")
    print("U=41 excluded at 5,901 plays.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--smoke",action="store_true")
    with TemporaryDirectory(prefix="haruhi-u42-") as tmp:
        verify(Path(tmp),p.parse_args().smoke)
