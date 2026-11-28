"""Heuristic search for an open path that can host one high-score cycle.

The path is grown from a repeated state of the cycle and is forbidden from
entering that cycle's classes or states, so the class overlap stays zero.
A beam keeps the highest-scoring simple paths. This is not an exhaustive
search: a missed word is not evidence that none exists. Any word it does
write is passed to the playlist checker.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import argparse
import json
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_long_attachments import load_euler, profile, states

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
spec = spec_from_file_location("finish_attachments", HERE / "finish-attachments.py")
finish = module_from_spec(spec)
spec.loader.exec_module(finish)
ALPHABET = "1234567"


def cycle_mask(word, classes):
    doubled = word + word
    mask = 0
    hubs = []
    occupied = set()
    for index in range(len(word)):
        state = doubled[index:index + 6]
        occupied.add(state)
        cls = classes.get(state)
        if cls is None:
            hubs.append(state)
        else:
            mask |= 1 << cls
    return mask, hubs, occupied


def path_score(mask, length):
    arcs = length - 6
    classes = mask.bit_count()
    if classes == 0:
        return -10**6
    return 6 * (classes - 1) - 5 * arcs


def slot_count(length, mask, cycle_length, cycle_bits, cycle_score):
    arcs = length - 6
    score = path_score(mask, length)
    overlap = (mask & cycle_bits).bit_count()
    if score + cycle_score - 6 * overlap < 24:
        return None
    missing = ((1 << 720) - 1) ^ mask ^ cycle_bits
    missing_count = missing.bit_count()
    limit = (858 - arcs - cycle_length) // 6
    least = (missing_count + 4) // 5
    for count in range(least, limit + 1):
        slack = 5 * count - missing_count
        total = score + cycle_score - 6 * overlap - 6 * slack
        if 0 <= slack <= 4 and total >= 24:
            return count
    return None


def grow(hub, blocked_states, blocked_classes, classes, beam_width, max_arcs):
    # Each item is (score, mask, word, visited tuple) but visited is a set copied forward.
    beam = [(0, 0, hub, {hub})]
    best = []
    seen = set()
    for _ in range(max_arcs):
        found = []
        for score, mask, word, visited in beam:
            state = word[-6:]
            for symbol in ALPHABET:
                window = state + symbol
                if len(set(window)) == 7:
                    continue
                nxt = state[1:] + symbol
                if nxt in visited or nxt in blocked_states:
                    continue
                cls = classes.get(nxt)
                bit = 0 if cls is None else 1 << cls
                if bit and blocked_classes & bit:
                    continue
                new_mask = mask | bit
                new_word = word + symbol
                new_score = path_score(new_mask, len(new_word))
                new_visited = visited.copy()
                new_visited.add(nxt)
                found.append((new_score, new_mask, new_word, new_visited))
        if not found:
            break
        # Tie-break toward endpoints that can step into a fresh class. Dedup
        # by mask and endpoint, not by mask alone: many repeated-letter paths
        # share the empty mask, and only some of them escape the cycle.
        found.sort(key=lambda item: (item[0], item[2][-1] != item[2][-2]), reverse=True)
        beam = []
        used = set()
        for item in found:
            key = (item[1], item[2][-6:])
            if key in used:
                continue
            used.add(key)
            beam.append(item)
            if item[0] >= 17 and item[1] not in seen:
                seen.add(item[1])
                best.append(item)
            if len(beam) >= beam_width:
                break
    return beam, best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--periods", type=int, nargs="+", required=True)
    parser.add_argument("--minimum-score", type=int, default=7)
    parser.add_argument("--shapes", type=int, default=2)
    parser.add_argument("--hubs", type=int, default=2)
    parser.add_argument("--beam", type=int, default=200)
    parser.add_argument("--max-arcs", type=int, default=120)
    parser.add_argument("--cover-limit", type=int, default=40)
    parser.add_argument("--node-cap", type=int, default=200000)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--witness", type=Path, required=True)
    args = parser.parse_args()
    euler = load_euler()
    started = time.time()
    shapes = []
    for line in args.audit.read_text().splitlines():
        row = json.loads(line)
        if row["period"] not in args.periods:
            continue
        for word, score in row["cycles"].items():
            if score >= args.minimum_score:
                shapes.append((score, word))
    shapes = shapes[:args.shapes]
    print(json.dumps({"shapes": len(shapes), "beam": args.beam, "maxArcs": args.max_arcs}), flush=True)
    covers = 0
    with args.output.open("w", encoding="utf-8") as sink:
        for score, word in shapes:
            bits, hubs, occupied = cycle_mask(word, euler.classes)
            print(json.dumps({
                "cycle": len(word), "score": score, "classes": bits.bit_count(), "hubs": len(hubs),
            }), flush=True)
            for hub in hubs[:args.hubs]:
                final, promising = grow(
                    hub, occupied - {hub}, bits, euler.classes, args.beam, args.max_arcs,
                )
                top = max((item[0] for item in final), default=None)
                feasible = []
                for item in promising:
                    count = slot_count(len(item[2]), item[1], len(word), bits, score)
                    if count is not None:
                        feasible.append((item[0], count, item[2]))
                feasible.sort(reverse=True)
                sink.write(json.dumps({
                    "period": len(word),
                    "hub": hub,
                    "bestBeamScore": top,
                    "promising": len(promising),
                    "feasible": len(feasible),
                }) + "\n")
                sink.flush()
                print(json.dumps({
                    "hub": hub, "bestBeamScore": top, "promising": len(promising), "feasible": len(feasible),
                    "seconds": round(time.time() - started, 1),
                }), flush=True)
                for path_score, count, path in feasible[:args.cover_limit]:
                    covers += 1
                    answer, nodes, capped, method = finish.solve(
                        euler, path, word, count, args.node_cap,
                    )
                    sink.write(json.dumps({
                        "period": len(word),
                        "pathScore": path_score,
                        "slots": count,
                        "nodes": nodes,
                        "capped": capped,
                        "method": method,
                        "wordLength": None if answer is None else len(answer),
                    }) + "\n")
                    sink.flush()
                    if answer is not None:
                        args.witness.write_text(answer + "\n", encoding="ascii")
                        print(json.dumps({"witness": str(args.witness), "length": len(answer)}), flush=True)
                        return
    print(json.dumps({"covers": covers, "witness": None, "seconds": round(time.time() - started, 1)}), flush=True)


if __name__ == "__main__":
    main()
