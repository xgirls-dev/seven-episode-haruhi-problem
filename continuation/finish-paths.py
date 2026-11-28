"""Complete saved open paths with ordinary six-cycles only.

A path with p supplementary arcs and a distinct classes has score 6(a-1)-5p.
Filling the missing classes with six-cycles, each taking at most five new
classes, uses k cycles and R = p + 6k supplementary arcs. The resulting word
has length 5046 + R. This search tries every archived path for which some k
gives R <= 858 (length <= 5904) and a non-negative six-cycle slack of at most
4, the range the exact-cover checker decides. It does not use a long
exceptional cycle. Paths outside the archived bank are not considered.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import argparse
import json
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_long_attachments import SOURCES, load_euler, read_paths

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("finish_attachments", HERE / "finish-attachments.py")
finish = module_from_spec(spec)
spec.loader.exec_module(finish)


def feasible_slots(length, mask):
    """Return six-cycle slot counts that can meet length 5904, or an empty list."""
    classes = mask.bit_count()
    arcs = length - 6
    score = 6 * (classes - 1) - 5 * arcs
    missing = 720 - classes
    if missing < 0:
        return score, []
    minimum = (missing + 4) // 5
    maximum = (858 - arcs) // 6
    slots = []
    for count in range(minimum, maximum + 1):
        slack = 5 * count - missing
        if not 0 <= slack <= 4:
            continue
        # Each extra overlap beyond five new classes costs 6 score points.
        if score - 6 * slack < 24:
            continue
        slots.append(count)
    return score, slots


def covered_by_ordinary(mask, ordinary):
    missing = ((1 << 720) - 1) ^ mask
    reached = 0
    for bitmask in ordinary:
        if (bitmask & missing).bit_count() >= 5:
            reached |= bitmask & missing
            if reached == missing:
                return True
    return reached == missing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=200000)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--stride", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--witness", type=Path, required=True)
    args = parser.parse_args()
    started = time.time()
    euler = load_euler()
    ordinary = [sum(1 << cls for cls in group) for word, group, _ in euler.rings if len(word) == 6]
    paths = read_paths(SOURCES, euler.classes)
    chosen = []
    for index, (key, word) in enumerate(sorted(paths.items())):
        if index % args.stride != args.offset:
            continue
        length, mask, hubs = key
        score, slots = feasible_slots(length, mask)
        if not slots:
            continue
        if not covered_by_ordinary(mask, ordinary):
            chosen.append((score, slots, key, word, False))
            continue
        chosen.append((score, slots, key, word, True))
    print(json.dumps({
        "paths": len(paths),
        "arithmeticallyFeasible": len(chosen),
        "potentialPass": sum(1 for item in chosen if item[4]),
        "stride": args.stride,
        "offset": args.offset,
    }), flush=True)
    solved = 0
    with args.output.open("w", encoding="utf-8") as sink:
        for score, slots, key, word, potential in chosen:
            length, mask, hubs = key
            if not potential:
                sink.write(json.dumps({
                    "score": score,
                    "length": length,
                    "classes": mask.bit_count(),
                    "slots": slots,
                    "nodes": 0,
                    "capped": False,
                    "method": "no ordinary cycle meets the missing classes",
                    "wordLength": None,
                }) + "\n")
                continue
            for count in slots:
                solved += 1
                answer, nodes, capped, method = finish.solve(euler, word, [], count, args.limit)
                row = {
                    "score": score,
                    "length": length,
                    "classes": mask.bit_count(),
                    "hubs": len(hubs),
                    "slots": count,
                    "nodes": nodes,
                    "capped": capped,
                    "method": method,
                    "wordLength": None if answer is None else len(answer),
                }
                sink.write(json.dumps(row) + "\n")
                sink.flush()
                if answer is not None:
                    args.witness.write_text(answer + "\n", encoding="ascii")
                    print(json.dumps({"witness": str(args.witness), "wordLength": len(answer)}), flush=True)
                    return
                if solved % 500 == 0:
                    print(json.dumps({"solved": solved, "seconds": round(time.time() - started, 1)}), flush=True)
    print(json.dumps({
        "solved": solved,
        "witness": None,
        "seconds": round(time.time() - started, 3),
    }), flush=True)


if __name__ == "__main__":
    main()
