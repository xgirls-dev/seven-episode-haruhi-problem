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
HARUHI_GOALS=6 ./thin57 "$thin" 24 858 0 0 18 42 > low6.tsv 2>low6.log
[[ $(sort low6.tsv | sha256sum | cut -d' ' -f1) == b278484270a7bb3bf7f7c96a0de4c8a298afa2da8410a8a192f89f5ed30ccb7b ]]
node "$src/verify-u24-marked-body57.js" low6.tsv /dev/null 6 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":12,"heavy":0,"distinct":12,"by":{"3":12}}' bodies.log
awk '$1<=18&&$2<=6' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 4001 ]]
node "$src/verify-u24-marked-d6-low-accounted-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2>cuts.log
grep -Fx '{"rows":12,"count":{"0:6":12},"mixed":[],"bodies":12}' cuts.log
./wings wings.tsv cuts.tsv 0 > support.tsv 2>wings.log
grep -Fx 'X 0 tests 329349520 physical 76968 by rotor 65986 9084 1712 177 9 0 0' wings.log
grep -Fx 'supported 18 0 0 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == de1c2b6e880928b9b6054c39acb59280f3d41f193ff45a4638d741ff74230fda ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2>exact.log
grep -Fx '{"count":{"0":18},"status":{"0:impossible":18},"nodes":{"0":9},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No lone deficit-6 excess-three core with all cuts accounted and no nonrotor.'
