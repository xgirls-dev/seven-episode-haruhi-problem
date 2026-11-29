#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply the complete thin46.tsv}")
bank=$(realpath "${2:?supply the complete BANK9}")
mkdir -p -- "${3:?supply a working directory}"
cd -- "$3"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-d8-low-wings wings
HARUHI_GOALS=2 ./thin57 "$thin" 24 858 0 0 22 50 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 8547734b3666eff7ff2705592e82dce48861c1c27ed05dfbb08d6a7871c0439e ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 2 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":4,"heavy":0,"distinct":4,"by":{"3":4}}' bodies.log
node "$src/verify-u24-small-q-cycles.js" > q-cycles.log
awk '$1<=22&&$2<=6' "$bank" > wings.tsv
echo '1223e834dd26c78fe475defee841430328a451713d21ce40d05f95a1437694b4  wings.tsv' | sha256sum -c -
node "$src/verify-u24-marked-d2-low-accounted-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2>cuts.log
grep -Fx '{"rows":4,"count":{"0:6":4,"1:0":4,"1:1":2},"mixed":[],"bodies":10}' cuts.log
echo 'c71f6766cf93950e6513b21b588d2f35952422cb5f6fc2d848b1ecc5e2bfa2cd  cuts.tsv' | sha256sum -c -
split -l 2 -d cuts.tsv shard.
for i in {00..04}; do
 ./wings wings.tsv "shard.$i" 0 > "shard.$i.support" 2>"shard.$i.log"
done
for i in {00..04}; do awk '/^X [012] tests|^supported/' "shard.$i.log"; done > wing-summary.tsv
echo '2db70941f60f13e864b75885189ca88fced2a278df33daa0b031fb66babf82e7  wing-summary.tsv' | sha256sum -c -
cat shard.{00..04}.support | cut -d: -f1,2 | sort -u > support.tsv
echo '9d4bdd0f427829d2016c53ef10f90882384bdc2b39c5ac9167f2822df9e5bd5c  support.tsv' | sha256sum -c -
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2>exact.log
grep -Fx '{"count":{"0":4},"status":{"0:impossible":4},"nodes":{"0":2},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-two marked core with all cuts accounted and no nonrotor.'
