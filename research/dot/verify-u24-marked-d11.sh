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
HARUHI_GOALS=11 ./thin57 "$thin" 24 858 0 0 13 28 > thin11.tsv 2> thin11.log
grep -Fx 'core 11 visits 4642 tests 109743 spellings 2594' thin11.log
[[ $(sort thin11.tsv | sha256sum | cut -d' ' -f1) == fcde6728d43de3dff3d4fcb4b5e73f48261fd377f4f4aa981dac22f9c0dc1aa4 ]]
node "$src/verify-u24-marked-body57.js" thin11.tsv /dev/null 11 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":2594,"heavy":0,"distinct":2594,"by":{"5":92,"6":558,"7":1944}}' bodies.log
awk '$1<=13&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 485 ]]
node "$src/verify-u24-marked-d11-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":2594,"count":{"0:3":558,"0:2":1944,"0:4":92},"mixed":[],"bodies":2594}' cuts.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=11&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=26' "$thin" > odd-bank.tsv
[[ $(wc -l < odd-bank.tsv) -eq 28738 ]]
for u in 1 3 5 7 9 11; do
 HARUHI_GOALS="$u" ./thin57 odd-bank.tsv 24 858 0 0 "$((24-u))" "$((53-2*u))" > "odd.$u" 2>"odd.$u.log"
done
cat odd.1 odd.3 odd.5 odd.7 odd.9 odd.11 > odd.tsv
[[ $(sort odd.tsv | sha256sum | cut -d' ' -f1) == 780e6c2d2463ca899b02887c4fb51cbd90c1370d2a8828823e54be80652f9e5e ]]
node "$src/verify-u24-marked-d11-two.js" bodies.tsv odd.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":92,"small":56,"neutral":3,"visits":101064,"tests":808512,"physical":7085,"bodies":4990}' two.log
cat cuts.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 5729846 physical 41481 by rotor 38846 2555 80 0 0' wings.log
grep -Fx 'distinct 25366 1618 52 0 0' wings.log
grep -Fx 'supported 25 0 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 3d10d596c7996a7b2852aeb12eaae68eabd98058215406754e3310078a04d385 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":25},"status":{"0:impossible":25},"nodes":{"0":17},"max":{"0":1}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-11 marked component at 5904 plays and total deficit 24.'
