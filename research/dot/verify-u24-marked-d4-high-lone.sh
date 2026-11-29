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
compile verify-u24-marked-d8-low-wings wings57
HARUHI_GOALS=4 ./thin57 "$thin" 24 858 0 0 20 40 > thin4.tsv 2>thin4.log
[[ $(sha thin4.tsv) == 33e7fed5244dbfdc19f97a3a8c279e9a5fe70fa3d83679e3c077790c8b361c45 ]]
awk -F: '$2>=4' thin4.tsv > high4.tsv
node "$src/verify-u24-marked-body57.js" high4.tsv /dev/null 4 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":552,"heavy":0,"distinct":552,"by":{"4":23,"5":38,"6":79,"7":130,"8":146,"9":136}}' bodies.log
awk '$1<=20&&$2<=5' "$bank" > wings.tsv
echo 'e906ce1e57609edb30845903f783da32bcf8dada2124c960aeb25282f28ff4da  wings.tsv' | sha256sum -c -
node "$src/verify-u24-marked-d4-high-lone-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":552,"count":{"0:0":136,"0:2":130,"0:1":146,"0:3":79,"0:5":23,"1:0":8,"0:4":38},"mixed":[],"bodies":560}' one.log
./wings57 wings.tsv one.tsv 0 > one.support 2>one-wings.log
grep -Fx 'X 0 tests 1726631193 physical 65201 by rotor 54705 9333 1077 74 6 6 0' one-wings.log
grep -Fx 'X 1 tests 1998 physical 0 by rotor 0 0 0 0 0 0 0' one-wings.log
grep -Fx 'supported 7 1 0 0 0 0 0' one-wings.log
[[ $(cut -d: -f1,2 one.support | sort | sha256sum | cut -d' ' -f1) == 8cd5a55e8110ae514d982a6ac66a7f32c849824f5147ac2e5d817386c291aab1 ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":7,"1":1},"status":{"0:impossible":7,"1:impossible":1},"nodes":{"0":1,"1":0},"max":{"0":1,"1":0}}' one-exact.log
[[ ! -s one.hits ]]
echo 'No lone deficit-four marked core with excess four or greater at total deficit 24.'
