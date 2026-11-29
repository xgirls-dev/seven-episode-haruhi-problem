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
HARUHI_GOALS=4 ./thin57 "$thin" 24 858 0 0 20 46 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == 59c317be6ea1ad4f5ca156bbaa66af41b2ddf9f8e71ab9595f167c9cdfe837c5 ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 4 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":10,"heavy":0,"distinct":10,"by":{"3":10}}' bodies.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=4&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=22' "$thin" > small-bank.tsv
[[ $(wc -l < small-bank.tsv) -eq 280 ]]
for u in {1..4}; do
 HARUHI_GOALS="$u" ./thin57 small-bank.tsv 24 858 0 0 "$((24-u))" "$((51-2*u))" > "small.$u" 2>"small.$u.log"
done
cat small.[1-4] | awk -F: '$1<4||$2==3' > small.tsv
[[ $(sort small.tsv | sha256sum | cut -d' ' -f1) == da7367cef78dd445b5452f74087d01cd8ea69eee63cee042c5b6ca7450f1b9e5 ]]
awk '$1<=20&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 191 ]]
node "$src/verify-u24-marked-d8-pair-ends.js" cores.tsv wings.tsv 22 > large-ends.log
grep -Fx '{"small":10,"shapes":56,"ext":0,"tests":1480,"closed":0,"closedExt":0,"cases":{}}' large-ends.log
node "$src/verify-u24-marked-d8-pair-ends.js" small.tsv wings.tsv 20 > small-ends.log
grep -Fx '{"small":87,"shapes":56,"ext":0,"tests":2360,"closed":0,"closedExt":0,"cases":{}}' small-ends.log
node "$src/verify-u24-marked-d4-pair-two.js" bodies.tsv small.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":10,"small":87,"shapes":191,"repeatTests":460,"repeatOK":0,"mixed":[],"visits":2845439,"tests":22763512,"physical":236439,"bodies":356446}' two.log
./wings wings.tsv two.tsv 0 > supports.tsv 2>wings.log
grep -Fx 'X 0 tests 12243 physical 232 by rotor 202 30 0 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0 0 0' wings.log
[[ ! -s supports.tsv ]]
echo 'No cheap deficit-four core paired with a second marked core.'
