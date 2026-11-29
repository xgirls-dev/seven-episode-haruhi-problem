#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv}")
bank=$(realpath "${2:?supply complete BANK9}")
mkdir -p -- "${3:?supply a working directory}"
cd -- "$3"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-d8-low-wings wings
HARUHI_GOALS=8 ./thin57 "$thin" 24 858 0 0 16 38 > low8.tsv 2>low8.log
[[ $(sort low8.tsv | sha256sum | cut -d' ' -f1) == fc40192a4e1d6bc261a5386cb986aa72e60360663817aafe91dcc29ae94884c0 ]]
node "$src/verify-u24-marked-body57.js" low8.tsv /dev/null 8 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":3,"heavy":0,"distinct":3,"by":{"3":3}}' bodies.log
awk '$1<=16&&$2<=6' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 3792 ]]
node "$src/verify-u24-marked-d8-low-accounted-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2>cuts.log
grep -Fx '{"rows":3,"count":{"0:6":3},"mixed":[],"bodies":3}' cuts.log
./wings wings.tsv cuts.tsv 0 > support.tsv 2>wings.log
grep -Fx 'X 0 tests 78962009 physical 11433 by rotor 9320 1722 327 49 15 0 0' wings.log
grep -Fx 'supported 18 6 0 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == e1b0af5a4f7fd03f37fc9c29ca4e2e64b2b9eaf732109d92d09f4365df239358 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2>exact.log
grep -Fx '{"count":{"0":18,"1":6},"status":{"0:impossible":18,"1:impossible":6},"nodes":{"0":9,"1":63},"max":{"0":1,"1":22}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No lone deficit-8 excess-three core with all cuts accounted and no nonrotor.'
