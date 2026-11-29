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
HARUHI_GOALS=14 ./thin57 "$thin" 24 858 0 0 10 20 > thin14.tsv 2> thin14.log &
task=$!
awk 'function w(x){return x==5?0:x==4?4:5} $1<=10&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=25' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 20006 ]]
for u in 2 4 6 8 10; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 even.6 even.8 even.10 > even.tsv
[[ $(sha even.tsv) == e23fc7dadf2c699b6b1a5207ff2eee175cee8b40b62088ed69cb5eb3b9dcfe5e ]]
wait "$task"
grep -Fx 'core 14 visits 59223 tests 2023365 spellings 31450' thin14.log
[[ $(sha thin14.tsv) == dcca0457b6a9e3eccce1c7a985bc2f53e13df1d01371d781f55549b6dd5829f5 ]]
node "$src/verify-u24-marked-body57.js" thin14.tsv /dev/null 14 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":31450,"heavy":0,"distinct":31442,"by":{"4":12,"5":84,"6":234,"7":1378,"8":6610,"9":23124}}' bodies.log
awk '$1<=10&&$2<=5' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 876 ]]
node "$src/verify-u24-marked-d14-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":31442,"count":{"0:0":23124,"0:1":6610,"0:2":1378,"0:3":234,"0:4":84,"0:5":12},"mixed":[],"bodies":31442}' one.log
node "$src/verify-u24-marked-d14-small-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":665,"shapes":18,"ext":0,"tests":1616,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d14-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":330,"small":665,"shapes":48,"repeatTests":5400,"repeatOK":0,"mixed":[],"visits":264339,"tests":2114712,"physical":15221,"bodies":21030}' two.log
./wings57 wings.tsv one.tsv 0 > one.support 2> one-wings.log
grep -Fx 'supported 310 49 18 3 0' one-wings.log
[[ $(supsha one.support) == 049c5780f0cfb5f7f7416ac2517a7f1b52d63dfffbcaefa23c6c0e394130b66e ]]
./wings57 wings.tsv two.tsv 0 > two.support 2> two-wings.log
grep -Fx 'supported 162 18 0 0 0' two-wings.log
[[ $(supsha two.support) == ad6878214cb1dcd58cc032c29d046a1d3353100ec0661fe1d14d4ec543dffaf2 ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":310,"1":49,"2":18,"3":3},"status":{"0:impossible":310,"1:impossible":49,"2:impossible":18,"3:impossible":3},"nodes":{"0":206,"1":351,"2":0,"3":706},"max":{"0":1,"1":13,"2":0,"3":291}}' one-exact.log
node "$src/verify-u24-marked-exact57.js" two.support > two.hits 2>two-exact.log
grep -Fx '{"count":{"0":162,"1":18},"status":{"0:impossible":162,"1:impossible":18},"nodes":{"0":63,"1":0},"max":{"0":1,"1":0}}' two-exact.log
[[ ! -s one.hits && ! -s two.hits ]]
echo 'No surviving deficit-14 marked component at 5904 plays and total deficit 24.'
