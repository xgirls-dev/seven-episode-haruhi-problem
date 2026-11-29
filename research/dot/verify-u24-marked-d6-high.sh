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
sha(){ sort "$1" | sha256sum | cut -d' ' -f1; }
supsha(){ cut -d: -f1,2 "$1" | sort | sha256sum | cut -d' ' -f1; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-d8-low-wings wings57
HARUHI_GOALS=6 ./thin57 "$thin" 24 858 0 0 18 36 > thin6.tsv 2> thin6.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=6&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=17' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 1231 ]]
for u in 2 4 6; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 even.6 > even.tsv
[[ $(sha even.tsv) == 0028f3665e41540eeb1613cdee23a2641eb7ff9ed5ba79d3fa5ec7fac32b986c ]]
wait "$task"
grep -Fx 'core 6 visits 4767 tests 30968 spellings 3655' thin6.log
[[ $(sha thin6.tsv) == 15e515b96f96a2e3f239decb2dd3ca4f59ece531aca56b1808aa669a3654a012 ]]
awk -F: '$2>=4' thin6.tsv > high6.tsv
[[ $(awk -F: '$2==3' thin6.tsv | wc -l) -eq 12 ]]
node "$src/verify-u24-marked-body57.js" high6.tsv /dev/null 6 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":3643,"heavy":0,"distinct":3643,"by":{"4":50,"5":98,"6":286,"7":607,"8":1014,"9":1588}}' bodies.log
awk '$1<=18&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1492 ]]
node "$src/verify-u24-marked-d6-high-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":3643,"count":{"0:0":1588,"0:2":607,"0:1":1014,"0:3":286,"0:4":98,"0:5":50,"1:0":6},"mixed":[],"bodies":3649}' one.log
awk '$2>=3 {$2=2; print}' bodies.tsv > pair-ends.tsv
node "$src/verify-u24-marked-d6-high-cuts.js" pair-ends.tsv wings.tsv > pair-ends.out 2>pair-ends.log
grep -Fx '{"rows":434,"count":{"0:2":434},"mixed":[],"bodies":434}' pair-ends.log
node "$src/verify-u24-marked-d6-high-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":247,"shapes":18,"ext":0,"tests":1566,"closed":0,"closedExt":0,"cases":{}}' ends.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log &
onepid=$!
node "$src/verify-u24-marked-d6-high-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":434,"small":247,"shapes":56,"repeatTests":9098,"repeatOK":0,"mixed":[],"visits":8554966,"tests":68439728,"physical":568665,"bodies":801078}' two.log
wait "$onepid"
grep -Fx 'supported 32 0 0 0 0 0 0' one-wings.log
grep -Fx 'X 1 tests 628 physical 0 by rotor 0 0 0 0 0 0 0' one-wings.log
[[ $(supsha one.support) == de116c67adf4c691a7db8082b2bcde54fdbe5879cade926eea5229f7b1c1e658 ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 0 0 0 0 0 0 0' two-wings.log
[[ ! -s two.support ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":32},"status":{"0:impossible":32},"nodes":{"0":20},"max":{"0":1}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{},"status":{},"nodes":{},"max":{}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-6 marked component of excess at least four at 5904 plays and total deficit 24.'
