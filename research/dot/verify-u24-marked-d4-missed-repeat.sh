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
compile verify-u24-marked-d8-low-wings native
HARUHI_GOALS=4 ./thin57 "$thin" 24 858 0 0 20 46 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 59c317be6ea1ad4f5ca156bbaa66af41b2ddf9f8e71ab9595f167c9cdfe837c5 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 4 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":10,"heavy":0,"distinct":10,"by":{"3":10}}' bodies.log
awk '$1<=20&&$2==0' "$bank" > neutral.tsv
[[ $(wc -l < neutral.tsv) -eq 3 ]]
node "$src/verify-u24-marked-d4-missed-repeat.js" bodies.tsv neutral.tsv 1 > supports.tsv 2>scan.log
grep -Fx '{"zero":3,"states":[2426,1034],"tested":[258,1388],"pairs":[0,0],"distinct":[0,0],"support":[0,0]}' scan.log
[[ ! -s supports.tsv ]]
awk 'BEGIN{OFS=" "} {$2=0; print}' bodies.tsv > control.tsv
./native neutral.tsv control.tsv 0 > native.support 2>native.log
grep -Fx 'X 0 tests 258 physical 0 by rotor 0 0 0 0 0 0 0' native.log
node "$src/verify-u24-marked-d4-missed-repeat.js" bodies.tsv neutral.tsv 0 > js.support 2>js.log
grep -Fx '{"zero":3,"states":[2426,0],"tested":[258,0],"pairs":[0,0],"distinct":[0,0],"support":[0,0]}' js.log
[[ ! -s native.support && ! -s js.support ]]
echo 'No lone cheap deficit-four core with a missed repeat cut.'
