"""Decide every feasible six-cycle completion of an archived path at slack 0 and 1."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
NODE_CAP = 200000
# (slack, score) -> (necessary rejections, empty exact covers)
EXPECTED = {
    (0, 24): (1638, 7179),
    (0, 29): (24, 13),
    (1, 30): (5413, 1002),
}


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def load_modules():
    sys.path.insert(0, str(ROOT / "continuation"))
    spec = spec_from_file_location("finish_attachments", ROOT / "continuation/finish-attachments.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def feasible(length, mask):
    classes = mask.bit_count()
    arcs = length - 6
    score = 6 * (classes - 1) - 5 * arcs
    missing = 720 - classes
    if missing < 0 or arcs > 858:
        return []
    found = []
    for count in range((missing + 4) // 5, (858 - arcs) // 6 + 1):
        slack = 5 * count - missing
        if 0 <= slack <= 4 and score - 6 * slack >= 24:
            found.append((count, slack, score, missing))
    return found


def classes_meet(mask, ordinary, need):
    """True when every missing class lies on an ordinary cycle with >= need missing classes."""
    missing = ((1 << 720) - 1) ^ mask
    reached = 0
    for bitmask in ordinary:
        available = bitmask & missing
        if available.bit_count() >= need:
            reached |= available
            if reached == missing:
                return True
    return reached == missing


def main():
    started = time.time()
    check_manifest()
    finish = load_modules()
    import scan_long_attachments
    euler = finish.load_euler()
    paths = scan_long_attachments.read_paths(scan_long_attachments.SOURCES, euler.classes)
    if len(paths) != 17589:
        raise SystemExit(f"Expected 17589 paths, found {len(paths)}")
    ordinary = [sum(1 << cls for cls in group) for word, group, _hubs in euler.rings if len(word) == 6]
    if len(ordinary) != 840:
        raise SystemExit(f"Expected 840 ordinary cycles, found {len(ordinary)}")
    seen = {key: [0, 0] for key in EXPECTED}
    higher_slack = 0
    for (length, mask, _hubs), word in paths.items():
        for count, slack, score, _missing in feasible(length, mask):
            key = (slack, score)
            if slack >= 2:
                higher_slack += 1
                continue
            if key not in seen:
                raise SystemExit(f"Unexpected feasible instance slack {slack} score {score}")
            if not classes_meet(mask, ordinary, 5 - slack):
                seen[key][0] += 1
                continue
            answer, _nodes, capped, method = finish.solve(euler, word, [], count, NODE_CAP)
            if capped or method != "exact cover" or answer is not None:
                raise SystemExit(f"Cover failed closed at slack {slack} score {score}: capped={capped}")
            seen[key][1] += 1
    if higher_slack:
        raise SystemExit(f"{higher_slack} instances have slack 2 or more")
    if {key: tuple(value) for key, value in seen.items()} != EXPECTED:
        raise SystemExit(f"Unexpected split {seen}")
    elapsed = time.time() - started
    print(
        "C016 holds. Slack 0 and 1 decided for every archived path; "
        f"no slack of 2 or more; {elapsed:.1f}s."
    )


if __name__ == "__main__":
    sys.exit(main())
