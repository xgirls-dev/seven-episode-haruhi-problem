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
HARUHI_GOALS=9 ./thin57 "$thin" 24 858 0 0 15 32 > thin9.tsv 2> thin9.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=9&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=23' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 10383 ]]
for u in {1..9}; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.[1-9] > even.tsv
[[ $(sha even.tsv) == d4b5960ada9854b4dde9868514f25194bb911744570c1687ab785231ac73e3df ]]
wait "$task"
grep -Fx 'core 9 visits 3872 tests 57136 spellings 2416' thin9.log
[[ $(sha thin9.tsv) == e6310f67bff2063b4c7901c517f95626fb186097316dac5d2fa14d636f0243eb ]]
node "$src/verify-u24-marked-body57.js" thin9.tsv /dev/null 9 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":2416,"heavy":0,"distinct":2416,"by":{"4":12,"5":130,"6":534,"7":1740}}' bodies.log
awk '$1<=15&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1397 ]]
node "$src/verify-u24-marked-d9-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":2416,"count":{"0:3":534,"0:2":1740,"0:4":130,"0:5":12},"mixed":[],"bodies":2416}' one.log
node "$src/verify-u24-marked-d9-small-ends.js" thin9.tsv wings.tsv > primary-ends.log
grep -Fx '{"small":2416,"shapes":18,"ext":0,"tests":72,"closed":0,"closedExt":0,"cases":{}}' primary-ends.log
node "$src/verify-u24-marked-d9-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":881,"shapes":18,"ext":0,"tests":336,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d9-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":142,"small":881,"shapes":65,"repeatTests":672,"repeatOK":0,"mixed":[],"visits":597222,"tests":4777776,"physical":40048,"bodies":52334}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 23 0 0 0 0' one-wings.log
grep -Fx 'X 1 tests 0 physical 0 by rotor 0 0 0 0 0' one-wings.log
[[ $(supsha one.support) == 6b0cc533c567ea5b156ff2ca3d051491e1758ef3f5257786e803a8ef1aa79235 ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 0 0 0 0 0' two-wings.log
[[ ! -s two.support ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":23},"status":{"0:impossible":23},"nodes":{"0":11},"max":{"0":1}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{},"status":{},"nodes":{},"max":{}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-9 marked component at 5904 plays and total deficit 24.'
