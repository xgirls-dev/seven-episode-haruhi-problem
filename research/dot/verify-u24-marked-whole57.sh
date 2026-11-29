#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv}")
bank=$(realpath "${2:?supply complete BANK9}")
heavy=$(realpath "${3:?supply the hits.tsv from verify-u24-marked-heavy57.sh}")
mkdir -p -- "${4:?supply working directory}"
cd -- "$4"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
echo "7cc70c30cbaf386ca4a71d5a1a87b61c06378430112cf3f6264222e8c48441de  $heavy" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
awk 'function w(x){return x==5?0:x==4?4:5}
 $1==24 && $2<=8 {n++;e=48+$2-w(substr($3,1,1))-w(substr($3,length($3),1));if(e<=46)bad++}
 END{if(n!=109||bad)exit 1}' "$bank"
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-t4-wings wings57
HARUHI_ROWS=7377539 HARUHI_GOALS=24 ./thin57 "$thin" 24 858 0 0 > thin57.tsv 2> thin57.log
grep -Fx 'core 24 visits 7123 tests 1581235 spellings 604' thin57.log
[[ $(sort thin57.tsv | sha256sum | cut -d' ' -f1) == 9ce38b5816538a97e83a7758369f8dc7372556f54fd5937103ace97ff5e027de ]]
node "$src/verify-u24-marked-body57.js" thin57.tsv "$heavy" > bodies.tsv 2> bodies.log
grep -Fx '{"thin":604,"heavy":12,"distinct":616,"by":{"7":12,"8":70,"9":534}}' bodies.log
awk '$1==0' "$bank" > wings.tsv
node "$src/verify-u24-marked-cuts57.js" bodies.tsv wings.tsv > cuts.tsv 2> cuts.log
grep -Fx '{"rows":616,"count":{"0:0":534,"0:1":70,"0:2":12},"mixed":[],"bodies":616}' cuts.log
./wings57 wings.tsv cuts.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 3616 physical 3200 by rotor 2734 382 84 0 0' wings.log
grep -Fx 'distinct 1583 244 48 0 0' wings.log
grep -Fx 'supported 324 76 8 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == 927357be08e0a89e0538ef8a6e649aa4c907f18c01b556882767f9b50a47ae96 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":324,"1":76,"2":8},"status":{"0:impossible":324,"1:impossible":76,"2:impossible":8},"nodes":{"0":8960,"1":2590,"2":0},"max":{"0":1637,"1":373,"2":0}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No whole-deficit marked component completes at 5904 plays.'
