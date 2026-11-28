"""Every length-7 bridge of a record path misses the class budget of 720."""

from hashlib import sha256
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
ALPHABET = "1234567"


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def main():
    started = time.time()
    check_manifest()
    sys.path.insert(0, str(ROOT / "continuation"))
    from scan_long_attachments import load_euler
    euler = load_euler()
    raw = [line.strip() for line in (HERE / "paths.txt").read_text().splitlines() if line.strip()]
    words = list(dict.fromkeys(raw))
    if len(raw) != 98 or len(words) != 34:
        raise SystemExit(f"Unexpected path file {len(raw)} {len(words)}")
    best = 0
    examined = 0
    for word in words:
        verts = [word[i:i + 6] for i in range(len(word) - 5)]
        n = len(verts)
        if len(set(verts)) != n:
            raise SystemExit("Record path is not simple")
        classes = [euler.classes.get(vertex) for vertex in verts]
        prefix = [0]
        for cls in classes:
            prefix.append(prefix[-1] | (0 if cls is None else 1 << cls))
        suffix = [0] * (n + 1)
        for index in range(n - 1, -1, -1):
            cls = classes[index]
            suffix[index] = suffix[index + 1] | (0 if cls is None else 1 << cls)
        position = {vertex: index for index, vertex in enumerate(verts)}
        for left in range(n):
            source = verts[left]
            for right in range(left + 1, n):
                target = verts[right]
                for symbol in ALPHABET:
                    if len(set(source + symbol)) == 7:
                        continue
                    cursor = source[1:] + symbol
                    if cursor == target:
                        continue
                    place = position.get(cursor)
                    if place is not None and (place <= left or place >= right):
                        continue
                    bad = False
                    walk = 0
                    local = {cursor}
                    cls = euler.classes.get(cursor)
                    if cls is not None:
                        walk |= 1 << cls
                    for step, nxt in enumerate(target, start=1):
                        if len(set(cursor + nxt)) == 7:
                            bad = True
                            break
                        cursor = cursor[1:] + nxt
                        if cursor == target:
                            # The target must not occur among the six internal states.
                            bad = step != len(target)
                            break
                        place = position.get(cursor)
                        if cursor in local or (place is not None and (place <= left or place >= right)):
                            bad = True
                            break
                        local.add(cursor)
                        cls = euler.classes.get(cursor)
                        if cls is not None:
                            walk |= 1 << cls
                    if bad or cursor != target:
                        continue
                    examined += 1
                    covered = (prefix[left + 1] | walk | suffix[right]).bit_count()
                    arcs = left + 7 + (n - 1 - right)
                    budget = covered + 5 * ((858 - arcs) // 6)
                    if budget > best:
                        best = budget
                    if budget >= 720:
                        raise SystemExit(f"Length-7 bridge meets the budget: {budget}")
    if examined != 19642632 or best != 718:
        raise SystemExit(f"Unexpected totals examined {examined} best {best}")
    elapsed = time.time() - started
    print(f"C025 holds. {examined} length-7 bridges, max budget {best}, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
