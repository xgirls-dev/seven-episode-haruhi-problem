"""Complete open-path and cycle pairs with up to four classes of slack."""

from itertools import combinations
from pathlib import Path
import argparse
import json

from scan_long_attachments import anchor_components, load_euler, profile, states


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def solve(euler, path, circle, slots, node_cap):
    circles = [circle] if isinstance(circle, str) and circle else circle or []
    base_size = len(euler.rings)
    profiles = [profile(states(path), euler.classes)]
    covered = profiles[0][0]
    for word in circles:
        mask, hubs = profile(states(word, circular=True), euler.classes)
        profiles.append((mask, hubs))
        covered |= mask
        euler.rings.append((word, frozenset(bits(mask)), hubs))
    exceptional = list(range(base_size, len(euler.rings)))
    missing = ((1 << 720) - 1) ^ covered
    try:
        slack = 5 * slots - missing.bit_count()
        if not 0 <= slack <= 4:
            return None, 0, False, "unsupported slack"
        components = anchor_components(profiles)
        if slack < len(components) - 1:
            return None, 0, False, "insufficient slack to connect anchors"
        result = set()
        ring_masks = [0] * len(euler.rings)
        for ring_id, (word, classes, _) in enumerate(euler.rings):
            if len(word) != 6:
                continue
            mask = sum(1 << index for index in classes)
            ring_masks[ring_id] = mask
            available = mask & missing
            for size in range(5 - slack, min(5, available.bit_count()) + 1):
                for assigned in combinations(bits(available), size):
                    result.add((sum(1 << entry for entry in assigned), ring_id))
        rows = sorted(result)
        column = [0] * 720
        group = [0] * len(euler.rings)
        for row, (mask, ring_id) in enumerate(rows):
            group[ring_id] |= 1 << row
            for entry in bits(mask):
                column[entry] |= 1 << row
        conflicting = [0] * len(rows)
        too_small = [0] * (slack + 1)
        for row, (mask, ring_id) in enumerate(rows):
            conflicting[row] |= group[ring_id]
            for entry in bits(mask):
                conflicting[row] |= column[entry]
            for allowed in range(5 - mask.bit_count()):
                too_small[allowed] |= 1 << row
        nodes = 0
        capped = False
        chosen = exceptional.copy()
        owners = [-1] * 720
        pivots = [(ring_masks[ring_id] ^ mask).bit_length() - 1 for mask, ring_id in rows]

        def connected():
            reached = components[0]
            pending = [ring_masks[index] for index in chosen[len(exceptional):]]
            pending.extend(components[1:])
            while pending:
                rest = []
                for mask in pending:
                    if mask & reached:
                        reached |= mask
                    else:
                        rest.append(mask)
                if len(rest) == len(pending):
                    return False
                pending = rest
            return True

        def exact_cover(left, available, slack_left):
            nonlocal nodes, capped
            if nodes >= node_cap:
                capped = True
                return None
            nodes += 1
            if left == 0:
                return euler.euler(path, chosen) if connected() else None
            available &= ~too_small[slack_left]
            fewest = len(rows) + 1
            branch = 0
            for entry in bits(left):
                options = available & column[entry]
                count = options.bit_count()
                if count < fewest:
                    fewest = count
                    branch = options
                    if count <= 1:
                        break
            for row in bits(branch):
                mask, ring_id = rows[row]
                if slack == 0:
                    pivot = pivots[row]
                    while owners[pivot] >= 0:
                        pivot = pivots[owners[pivot]]
                    if mask >> pivot & 1:
                        continue
                    for cls in bits(mask):
                        owners[cls] = row
                chosen.append(ring_id)
                answer = exact_cover(
                    left ^ mask, available & ~conflicting[row], slack_left - (5 - mask.bit_count()),
                )
                chosen.pop()
                if slack == 0:
                    for cls in bits(mask):
                        owners[cls] = -1
                if answer is not None or capped:
                    return answer
            return None

        witness = exact_cover(missing, (1 << len(rows)) - 1, slack)
        return witness, nodes, capped, "exact cover"
    finally:
        del euler.rings[base_size:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path)
    parser.add_argument("--limit", type=int, default=100000)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--stride", type=int, default=1)
    parser.add_argument("--witness", type=Path, required=True)
    args = parser.parse_args()
    if not 0 <= args.offset < args.stride:
        parser.error("expected 0 <= offset < stride")
    euler = load_euler()
    for index, line in enumerate(args.pairs.read_text(encoding="utf-8-sig").splitlines(), 1):
        if (index - 1) % args.stride != args.offset:
            continue
        row = json.loads(line)
        if "path" not in row:
            continue
        circles = row["circles"] if "circles" in row else [row["circle"]]
        answer, nodes, capped, method = solve(euler, row["path"], circles, row["ordinarySlots"], args.limit)
        print(json.dumps({
            "pair": index,
            "periods": [len(circle) for circle in circles],
            "nodes": nodes,
            "capped": capped,
            "method": method,
            "length": None if answer is None else len(answer),
        }), flush=True)
        if answer is not None:
            if len(answer) > 5904:
                raise ValueError("Exact cover produced an over-budget word")
            with args.witness.open("x", encoding="ascii") as destination:
                destination.write(answer + "\n")
            return


if __name__ == "__main__":
    main()
