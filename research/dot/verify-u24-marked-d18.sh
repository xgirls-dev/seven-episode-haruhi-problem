#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv}")
bank=$(realpath "${2:?supply complete BANK9}")
small=$(realpath "${3:?supply small.tsv from verify-u24-marked-short.sh}")
mkdir -p -- "${4:?supply a working directory}"
cd -- "$4"
[[ $(grep -E '^[246]:[34]:' "$small" | sort | sha256sum | cut -d' ' -f1) == 2f0bbadbcfae8a3ac73506d21616a72419fd38efbfd631d72ec62e6282f204ad ]]
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-t4-wings wings57
HARUHI_GOALS=18 ./thin57 "$thin" 24 858 0 0 6 12 > thin18.tsv 2> thin18.log
grep -Fx 'core 18 visits 35957 tests 3050483 spellings 13317' thin18.log
[[ $(sort thin18.tsv | sha256sum | cut -d' ' -f1) == a57d3757581c3251b2223106d417534e2c6a3c6d768c16288ce85348d62274cd ]]
node "$src/verify-u24-marked-body57.js" thin18.tsv /dev/null 18 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":13317,"heavy":0,"distinct":13313,"by":{"5":18,"6":66,"7":281,"8":2253,"9":10695}}' bodies.log
awk '$1<=6&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 167 ]]
node "$src/verify-u24-marked-d18-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":13313,"count":{"0:0":10695,"0:1":2253,"0:2":281,"0:3":66,"0:4":18},"mixed":[],"bodies":13313}' cuts.log
node "$src/verify-u24-marked-d18-two.js" bodies.tsv "$small" wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":84,"small":105,"shapes":13,"smallRepeatTests":88,"mixed":[],"externalRepeat":[],"bTests":468,"bPhysical":0,"visits":12458,"tests":99664,"physical":806,"bodies":1238}' two.log
cat cuts.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 203305 physical 38145 by rotor 33220 4543 378 4 0' wings.log
grep -Fx 'distinct 21784 3118 254 4 0' wings.log
grep -Fx 'supported 275 63 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 7ccba3743d90ee5acd2cb78de648020022a46664b26667d9c736cb1828756c37 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":275,"1":63},"status":{"0:impossible":275,"1:impossible":63},"nodes":{"0":291,"1":537},"max":{"0":23,"1":30}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-18 marked component at 5904 plays and total deficit 24.'
