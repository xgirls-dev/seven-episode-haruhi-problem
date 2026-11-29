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
HARUHI_GOALS=13 ./thin57 "$thin" 24 858 0 0 11 24 > thin13.tsv 2> thin13.log
grep -Fx 'core 13 visits 4206 tests 162566 spellings 2114' thin13.log
[[ $(sort thin13.tsv | sha256sum | cut -d' ' -f1) == 1ad1e1d227cf8904cd7b9cf6e772cc1fcffc56c7799520770b571a00b02a3368 ]]
node "$src/verify-u24-marked-body57.js" thin13.tsv /dev/null 13 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":2114,"heavy":0,"distinct":2114,"by":{"5":44,"6":382,"7":1688}}' bodies.log
awk '$1<=11&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 420 ]]
node "$src/verify-u24-marked-d13-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":2114,"count":{"0:2":1688,"0:3":382,"0:4":44},"mixed":[],"bodies":2114}' cuts.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=11&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=26' "$thin" > odd-bank.tsv
[[ $(wc -l < odd-bank.tsv) -eq 28738 ]]
for u in 1 3 5 7 9 11; do
 HARUHI_GOALS="$u" ./thin57 odd-bank.tsv 24 858 0 0 "$((24-u))" "$((53-2*u))" > "odd.$u" 2>"odd.$u.log"
done
cat odd.1 odd.3 odd.5 odd.7 odd.9 odd.11 > odd.tsv
[[ $(sort odd.tsv | sha256sum | cut -d' ' -f1) == 780e6c2d2463ca899b02887c4fb51cbd90c1370d2a8828823e54be80652f9e5e ]]
node "$src/verify-u24-marked-d13-two.js" bodies.tsv odd.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":44,"small":56,"neutral":3,"visits":30368,"tests":242944,"physical":1886,"bodies":1172}' two.log
cat cuts.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 1234625 physical 25674 by rotor 24091 1557 26 0 0' wings.log
grep -Fx 'distinct 15911 988 14 0 0' wings.log
grep -Fx 'supported 38 2 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 774bfd9900e51e7c72765bd0a918b347799602761e2559bc3c8ac9836ea876dd ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":38,"1":2},"status":{"0:impossible":38,"1:impossible":2},"nodes":{"0":19,"1":0},"max":{"0":1,"1":0}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-13 marked component at 5904 plays and total deficit 24.'
