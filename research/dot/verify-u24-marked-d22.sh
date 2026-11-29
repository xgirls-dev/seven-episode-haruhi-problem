#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv}")
bank=$(realpath "${2:?supply complete BANK9}")
small=$(realpath "${3:?supply small.tsv from verify-u24-marked-short.sh}")
mkdir -p -- "${4:?supply a working directory}"
cd -- "$4"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
[[ $(wc -l < "$bank") -eq 74905 ]]
[[ $(grep '^2:3:' "$small" | sort | sha256sum | cut -d' ' -f1) == 8547734b3666eff7ff2705592e82dce48861c1c27ed05dfbb08d6a7871c0439e ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-heavy57 heavy57
compile verify-u24-marked-heavy-shapes57 shapes57
compile verify-u24-marked-t4-wings wings57
HARUHI_ROWS=7377539 HARUHI_GOALS=22 ./thin57 "$thin" 24 858 0 0 2 4 > thin22.tmp 2> thin22.log &
thinpid=$!
awk 'function w(x){return x==5?0:x==4?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=6' "$thin" > tiny6.tsv
[[ $(wc -l < tiny6.tsv) -eq 61 ]]
node "$src/verify-u24-marked-tails57.js" tiny6.tsv 6 11 > tails22.tsv
[[ $(wc -l < tails22.tsv) -eq 65 ]]
node "$src/verify-u24-marked-gates57.js" tails22.tsv 53 22 > gates22.tsv
[[ $(wc -l < gates22.tsv) -eq 137 ]]
for k in 0 1 2 3 4 5; do
 (./shapes57 22 53 "$k" gates22.tsv > "centers.$k.tmp" && mv "centers.$k.tmp" "centers.$k") &
 tasks[$k]=$!
done
for k in 0 1 2 3 4 5; do wait "${tasks[$k]}"; done
cat centers.[0-5] > centers22.tsv
./heavy57 centers22.tsv tails22.tsv 53 22 > heavy22.tsv 2> heavy22.log
grep -Fx 'expensive shapes 2080111 compatible tails 10049844 spellings 38' heavy22.log
[[ $(sort heavy22.tsv | sha256sum | cut -d' ' -f1) == 70f8b9e5df40abd25569ee6bc62b4d12b772f4d2333034b6d950308952386d19 ]]
wait "$thinpid"
mv thin22.tmp thin22.tsv
grep -Fx 'core 22 visits 13181 tests 2145082 spellings 2318' thin22.log
[[ $(sort thin22.tsv | sha256sum | cut -d' ' -f1) == 04a5c71cbb8220546fa38b39e7560a11fdea36fe6b55f3abe0c12ecb505eb691 ]]
node "$src/verify-u24-marked-body57.js" thin22.tsv heavy22.tsv 22 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":2318,"heavy":38,"distinct":2356,"by":{"6":12,"7":38,"8":226,"9":2080}}' bodies.log
awk '$1<=2&&$2<=3' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 18 ]]
node "$src/verify-u24-marked-d22-cuts.js" bodies.tsv wings.tsv > one.tsv 2> one.log
grep -Fx '{"rows":2356,"count":{"0:0":2080,"0:1":226,"0:2":38,"0:3":12},"mixed":[],"bodies":2356}' one.log
node "$src/verify-u24-marked-d22-two.js" bodies.tsv "$small" > two.tsv 2> two.log
grep -Fx '{"large":12,"small":4,"visits":30,"tests":960,"physical":27,"bodies":18}' two.log
cat one.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 10390 physical 7232 by rotor 6058 910 228 36 0' wings.log
grep -Fx 'distinct 3867 602 123 24 0' wings.log
grep -Fx 'supported 176 39 3 2 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == b445789dc08d59381342ea033893fa798c983174609008471b7d0a04bdeecec0 ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":176,"1":39,"2":3,"3":2},"status":{"0:impossible":176,"1:impossible":39,"2:impossible":3,"3:impossible":2},"nodes":{"0":119,"1":443,"2":0,"3":4354},"max":{"0":1,"1":27,"2":0,"3":2177}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-22 marked component at 5904 plays and total deficit 24.'
