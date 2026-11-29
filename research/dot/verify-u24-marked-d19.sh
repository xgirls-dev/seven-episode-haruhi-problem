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
HARUHI_GOALS=19 ./thin57 "$thin" 24 858 0 0 5 12 > thin19.tsv 2> thin19.log
grep -Fx 'core 19 visits 978 tests 130966 spellings 194' thin19.log
[[ $(sort thin19.tsv | sha256sum | cut -d' ' -f1) == 2fcc735368e85abac72c916a97780b54c5a625ceae37d093a1e0cda983ce74c4 ]]
node "$src/verify-u24-marked-body57.js" thin19.tsv /dev/null 19 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":194,"heavy":0,"distinct":194,"by":{"6":8,"7":186}}' bodies.log
awk '$1<=5&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 60 ]]
node "$src/verify-u24-marked-d19-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":194,"count":{"0:2":186,"0:3":8},"mixed":[],"bodies":194}' cuts.log
./wings57 wings.tsv cuts.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 1691 physical 789 by rotor 757 32 0 0 0' wings.log
grep -Fx 'distinct 506 22 0 0 0' wings.log
grep -Fx 'supported 33 6 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 61edbc1ac13c2f0e5ef72acf6b6a27fefa3e2569070539c7486cc53f9b294aef ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":33,"1":6},"status":{"0:impossible":33,"1:impossible":6},"nodes":{"0":30,"1":94},"max":{"0":1,"1":20}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-19 marked component at 5904 plays and total deficit 24.'
