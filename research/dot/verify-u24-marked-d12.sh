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
compile verify-u24-marked-t4-wings wings57
HARUHI_GOALS=12 ./thin57 "$thin" 24 858 0 0 12 24 > thin12.tsv 2> thin12.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=12&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=29' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 69452 ]]
for u in 2 4 6 8 10 12; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 even.6 even.8 even.10 even.12 > even.tsv
[[ $(sha even.tsv) == c69a803a2b0948e897ef04272a83743655da7eaf2696bede3e1a41fcb8942180 ]]
wait "$task"
grep -Fx 'core 12 visits 54952 tests 1165526 spellings 33094' thin12.log
[[ $(sha thin12.tsv) == 79b81e44a519d13d3e60905662e7de64976519e89b9b9271f7325c13e9426032 ]]
node "$src/verify-u24-marked-body57.js" thin12.tsv /dev/null 12 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":33094,"heavy":0,"distinct":33086,"by":{"4":24,"5":128,"6":372,"7":2095,"8":7462,"9":23005}}' bodies.log
awk '$1<=12&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1151 ]]
node "$src/verify-u24-marked-d12-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":33086,"count":{"0:1":7462,"0:0":23005,"0:2":2095,"0:3":372,"0:4":128,"0:5":24},"mixed":[],"bodies":33086}' one.log
node "$src/verify-u24-marked-d12-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":817,"shapes":18,"ext":0,"tests":2086,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d12-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":524,"small":817,"shapes":53,"repeatTests":10216,"repeatOK":0,"mixed":[],"visits":1274580,"tests":10196640,"physical":64371,"bodies":89582}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 269 13 0 0 0' one-wings.log
[[ $(supsha one.support) == ac048f44e14a393ec6fa97175febce02ada07026eefc10d268bcbf67afe3e151 ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 135 18 0 0 0' two-wings.log
[[ $(supsha two.support) == 70800da84b17cc2e1472713e8117c3789b759b6031378711a714a6379c2b593f ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":269,"1":13},"status":{"0:impossible":269,"1:impossible":13},"nodes":{"0":178,"1":139},"max":{"0":1,"1":22}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{"0":135,"1":18},"status":{"0:impossible":135,"1:impossible":18},"nodes":{"0":133,"1":324},"max":{"0":1,"1":20}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-12 marked component at 5904 plays and total deficit 24.'
