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
HARUHI_GOALS=4 ./thin57 "$thin" 24 858 0 0 20 46 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 59c317be6ea1ad4f5ca156bbaa66af41b2ddf9f8e71ab9595f167c9cdfe837c5 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 4 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":10,"heavy":0,"distinct":10,"by":{"3":10}}' bodies.log
awk '$1<=20&&$2==0' "$bank" > neutral.tsv
[[ $(wc -l < neutral.tsv) -eq 3 ]]
node "$src/verify-u24-marked-d4-missed-cycle.js" bodies.tsv neutral.tsv > hits.tsv 2>scan.log
grep -Fx '{"states":5580,"open":[58,0,246,0,454,0,422,0,300,0,66,0,46,0,0,0,0,0,0,0,0],"cyclic":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"neutralOpen":[4,0,28,0,131,0,258,0,337,0,235,0,220,0,47,0,15,0,0,0,0],"neutralCyclic":[1,0,0,0,0,0,8,0,6,0,0,0,2,0,0,0,11,0,0,0,0]}' scan.log
grep -Fx '{"onPath":{"polys":11340,"raw":3732120,"overlapOK":14,"union":0,"connect":0},"onCycle":{"polys":0,"raw":0,"overlapOK":0,"union":0,"connect":0},"hits":0}' scan.log
[[ ! -s hits.tsv ]]
echo 'No lone cheap deficit-four core with a missed mixed-cycle cut.'
