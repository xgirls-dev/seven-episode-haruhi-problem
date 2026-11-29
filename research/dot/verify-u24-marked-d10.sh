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
HARUHI_GOALS=10 ./thin57 "$thin" 24 858 0 0 14 28 > thin10.tsv 2> thin10.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=10&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=25' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 20006 ]]
for u in 2 4 6 8 10; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 even.6 even.8 even.10 > even.tsv
[[ $(sha even.tsv) == e23fc7dadf2c699b6b1a5207ff2eee175cee8b40b62088ed69cb5eb3b9dcfe5e ]]
wait "$task"
grep -Fx 'core 10 visits 37644 tests 507547 spellings 25157' thin10.log
[[ $(sha thin10.tsv) == 920ca5b17161cc5de05ba296924b7c66f94a5c9843a25bf7d82d19fce8fde85a ]]
node "$src/verify-u24-marked-body57.js" thin10.tsv /dev/null 10 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":25157,"heavy":0,"distinct":25153,"by":{"4":50,"5":156,"6":505,"7":2141,"8":6149,"9":16152}}' bodies.log
awk '$1<=14&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 1341 ]]
node "$src/verify-u24-marked-d10-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":25153,"count":{"0:1":6149,"0:0":16152,"0:2":2141,"0:3":505,"0:4":156,"0:5":50,"1:0":4},"mixed":[],"bodies":25157}' one.log
awk '$2>=3 {$2=2; print}' bodies.tsv > pair-ends.tsv
node "$src/verify-u24-marked-d10-cuts.js" pair-ends.tsv wings.tsv > pair-ends.out 2>pair-ends.log
grep -Fx '{"rows":711,"count":{"0:2":711},"mixed":[],"bodies":711}' pair-ends.log
node "$src/verify-u24-marked-d10-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":665,"shapes":18,"ext":0,"tests":2274,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d10-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":711,"small":665,"shapes":56,"repeatTests":16874,"repeatOK":0,"mixed":[],"visits":4038577,"tests":32308616,"physical":192367,"bodies":269286}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 140 9 0 0 0' one-wings.log
grep -Fx 'X 1 tests 0 physical 0 by rotor 0 0 0 0 0' one-wings.log
[[ $(supsha one.support) == b0cba98c6f5052d1fe95e8308e7e7854e04e4b552284a47e96d816d33805530b ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 54 18 0 0 0' two-wings.log
[[ $(supsha two.support) == b6867100575d0b0d2c7e0a4f4000df83b8b1f077504b8cc8acbe7ab8f01cd9f2 ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":140,"1":9},"status":{"0:impossible":140,"1:impossible":9},"nodes":{"0":49,"1":16},"max":{"0":1,"1":5}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{"0":54,"1":18},"status":{"0:impossible":54,"1:impossible":18},"nodes":{"0":36,"1":60},"max":{"0":1,"1":4}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-10 marked component at 5904 plays and total deficit 24.'
