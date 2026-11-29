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
HARUHI_GOALS=17 ./thin57 "$thin" 24 858 0 0 7 16 > thin17.tsv 2> thin17.log
grep -Fx 'core 17 visits 1787 tests 176708 spellings 540' thin17.log
[[ $(sort thin17.tsv | sha256sum | cut -d' ' -f1) == b453beab46b96c3df1b6c0dbd105f38394a28ff1dac71a706ee42e66004d4f54 ]]
node "$src/verify-u24-marked-body57.js" thin17.tsv /dev/null 17 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":540,"heavy":0,"distinct":540,"by":{"6":36,"7":504}}' bodies.log
awk '$1<=7&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 97 ]]
node "$src/verify-u24-marked-d17-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":540,"count":{"0:2":504,"0:3":36},"mixed":[],"bodies":540}' cuts.log
./wings57 wings.tsv cuts.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 46919 physical 6038 by rotor 5824 214 0 0 0' wings.log
grep -Fx 'distinct 3361 136 0 0 0' wings.log
grep -Fx 'supported 7 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 841bf472723b92b7be22068e605ab6dea996e028713b6a1ebcb30fd76f1e2ef2 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":7},"status":{"0:impossible":7},"nodes":{"0":67},"max":{"0":63}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-17 marked component at 5904 plays and total deficit 24.'
