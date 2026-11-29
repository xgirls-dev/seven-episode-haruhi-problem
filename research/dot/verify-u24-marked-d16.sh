#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv}")
bank=$(realpath "${2:?supply complete BANK9}")
small=$(realpath "${3:?supply small.tsv from verify-u24-marked-short.sh}")
mkdir -p -- "${4:?supply a working directory}"
cd -- "$4"
[[ $(grep -E '^[2468]:[34]:' "$small" | sort | sha256sum | cut -d' ' -f1) == 830bcd371350a08705fd5d7f5c371f8950192528fe23053080bde9047fb880cb ]]
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-t4-wings wings57
HARUHI_GOALS=16 ./thin57 "$thin" 24 858 0 0 8 16 > thin16.tsv 2> thin16.log
grep -Fx 'core 16 visits 50141 tests 2820971 spellings 22517' thin16.log
[[ $(sort thin16.tsv | sha256sum | cut -d' ' -f1) == 2255f52a562a240f81a448a6d9ec49735cceb81545567c274677657fa0d69011 ]]
node "$src/verify-u24-marked-body57.js" thin16.tsv /dev/null 16 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":22517,"heavy":0,"distinct":22513,"by":{"5":45,"6":140,"7":613,"8":4267,"9":17448}}' bodies.log
awk '$1<=8&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 271 ]]
node "$src/verify-u24-marked-d16-cuts.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":22513,"count":{"0:0":17448,"0:1":4267,"0:2":613,"0:3":140,"0:4":45},"mixed":[],"bodies":22513}' cuts.log
node "$src/verify-u24-marked-d16-two.js" bodies.tsv "$small" wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":185,"small":168,"shapes":16,"smallRepeatTests":138,"mixed":[],"externalRepeat":[],"bTests":1305,"bPhysical":0,"visits":74419,"tests":595352,"physical":5568,"bodies":7466}' two.log
cat cuts.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 717929 physical 74191 by rotor 62470 10141 1313 222 45' wings.log
grep -Fx 'distinct 41222 6594 878 138 12' wings.log
grep -Fx 'supported 233 28 0 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 93d4dcead122e43a37839eac5f6dc184db1835586e05940e0e13182bf68f58de ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":233,"1":28},"status":{"0:impossible":233,"1:impossible":28},"nodes":{"0":160,"1":387},"max":{"0":1,"1":22}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-16 marked component at 5904 plays and total deficit 24.'
