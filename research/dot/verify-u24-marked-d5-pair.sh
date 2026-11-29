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
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-t4-wings wings57
HARUHI_GOALS=5 ./thin57 "$thin" 24 858 0 0 19 38 > thin5-all.tsv 2>thin5.log
[[ $(sha thin5-all.tsv) == ea38de38314c72f6ffbff1755617c5fbb1c8a1755f9ee559dc5d0ca55ef29bfa ]]
awk -F: '$2<=7' thin5-all.tsv > thin5.tsv
node "$src/verify-u24-marked-body57.js" thin5.tsv /dev/null 5 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":510,"heavy":0,"distinct":510,"by":{"4":16,"5":76,"6":152,"7":266}}' bodies.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=5&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=19' "$thin" > secondary-bank.tsv
[[ $(wc -l < secondary-bank.tsv) -eq 688 ]]
for u in {1..5}; do
 HARUHI_GOALS="$u" ./thin57 secondary-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "small.$u" 2>"small.$u.log"
done
cat small.[1-5] > small.tsv
[[ $(sha small.tsv) == abd792b4b3abfe8518a60db33f353bd3f9979e785abb062a74775bcf70cdb1fe ]]
awk '$1<=19&&$2<=2' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 65 ]]
node "$src/verify-u24-marked-d7-small-ends.js" thin5.tsv wings.tsv > primary-ends.log
grep -Fx '{"small":510,"shapes":18,"ext":0,"tests":96,"closed":0,"closedExt":0,"cases":{}}' primary-ends.log
node "$src/verify-u24-marked-d7-small-ends.js" small.tsv wings.tsv > secondary-ends.log
grep -Fx '{"small":203,"shapes":18,"ext":0,"tests":120,"closed":0,"closedExt":0,"cases":{}}' secondary-ends.log
node "$src/verify-u24-marked-d5-pair-two.js" bodies.tsv small.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":92,"small":203,"shapes":65,"repeatTests":320,"repeatOK":0,"mixed":[],"visits":864444,"tests":6915552,"physical":101928,"bodies":142282}' two.log
./wings57 wings.tsv two.tsv 0 > support.tsv 2>wings.log
grep -Fx 'X 0 tests 14234 physical 0 by rotor 0 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0' wings.log
[[ ! -s support.tsv ]]
echo 'No deficit-five core paired with a second marked core at total deficit 24.'
