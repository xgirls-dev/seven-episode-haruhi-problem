"""Recompute the class budget for record-path subpaths and bridges of length 1..6."""

from hashlib import sha256
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def load_euler():
    sys.path.insert(0, str(ROOT / "continuation"))
    from scan_long_attachments import load_euler as load
    return load()


def main():
    started = time.time()
    check_manifest()
    euler = load_euler()
    raw = [line.strip() for line in (HERE / "paths.txt").read_text().splitlines() if line.strip()]
    if len(raw) != 98:
        raise SystemExit(f"Expected 98 paths, found {len(raw)}")
    words = list(dict.fromkeys(raw))
    if len(words) != 34:
        raise SystemExit(f"Expected 34 distinct paths, found {len(words)}")
    bridge_best = sub_best = 0
    bridges = subpaths = 0
    for word in words:
        verts = [word[i:i + 6] for i in range(len(word) - 5)]
        n = len(verts)
        if len(set(verts)) != n:
            raise SystemExit("Record path is not simple")
        classes = []
        for vertex in verts:
            cls = euler.classes.get(vertex)
            classes.append(cls)
        prefix = [0]
        for cls in classes:
            prefix.append(prefix[-1] | (0 if cls is None else 1 << cls))
        suffix = [0] * (n + 1)
        for index in range(n - 1, -1, -1):
            cls = classes[index]
            suffix[index] = suffix[index + 1] | (0 if cls is None else 1 << cls)
        position = {vertex: index for index, vertex in enumerate(verts)}
        for left in range(n):
            if classes[left] is None:
                continue
            running = 0
            for right in range(left, n):
                if classes[right] is not None:
                    running |= 1 << classes[right]
                else:
                    continue
                arcs = right - left
                budget = running.bit_count() + 5 * ((858 - arcs) // 6)
                subpaths += 1
                if budget > sub_best:
                    sub_best = budget
                if budget >= 720:
                    raise SystemExit(f"Subpath meets the class budget: {budget}")
        for left in range(n):
            source = verts[left]
            for right in range(left + 1, n):
                target = verts[right]
                for length in range(1, 7):
                    if source[length:] != target[:6 - length]:
                        continue
                    cursor = source
                    bad = False
                    walk = 0
                    local = set()
                    symbols = target[6 - length:]
                    for step, symbol in enumerate(symbols):
                        if len(set(cursor + symbol)) == 7:
                            bad = True
                            break
                        cursor = cursor[1:] + symbol
                        if step == len(symbols) - 1:
                            if cursor != target:
                                bad = True
                            break
                        place = position.get(cursor)
                        if cursor in local or (place is not None and (place <= left or place >= right)):
                            bad = True
                            break
                        local.add(cursor)
                        cls = euler.classes.get(cursor)
                        if cls is not None:
                            walk |= 1 << cls
                    if bad:
                        continue
                    bridges += 1
                    covered = (prefix[left + 1] | walk | suffix[right]).bit_count()
                    arcs = left + length + (n - 1 - right)
                    budget = covered + 5 * ((858 - arcs) // 6)
                    if budget > bridge_best:
                        bridge_best = budget
                    if budget >= 720:
                        raise SystemExit(f"Bridge meets the class budget: {budget}")
    if sub_best != 719 or bridge_best != 718:
        raise SystemExit(f"Unexpected maxima sub {sub_best} bridge {bridge_best}")
    elapsed = time.time() - started
    print(
        f"C024 holds. {subpaths} subpaths max {sub_best}, "
        f"{bridges} bridges max {bridge_best}, {elapsed:.1f}s."
    )


if __name__ == "__main__":
    sys.exit(main())
