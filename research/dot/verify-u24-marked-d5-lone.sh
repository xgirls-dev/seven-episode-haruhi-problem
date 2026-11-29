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
[[ $(sha thin5.tsv) == fa2d474db1e600a4e1b22212e2b5dcba49b74c43f282cf3457fa3b14afafe5fc ]]
node "$src/verify-u24-marked-body57.js" thin5.tsv /dev/null 5 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":510,"heavy":0,"distinct":510,"by":{"4":16,"5":76,"6":152,"7":266}}' bodies.log
awk '$1<=19&&$2<=5' "$bank" > wings.tsv
echo 'fa2a8e6700c3e6ca8760cf6041241f01d1aa583709f96c045319085a227da473  wings.tsv' | sha256sum -c -
node "$src/verify-u24-marked-d5-lone-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":510,"count":{"0:4":76,"0:3":152,"0:2":266,"0:5":16},"mixed":[],"bodies":510}' one.log
./wings57 wings.tsv one.tsv 0 > one.support 2>one-wings.log
grep -Fx 'X 0 tests 194620038 physical 15910 by rotor 14792 1066 52 0 0' one-wings.log
grep -Fx 'supported 2 0 0 0 0' one-wings.log
[[ $(cut -d: -f1,2 one.support | sort | sha256sum | cut -d' ' -f1) == 41393c9458e62e56cbf576cb8869a78bac0d95ae4e6f166660b02473af88d596 ]]
node "$src/verify-u24-marked-exact57.js" one.support > one.hits 2>one-exact.log
grep -Fx '{"count":{"0":2},"status":{"0:impossible":2},"nodes":{"0":2},"max":{"0":1}}' one-exact.log
[[ ! -s one.hits ]]
echo 'No lone deficit-five marked component at 5904 plays and total deficit 24.'
