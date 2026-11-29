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
HARUHI_GOALS=6 ./thin57 "$thin" 24 858 0 0 18 42 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == b278484270a7bb3bf7f7c96a0de4c8a298afa2da8410a8a192f89f5ed30ccb7b ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 6 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":12,"heavy":0,"distinct":12,"by":{"3":12}}' bodies.log
awk '$1<=18&&$2==0' "$bank" > neutral.tsv
[[ $(wc -l < neutral.tsv) -eq 3 ]]
node "$src/verify-u24-marked-d6-missed-cycle.js" bodies.tsv neutral.tsv > hits.tsv 2>scan.log
grep -Fx '{"states":4986,"open":[192,0,764,0,1340,0,1224,0,874,0,296,0,92,0,6,0,0,0,0],"cyclic":[0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"neutralOpen":[4,0,28,0,131,0,258,0,337,0,235,0,220,0,47,0,15,0,0],"neutralCyclic":[1,0,0,0,0,0,8,0,6,0,0,0,2,0,0,0,11,0,0]}' scan.log
grep -Fx '{"onPath":{"polys":14700,"raw":8952720,"overlapOK":0,"union":0,"connect":0},"onCycle":{"polys":30240,"raw":1421280,"overlapOK":0,"union":0,"connect":0},"hits":0}' scan.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-six core with a missed mixed-cycle cut.'
