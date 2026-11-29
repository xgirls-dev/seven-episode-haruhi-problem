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
HARUHI_GOALS=3 ./thin57 "$thin" 24 858 0 0 21 42 > thin3-all.tsv 2>thin3.log
[[ $(sha thin3-all.tsv) == 71fa07a596423515d08443e826205207f3f497e6fd50f6630631c3d767256ab8 ]]
awk -F: '$2<=7' thin3-all.tsv > thin3.tsv
node "$src/verify-u24-marked-body57.js" thin3.tsv /dev/null 3 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":80,"heavy":0,"distinct":80,"by":{"4":4,"5":20,"6":28,"7":28}}' bodies.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=3&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=19' "$thin" > secondary-bank.tsv
[[ $(wc -l < secondary-bank.tsv) -eq 108 ]]
for u in {1..3}; do
 HARUHI_GOALS="$u" ./thin57 secondary-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "small.$u" 2>"small.$u.log"
done
cat small.[1-3] > small.tsv
[[ $(sha small.tsv) == a6f1e96cdbb23850ab400b282c8d776329eee6c9f1d10928753fc3c6f0e0cba5 ]]
awk '$1<=21&&$2<=2' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 65 ]]
node "$src/verify-u24-marked-d7-small-ends.js" thin3.tsv wings.tsv > primary-ends.log
grep -Fx '{"small":80,"shapes":18,"ext":0,"tests":24,"closed":0,"closedExt":0,"cases":{}}' primary-ends.log
node "$src/verify-u24-marked-d7-small-ends.js" small.tsv wings.tsv > secondary-ends.log
grep -Fx '{"small":40,"shapes":18,"ext":0,"tests":24,"closed":0,"closedExt":0,"cases":{}}' secondary-ends.log
node "$src/verify-u24-marked-d3-pair-two.js" bodies.tsv small.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":24,"small":40,"shapes":65,"repeatTests":16,"repeatOK":0,"mixed":[],"visits":98148,"tests":785184,"physical":19678,"bodies":25630}' two.log
./wings57 wings.tsv two.tsv 0 > support.tsv 2>wings.log
grep -Fx 'X 0 tests 5040 physical 0 by rotor 0 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0' wings.log
[[ ! -s support.tsv ]]
echo 'No deficit-three core paired with a second marked core at total deficit 24.'
