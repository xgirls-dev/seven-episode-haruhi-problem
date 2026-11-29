"""Boundary replay for omitted dear parts at cost 137, W=87 or 88."""
from collections import Counter
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import sys

spec=spec_from_file_location('r15',Path(__file__).with_name('complete-residual15.py'))
r=module_from_spec(spec)
spec.loader.exec_module(r)
old=r.old

def allow_kernel_suffix(kernel_last_entry, ep):
    """The caller supplies the final retained kernel block and a labeled chain."""
    return (old.cls(kernel_last_entry) not in set(map(old.cls,ep))
            and old.ew(old.inv(kernel_last_entry),ep[0])==5)

def check_zero_excess(roots,kernel_last_entry,value,weight,whole,dear):
    """W=87 or 88, zero retained excess; exact incoming seam, relaxed forest."""
    if kernel_last_entry not in roots:
        raise ValueError('kernel terminal entry must be an actual retained block')
    if value not in (38,39):
        return r.check_cost137(roots,value,weight,0,whole,dear)
    if weight not in (87,88):raise ValueError('outside proved retained range')
    if any(tuple(sorted(e))!=old.CANON for e in roots):raise ValueError('invalid entry')
    present=frozenset(map(old.cls,roots))
    if len(present)!=len(roots):raise ValueError('duplicate retained class')
    if len(present)!=6*value+5*weight:return None
    missing=r.CLASSES-present; budget=137-value-weight
    residual=102-weight; loss=value-35
    ordinary=tuple((c,es) for c,es in whole if c==1)
    for c,es in dear:
        if residual-(6*c-len(es)) not in (0,1) or 5*c-len(es)!=loss:continue
        for _,ep,mask in r.placements(missing,es):
            if not allow_kernel_suffix(kernel_last_entry,ep):continue
            f=r.forest((*roots,*ep),missing-mask,budget-c,ordinary)
            if f is not None:return ep,f
    return None

def audit(whole,dear):
    expect=[(46,87,107,"54"),(52,87,87,"40"),(46,107,87,"34"),
            (51,103,87,"35"),(51,87,103,"54"),(51,103,103,"54")]
    rows=[]
    fixtures=Counter()
    for c,ep in dear:
        u,v=ep[0],old.inv(ep[-1]); mask=frozenset(map(old.cls,ep))
        assert u[:2]!=v[-2:]
        # Exact entire search over physical slots, ignoring class collision.
        assert not any((old.ew(p,u),old.ew(v,old.rot(p))) in ((2,4),(3,3),(4,2))
                       for p in r.P)
        pre=[p for p in r.P if allow_kernel_suffix(p,ep)]
        nxt=[p for p in r.P if old.cls(p) not in mask and old.ew(v,p)==5]
        rows.append((len(ep),len(pre),len(nxt),''.join(map(str,v[-2:]))))
        # Full missing mask, synthetic retained geometry; verify both outcomes.
        W=102-(6*c-len(ep)); V=35+5*c-len(ep)
        p=pre[0]
        # Vary the phase of the same class while leaving all owned classes fixed.
        bad=next(q for q in r.phases(old.cls(p)) if old.ew(old.inv(q),u)!=5)
        # The join predicate already accepts p and rejects bad for the labeled chain.
        assert not allow_kernel_suffix(bad,ep)
        outside=tuple(sorted(r.CLASSES-mask-{old.cls(p)}))
        assert check_zero_excess((p,*outside),p,V,W,whole,dear) is not None
        # The entry ending in the first symbol of all possible incoming seams
        # need not be unique across template relabelings. Find a class that
        # cannot precede any relabeling covering the same missing mask.
        exact=[other for k,es in dear if k==c and len(es)==len(ep)
               for _,other,m in r.placements(mask,es) if m==mask]
        q=next(q for q in outside if all(not allow_kernel_suffix(q,e) for e in exact))
        assert r.check_cost137((p,*outside),V,W,0,whole,dear) is not None
        assert check_zero_excess((p,*outside),q,V,W,whole,dear) is None
        fixtures['positive']+=1
        fixtures['wrong-boundary']+=1
    assert rows==expect,rows
    print('owned, allowed predecessor phases, allowed successor phases, exit suffix')
    for row in rows:print(*row)
    print(dict(fixtures))

if __name__=='__main__':
    exe=sys.argv[1]
    audit(r.catalogue(exe,'--entries'),r.catalogue(exe,'--dear-entries'))
