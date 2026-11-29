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
HARUHI_GOALS=4 ./thin57 "$thin" 24 858 0 0 20 46 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 59c317be6ea1ad4f5ca156bbaa66af41b2ddf9f8e71ab9595f167c9cdfe837c5 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 4 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":10,"heavy":0,"distinct":10,"by":{"3":10}}' bodies.log
node "$src/verify-u24-small-q-cycles.js" > q-cycles.log
awk '$1<=20&&$2<=6' "$bank" > wings.tsv
echo '10cdf41e9e6d4cf8c5f37bc86c795b98271b120579dff4cee58ba2278c4f28d4  wings.tsv' | sha256sum -c -
node "$src/verify-u24-marked-d4-low-accounted-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2>cuts.log
grep -Fx '{"rows":10,"count":{"0:6":10,"1:0":4,"1:1":2},"mixed":[],"bodies":16}' cuts.log
echo '91894eb58da6620c6d08ea70088c063dd197449109a252e825bcad0cd5ae3365  cuts.tsv' | sha256sum -c -
split -l 2 -d cuts.tsv shard.
for i in {00..07}; do
 ./wings wings.tsv "shard.$i" 0 > "shard.$i.support" 2>"shard.$i.log"
done
for i in {00..07}; do awk '/^X [012] tests|^supported/' "shard.$i.log"; done > wing-summary.tsv
echo '947c3356e87ba16113ddf35541295c37f392dd1f6181c39d977eb519f5b79e5c  wing-summary.tsv' | sha256sum -c -
cat shard.{00..07}.support | cut -d: -f1,2 | sort -u > support.tsv
echo '803a4cebcd9870b4e07c70cbaddd1dcc0969d5197f7f11b56946fe2df87a0a85  support.tsv' | sha256sum -c -
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2>exact.log
grep -Fx '{"count":{"0":25},"status":{"0:impossible":25},"nodes":{"0":17},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-four marked core with all cuts accounted and no nonrotor.'
