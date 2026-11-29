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
HARUHI_GOALS=7 ./thin57 "$thin" 24 858 0 0 17 36 > thin7.tsv 2> thin7.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=7&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=19' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 2598 ]]
for u in {1..7}; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.[1-7] > even.tsv
[[ $(sha even.tsv) == 51678e7528b3392e8a1e27d7c69550040c1e05f6bb318edc14b1e082bcb88106 ]]
wait "$task"
grep -Fx 'core 7 visits 2139 tests 20761 spellings 1446' thin7.log
[[ $(sha thin7.tsv) == 84cda4e4cb497eb326de84c8966b5053c37d01fd03769fb09a2f95c145ed091f ]]
node "$src/verify-u24-marked-body57.js" thin7.tsv /dev/null 7 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":1446,"heavy":0,"distinct":1446,"by":{"4":24,"5":140,"6":376,"7":906}}' bodies.log
awk '$1<=17&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1478 ]]
node "$src/verify-u24-marked-d7-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":1446,"count":{"0:3":376,"0:2":906,"0:4":140,"0:5":24},"mixed":[],"bodies":1446}' one.log
node "$src/verify-u24-marked-d7-small-ends.js" thin7.tsv wings.tsv > primary-ends.log
grep -Fx '{"small":1446,"shapes":18,"ext":0,"tests":144,"closed":0,"closedExt":0,"cases":{}}' primary-ends.log
node "$src/verify-u24-marked-d7-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":527,"shapes":18,"ext":0,"tests":264,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d7-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":164,"small":527,"shapes":65,"repeatTests":1056,"repeatOK":0,"mixed":[],"visits":1835166,"tests":14681328,"physical":131801,"bodies":178524}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 14 0 0 0 0' one-wings.log
grep -Fx 'X 1 tests 0 physical 0 by rotor 0 0 0 0 0' one-wings.log
[[ $(supsha one.support) == 9949986d440cc60ec1a3ff44da0195738db6ef5eafebe62e5b7ba1a9559dc858 ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 0 0 0 0 0' two-wings.log
[[ ! -s two.support ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":14},"status":{"0:impossible":14},"nodes":{"0":10},"max":{"0":1}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{},"status":{},"nodes":{},"max":{}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-7 marked component at 5904 plays and total deficit 24.'
