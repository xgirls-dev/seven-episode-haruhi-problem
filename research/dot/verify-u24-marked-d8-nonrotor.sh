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
"${CXX:-g++}" -O3 -std=c++20 "$src/verify-u24-marked-thin57.cpp" -o thin57
"${CXX:-g++}" -O3 -std=c++17 "$src/verify-u22-shapes.cpp" -o shapes
HARUHI_GOALS=8 ./thin57 "$thin" 24 858 0 0 16 38 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == fc40192a4e1d6bc261a5386cb986aa72e60360663817aafe91dcc29ae94884c0 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 8 > bodies.tsv
awk '$1<=8&&$2==0' "$bank" > neutral.tsv
[[ $(wc -l < neutral.tsv) -eq 3 ]]
./shapes 8 5 > cycle-shapes.tsv 2>cycle-shapes.log
node "$src/verify-u24-marked-d8-nonrotor.js" bodies.tsv neutral.tsv cycle-shapes.tsv > hits.tsv 2>scan.log
grep -Fx '{"states":546,"tests":3942,"physical":234,"paths":138,"spellings":4,"cycles":1260,"blockPairs":30,"union":0,"connect":0,"hits":0}' scan.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-eight core with a nonrotor A-only cycle.'
