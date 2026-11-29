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
HARUHI_GOALS=15 ./thin57 "$thin" 24 858 0 0 9 20 > thin15.tsv 2> thin15.log
grep -Fx 'core 15 visits 2959 tests 197386 spellings 1230' thin15.log
[[ $(sort thin15.tsv | sha256sum | cut -d' ' -f1) == 38d90c4145285f01a207c4530c30578cd50584dab9c4d3a69b95ca1384f37817 ]]
node "$src/verify-u24-marked-body57.js" thin15.tsv /dev/null 15 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":1230,"heavy":0,"distinct":1230,"by":{"5":4,"6":154,"7":1072}}' bodies.log
awk '$1<=9&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 321 ]]
node "$src/verify-u24-marked-d15-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":1230,"count":{"0:2":1072,"0:3":154,"0:4":4},"mixed":[],"bodies":1230}' cuts.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=9&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=22' "$thin" > odd-bank.tsv
[[ $(wc -l < odd-bank.tsv) -eq 8169 ]]
for u in 1 3 5 7 9; do
 HARUHI_GOALS="$u" ./thin57 odd-bank.tsv 24 858 0 0 "$((24-u))" "$((53-2*u))" > "odd.$u" 2>"odd.$u.log"
done
cat odd.[13579] > odd.tsv
[[ $(sort odd.tsv | sha256sum | cut -d' ' -f1) == 780e6c2d2463ca899b02887c4fb51cbd90c1370d2a8828823e54be80652f9e5e ]]
node "$src/verify-u24-marked-d15-two.js" bodies.tsv odd.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":4,"small":56,"neutral":3,"visits":224,"tests":1792,"physical":0,"bodies":0}' two.log
[[ ! -s two.tsv ]]
./wings57 wings.tsv cuts.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 148307 physical 11586 by rotor 11008 578 0 0 0' wings.log
grep -Fx 'distinct 6458 304 0 0 0' wings.log
grep -Fx 'supported 15 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == c222259f13dc17c2457d211064226130c64524ee3a48f9a5daea35afea1655e6 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":15},"status":{"0:impossible":15},"nodes":{"0":8},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-15 marked component at 5904 plays and total deficit 24.'
