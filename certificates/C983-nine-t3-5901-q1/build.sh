#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(realpath "$1")
for f in qprofiles qbank q1-indexed-logs q1-indexed-nested q1-first-keys-verified q1-second-keys-verified; do
    "${CXX:-c++}" -std=c++20 -O3 -Wall -Wextra "$src/$f.cpp" -o "$f"
done
./qprofiles 12 1 > profiles.out
python3 "$src/audit-census.py" --emit > eligible.tsv
./qbank 12 1 | sed -n 's/^B //p' > q1.bank
python3 "$src/audit-census.py"
sha256sum -c <<'HASHES'
24cd758f497d4b9887e0b53dd88d95109068cbf93dbc7919460ceb5a909d0dfd  eligible.tsv
96eb0d933101d67f553055bf9b36d8150c37dad9db4ab44329615b43b8b7ebd0  q1.bank
14c4224ae472896b34a8e648b7c146ae04f60750aeab59f20905c720f5444bee  oriented-roots.tsv
HASHES
env -i PATH="$PATH" LC_ALL=C ORIENT_RANK=1 PAIR_KEYS=1 \
  ./q1-first-keys-verified q1.bank 42 12 1 10 2337122 2337123 > first-keys-2337122.tsv
cmp first-keys-2337122.tsv "$src/first-keys-2337122.tsv"
env -i PATH="$PATH" LC_ALL=C ORIENT_RANK=1 PAIR_KEYS=1 \
  ./q1-second-keys-verified q1.bank 42 12 1 10 2139942 2139943 > second-keys-verified.tsv
cmp second-keys-verified.tsv "$src/q1-second-keys-pending.out"
