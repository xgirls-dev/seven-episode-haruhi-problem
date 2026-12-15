#!/usr/bin/env bash
# Draft only. Run from an empty working directory; pass source directory.
set -euo pipefail
export LC_ALL=C
src=$(realpath "$1")
for f in qprofiles qbank qforward-rank-logs qforward-rank-resume qforward-rank-nested qforward-first-keys-verified qforward-second-bridge-keys-verified; do
  "${CXX:-c++}" -std=c++20 -O3 -Wall -Wextra "$src/$f.cpp" -o "$f"
done
./qprofiles 12 2 > profiles.out
python3 - <<'PY'
from collections import Counter
counts = {}
with open("profiles.out") as source:
    for line in source:
        s = line.split()
        if s and s[0] == "P":
            d,e,q,n = map(int,s[1:])
            counts[d,e,q] = n
assert len(counts) == 683 and sum(counts.values()) == 10017128
states = {(0,0,0)}
for _ in range(9):
    states = {(i+d,j+e,k+q) for i,j,k in states for d,e,q in counts
              if i+d<=42 and j+e<=12 and k+q<=2}
eligible = [p for p in sorted(counts)
            if (42-p[0],12-p[1],2-p[2]) in states]
assert len(eligible)==423
with open("eligible.tsv","w") as dest:
    for p in eligible:
        print(*p,file=dest)
PY
./qbank 12 2 | sed -n 's/^B //p' > q2.bank
sha256sum -c <<'SHA'
4f3c2b7091b2fb7ff3e0120567d20c401026ce5e1c1925b7f47126eff370a559  eligible.tsv
710d972d16eb1076a587d3f8a912e4a1e7f3e74574bdcb802b68ac0f912a4cce  q2.bank
SHA
python3 "$src/audit-profiles.py" profiles.out eligible.tsv q2.bank "$src/bulk.tsv"
python3 "$src/audit-bounded.py"
for stem in first-keys second-bridge-keys; do
  env -i PATH="$PATH" LC_ALL=C PAIR_KEYS=1 ORIENT_RANK=1 \
    "./qforward-$stem-verified" q2.bank 42 12 2 10 0 0 > "$stem-replay.tsv"
  cmp "$stem-replay.tsv" "$src/$stem-ten-verified.tsv"
done
