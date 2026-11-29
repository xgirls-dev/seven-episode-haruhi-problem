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
compile verify-u24-marked-t4-wings wings57
HARUHI_GOALS=21 ./thin57 "$thin" 24 858 0 0 3 8 > thin21.tsv 2> thin21.log
grep -Fx 'core 21 visits 454 tests 69782 spellings 38' thin21.log
[[ $(sort thin21.tsv | sha256sum | cut -d' ' -f1) == 0d736d1129aec9beb0b4999fdd41241485df682b1365f6483a64cedcfdc1529b ]]
node "$src/verify-u24-marked-body57.js" thin21.tsv /dev/null 21 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":38,"heavy":0,"distinct":38,"by":{"7":38}}' bodies.log
awk '$1<=3&&$2<=2' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 14 ]]
./wings57 wings.tsv bodies.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 507 physical 395 by rotor 395 0 0 0 0' wings.log
grep -Fx 'distinct 171 0 0 0 0' wings.log
grep -Fx 'supported 1 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 36c195651ec5ca3043c0b73f7ffea2357c84d63609e98cb58c34a2bf765e146a ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":1},"status":{"0:impossible":1},"nodes":{"0":1},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-21 marked component at 5904 plays and total deficit 24.'
