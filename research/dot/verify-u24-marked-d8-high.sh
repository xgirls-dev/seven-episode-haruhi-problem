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
HARUHI_GOALS=8 ./thin57 "$thin" 24 858 0 0 16 32 > thin8.tsv 2> thin8.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=8&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=21' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 5264 ]]
for u in 2 4 6 8; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 even.6 even.8 > even.tsv
[[ $(sha even.tsv) == 1bb8302c09f3bcf36e6ba9d5cde863f635218c93fb5319e8971954111428970d ]]
wait "$task"
grep -Fx 'core 8 visits 17125 tests 156018 spellings 12400' thin8.log
[[ $(sha thin8.tsv) == f177f9707dc314fceb12098d9437e35d5ce18950214b08c7a0d94d1f5873b85c ]]
awk -F: '$2>=4' thin8.tsv > high8.tsv
[[ $(awk -F: '$2==3' thin8.tsv | wc -l) -eq 3 ]]
node "$src/verify-u24-marked-body57.js" high8.tsv /dev/null 8 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":12397,"heavy":0,"distinct":12397,"by":{"4":60,"5":149,"6":543,"7":1498,"8":3310,"9":6837}}' bodies.log
awk '$1<=16&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1454 ]]
node "$src/verify-u24-marked-d8-high-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":12397,"count":{"0:0":6837,"0:1":3310,"0:2":1498,"0:3":543,"0:4":149,"0:5":60,"1:0":6},"mixed":[],"bodies":12403}' one.log
awk '$2>=3 {$2=2; print}' bodies.tsv > pair-ends.tsv
node "$src/verify-u24-marked-d8-high-cuts.js" pair-ends.tsv wings.tsv > pair-ends.out 2>pair-ends.log
grep -Fx '{"rows":752,"count":{"0:2":752},"mixed":[],"bodies":752}' pair-ends.log
node "$src/verify-u24-marked-d8-high-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":459,"shapes":18,"ext":0,"tests":2040,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d8-high-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":752,"small":459,"shapes":56,"repeatTests":16141,"repeatOK":0,"mixed":[],"visits":6283584,"tests":50268672,"physical":353751,"bodies":494280}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 83 6 0 0 0' one-wings.log
grep -Fx 'X 1 tests 0 physical 0 by rotor 0 0 0 0 0' one-wings.log
[[ $(supsha one.support) == 3393e9d0e9553bbf49a27a672ffbb8de5d766f7c7d7c01db0f91e85aec4e5396 ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 0 0 0 0 0' two-wings.log
[[ ! -s two.support ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":83,"1":6},"status":{"0:impossible":83,"1:impossible":6},"nodes":{"0":34,"1":22},"max":{"0":1,"1":11}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{},"status":{},"nodes":{},"max":{}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-8 marked component of excess at least four at 5904 plays and total deficit 24.'
