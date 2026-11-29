"""Replay the exact suffix-mask separation, modulo simultaneous relabeling."""
from pathlib import Path
import sys

from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location(
    "residual15", Path(__file__).with_name("complete-residual15.py")
)
r = module_from_spec(spec)
spec.loader.exec_module(r)
old = r.old


def audit(dear):
    rank = {p: i for i, p in enumerate(sorted(r.CLASSES))}

    def encode(entries, rename=old.CANON):
        result = 0
        for p in entries:
            result |= 1 << rank[old.cls(tuple(rename[x] for x in p))]
        assert result.bit_count() == len(entries)
        return result

    index = {}
    by_size = {}
    for i, (_, entries) in enumerate(dear):
        for rename in r.P:
            code = encode(entries, rename)
            assert code not in index, (i, rename, index.get(code))
            index[code] = (i, rename)
            by_size.setdefault(len(entries), []).append(code)
    assert len(index) == 30240
    assert {k: len(v) for k, v in by_size.items()} == {
        46: 10080, 51: 15120, 52: 5040
    }

    expected = {46: 6, 52: 16}
    for cost, entries in dear:
        size = len(entries)
        if 6 * cost - size != 14:
            continue
        base = encode(entries)
        distance = min(
            (other & ~base).bit_count()
            for other in by_size[size] if other != base
        )
        assert distance == expected[size], (size, distance)
        print("weight-14 suffix:", size, "classes; min one-sided difference", distance)
    print(len(index), "distinct labeled suffix masks")


if __name__ == "__main__":
    audit(r.catalogue(sys.argv[1], "--dear-entries"))
