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
HARUHI_GOALS=6 ./thin57 "$thin" 24 858 0 0 18 42 > cores.tsv 2>cores.log
[[ $(sort cores.tsv | sha256sum | cut -d' ' -f1) == b278484270a7bb3bf7f7c96a0de4c8a298afa2da8410a8a192f89f5ed30ccb7b ]]
node "$src/verify-u24-marked-body57.js" cores.tsv /dev/null 6 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":12,"heavy":0,"distinct":12,"by":{"3":12}}' bodies.log
awk 'function w(x){return x==5?0:x==4?4:5} $1<=6&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=22' "$thin" > small-bank.tsv
[[ $(wc -l < small-bank.tsv) -eq 1762 ]]
for u in {1..6}; do
 HARUHI_GOALS="$u" ./thin57 small-bank.tsv 24 858 0 0 "$((24-u))" "$((51-2*u))" > "small.$u" 2>"small.$u.log"
done
cat small.[1-6] | awk -F: '$1<6||$2==3' > small.tsv
[[ $(sort small.tsv | sha256sum | cut -d' ' -f1) == 2ba49b8335594c71f377121c30e54b9106427e23b7a8c25123165abb408d91ac ]]
awk '$1<=18&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 191 ]]
node "$src/verify-u24-marked-d8-pair-ends.js" cores.tsv wings.tsv 22 > large-ends.log
grep -Fx '{"small":12,"shapes":56,"ext":0,"tests":1776,"closed":0,"closedExt":0,"cases":{}}' large-ends.log
node "$src/verify-u24-marked-d8-pair-ends.js" small.tsv wings.tsv 18 > small-ends.log
grep -Fx '{"small":483,"shapes":56,"ext":0,"tests":5258,"closed":0,"closedExt":0,"cases":{}}' small-ends.log
node "$src/verify-u24-marked-d6-pair-two.js" bodies.tsv small.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":12,"small":483,"shapes":191,"repeatTests":1848,"repeatOK":0,"mixed":[],"visits":4252641,"tests":34021128,"physical":226139,"bodies":337580}' two.log
./wings wings.tsv two.tsv 0 > supports.tsv 2>wings.log
grep -Fx 'X 0 tests 278707 physical 4068 by rotor 3474 540 54 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0 0 0' wings.log
[[ ! -s supports.tsv ]]
echo 'No cheap deficit-six core paired with a second marked core.'
