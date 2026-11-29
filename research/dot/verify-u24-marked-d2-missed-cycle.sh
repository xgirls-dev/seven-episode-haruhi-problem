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
HARUHI_GOALS=2 ./thin57 "$thin" 24 858 0 0 22 50 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 8547734b3666eff7ff2705592e82dce48861c1c27ed05dfbb08d6a7871c0439e ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 2 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":4,"heavy":0,"distinct":4,"by":{"3":4}}' bodies.log
awk '$1<=22&&$2==0' "$bank" > neutral.tsv
[[ $(wc -l < neutral.tsv) -eq 3 ]]
node "$src/verify-u24-marked-d2-missed-cycle.js" bodies.tsv neutral.tsv > hits.tsv 2>scan.log
grep -Fx '{"states":6126,"open":[16,0,92,0,356,0,472,0,488,0,228,0,198,0,8,0,0,0,0,0,0,0,0],"cyclic":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"neutralOpen":[4,0,28,0,131,0,258,0,337,0,235,0,220,0,47,0,15,0,0,0,0,0,0],"neutralCyclic":[1,0,0,0,0,0,8,0,6,0,0,0,2,0,0,0,11,0,0,0,0,0,0]}' scan.log
grep -Fx '{"onPath":{"polys":11340,"raw":3568320,"overlapOK":0,"union":0,"connect":0},"onCycle":{"polys":0,"raw":0,"overlapOK":0,"union":0,"connect":0},"hits":0}' scan.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-two core with a missed mixed-cycle cut.'
