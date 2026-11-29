#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply the complete thin46.tsv}")
bank=$(realpath "${2:?supply the complete BANK9}")
mkdir -p -- "${3:?supply a working directory}"
cd -- "$3"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-d8-low-wings wings
HARUHI_GOALS=8 ./thin57 "$thin" 24 858 0 0 16 38 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == fc40192a4e1d6bc261a5386cb986aa72e60360663817aafe91dcc29ae94884c0 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 8 > bodies.tsv
awk 'function w(x){return x==5?0:x==4?4:5} $1<=8&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=22' "$thin" > small-bank.tsv
[[ $(wc -l < small-bank.tsv) -eq 6327 ]]
for u in {1..8}; do
 HARUHI_GOALS="$u" ./thin57 small-bank.tsv 24 858 0 0 "$((24-u))" "$((51-2*u))" > "small.$u" 2>"small.$u.log"
done
cat small.[1-8] | awk -F: '$1<8||$2==3' > small.tsv
[[ $(sort small.tsv | sha256sum | cut -d' ' -f1) == 13008660d098ec370d1528b0636497b8a716a11949f31208af80a43909c1ba66 ]]
awk '$1<=16&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 191 ]]
node "$src/verify-u24-marked-d8-pair-ends.js" cores.tsv wings.tsv 22 > large-ends.log
grep -Fx '{"small":3,"shapes":56,"ext":0,"tests":444,"closed":0,"closedExt":0,"cases":{}}' large-ends.log
node "$src/verify-u24-marked-d8-pair-ends.js" small.tsv wings.tsv 16 > small-ends.log
grep -Fx '{"small":1460,"shapes":56,"ext":0,"tests":8096,"closed":0,"closedExt":0,"cases":{}}' small-ends.log
node "$src/verify-u24-marked-d8-pair-two.js" bodies.tsv small.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":3,"small":1460,"shapes":191,"repeatTests":1074,"repeatOK":0,"mixed":[],"visits":1409934,"tests":11279472,"physical":50671,"bodies":73944}' two.log
./wings wings.tsv two.tsv 0 > supports.tsv 2>wings.log
grep -Fx 'X 0 tests 10597 physical 1057 by rotor 921 92 44 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0 0 0' wings.log
[[ ! -s supports.tsv ]]
echo 'No cheap deficit-eight core paired with a second marked core.'
