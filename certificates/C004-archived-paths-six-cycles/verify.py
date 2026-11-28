"""Re-derive the archived paths and re-solve every slack-0 six-cycle completion."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
NODE_CAP = 200000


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


def feasible_slots(length, mask):
    classes = mask.bit_count()
    arcs = length - 6
    score = 6 * (classes - 1) - 5 * arcs
    missing = 720 - classes
    if missing < 0 or arcs > 858:
        return []
    least = (missing + 4) // 5
    most = (858 - arcs) // 6
    slots = []
    for count in range(least, most + 1):
        slack = 5 * count - missing
        if 0 <= slack <= 4 and score - 6 * slack >= 24:
            slots.append(count)
    return slots


def five_class_test(mask, ordinary):
    missing = ((1 << 720) - 1) ^ mask
    reached = 0
    for bitmask in ordinary:
        if (bitmask & missing).bit_count() >= 5:
            reached |= bitmask & missing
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
    ordinary = [sum(1 << cls for cls in group) for _word, group, _hubs in euler.rings if len(_word) == 6]
    if len(ordinary) != 840:
        raise SystemExit(f"Expected 840 ordinary cycles, found {len(ordinary)}")
    covers = rejections = unchecked = 0
    for (length, mask, _hubs), word in paths.items():
        slots = feasible_slots(length, mask)
        if not slots:
            continue
        missing = 720 - mask.bit_count()
        passes = five_class_test(mask, ordinary)
        for count in slots:
            slack = 5 * count - missing
            if not passes:
                if slack == 0:
                    rejections += 1
                else:
                    unchecked += 1
                continue
            answer, _nodes, capped, method = finish.solve(euler, word, [], count, NODE_CAP)
            if capped or method != "exact cover" or answer is not None:
                raise SystemExit("A slack-feasible path produced a word or hit the cap")
            covers += 1
    if covers != 7193 or rejections != 1662 or unchecked != 6414:
        raise SystemExit(
            f"Unexpected split: covers {covers}, rejections {rejections}, unchecked {unchecked}"
        )
    elapsed = time.time() - started
    print(
        f"C004 holds. {covers} empty covers, {rejections} slack-0 rejections, "
        f"{unchecked} slack-1 paths left unchecked, {elapsed:.1f}s."
    )


if __name__ == "__main__":
    sys.exit(main())
