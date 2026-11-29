#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply the complete thin46.tsv produced by verify-u24-marked-whole.sh}")
bank=$(realpath "${2:?supply the full loss-nine BANK9 from the README}")
mkdir -p -- "${3:?supply a working directory}"
cd -- "$3"
[[ $(wc -l < "$thin") -eq 9689485 ]]
[[ $(wc -l < "$bank") -eq 74905 ]]
x=ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8
printf '%s  %s\n' "$x" "$thin" | sha256sum -c -
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-core core24
compile verify-u24-marked-short-wings wings24
awk 'function w(x){return x==5?0:x==4?4:5}
 { e=2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1));
 if($1<=16 && e<=36)print >"thin16e36.tsv";
 if($1<=20 && e<=44)print >"thin20e44.tsv"; }' "$thin"
[[ $(wc -l < thin16e36.tsv) -eq 554229 ]]
[[ $(wc -l < thin20e44.tsv) -eq 5500462 ]]
HARUHI_ROWS=554229 HARUHI_GOALS=2,4,6,8,10,12,14,16 ./core24 thin16e36.tsv 24 857 0 0 8 16 > small.tsv 2>small.log
HARUHI_ROWS=5500462 HARUHI_GOALS=18,20 ./core24 thin20e44.tsv 24 857 0 0 4 8 > high.tsv 2>high.log
cat small.log high.log
[[ $(wc -l < small.tsv) -eq 254 && ! -s high.tsv ]]
awk '$2<=1' "$bank" > short-wings.tsv
[[ $(wc -l < short-wings.tsv) -eq 18 ]]
node "$src/verify-u24-marked-short-bodies.js" small.tsv short-wings.tsv > bodies24.tsv 2>bodies24.log
cat bodies24.log
[[ $(wc -l < bodies24.tsv) -eq 254 ]]
grep -Fq '"mixed":[],"repeat":[]' bodies24.log
./wings24 short-wings.tsv bodies24.tsv > wings24.support 2>wings24.log
cat wings24.log
grep -qx 'X 0 tests 129544 physical 6 by rotor 6 0 0 0 0' wings24.log
grep -qx 'distinct 6 0 0 0 0' wings24.log
grep -qx 'supported 0 0 0 0 0' wings24.log
[[ ! -s wings24.support ]]
echo 'Through deficit 24, no playlist of 5,903 or fewer plays.'
