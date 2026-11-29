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
[[ $(grep -E '^[24]:[34]:' "$small" | sort | sha256sum | cut -d' ' -f1) == 0c9cc645db6aacaf0f9dec3bda46c3c90994d19d46db84af1d894954b1a27fe5 ]]
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin57 thin57
compile verify-u24-marked-heavy57 heavy57
compile verify-u24-marked-heavy-shapes57 shapes57
compile verify-u24-marked-t4-wings wings57
HARUHI_ROWS=7377539 HARUHI_GOALS=20 ./thin57 "$thin" 24 858 0 0 4 8 > thin20.tmp 2> thin20.log &
thinpid=$!
awk 'function w(x){return x==5?0:x==4?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=2' "$thin" > tiny2.tsv
[[ $(wc -l < tiny2.tsv) -eq 14 ]]
node "$src/verify-u24-marked-tails57.js" tiny2.tsv 2 9 > tails20.tsv
[[ $(wc -l < tails20.tsv) -eq 11 ]]
node "$src/verify-u24-marked-gates57.js" tails20.tsv 49 20 > gates20.tsv
[[ $(wc -l < gates20.tsv) -eq 34 ]]
for k in 0 1 2 3 4 5; do
 (./shapes57 20 49 "$k" gates20.tsv > "centers.$k.tmp" && mv "centers.$k.tmp" "centers.$k") &
 tasks[$k]=$!
done
for k in 0 1 2 3 4 5; do wait "${tasks[$k]}"; done
cat centers.[0-5] > centers20.tsv
./heavy57 centers20.tsv tails20.tsv 49 20 > heavy20.tsv 2> heavy20.log
grep -Fx 'expensive shapes 901838 compatible tails 2116702 spellings 20' heavy20.log
[[ $(sort heavy20.tsv | sha256sum | cut -d' ' -f1) == 822fa361641025d16e0761efc68ae90e9c1d4e53fcbede371dde6992b9ce5118 ]]
wait "$thinpid"
mv thin20.tmp thin20.tsv
grep -Fx 'core 20 visits 22619 tests 2790033 spellings 6418' thin20.log
[[ $(sort thin20.tsv | sha256sum | cut -d' ' -f1) == 9fc6ca5558667c3f6dc1008d2340dc1a08899d9ba80f63af6f7087022b53d59a ]]
node "$src/verify-u24-marked-body57.js" thin20.tsv heavy20.tsv 20 > bodies.tsv 2> bodies.log
grep -Fx '{"thin":6418,"heavy":20,"distinct":6436,"by":{"5":6,"6":42,"7":116,"8":884,"9":5388}}' bodies.log
awk '$1<=4&&$2<=4' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 77 ]]
node "$src/verify-u24-marked-d20-cuts.js" bodies.tsv wings.tsv > one.tsv 2> one.log
grep -Fx '{"rows":6436,"count":{"0:0":5388,"0:1":884,"0:2":116,"0:3":42,"0:4":6},"mixed":[],"bodies":6436}' one.log
node "$src/verify-u24-marked-d20-two.js" bodies.tsv "$small" wings.tsv > two.tsv 2> two.log
grep -Fx '{"large":48,"small":43,"shapes":9,"smallRepeatTests":36,"mixed":[],"externalRepeat":[],"bTests":84,"bPhysical":0,"visits":1638,"tests":13104,"physical":75,"bodies":114}' two.log
cat one.tsv two.tsv > assembled.tsv
./wings57 wings.tsv assembled.tsv 0 > support.tsv 2> wings.log
grep -Fx 'X 0 tests 39192 physical 18957 by rotor 16747 1995 197 18 0' wings.log
grep -Fx 'distinct 10252 1274 129 12 0' wings.log
grep -Fx 'supported 251 21 3 0 0' wings.log
[[ $(cut -d: -f1,2 support.tsv | sort | sha256sum | cut -d' ' -f1) == c9723ddd2bd445d12bb612ece714265e88319f23a7128e26899b007652a8d78b ]]
node "$src/verify-u24-marked-exact57.js" support.tsv > hits.tsv 2> exact.log
grep -Fx '{"count":{"0":251,"1":21,"2":3},"status":{"0:impossible":251,"1:impossible":21,"2:impossible":3},"nodes":{"0":170,"1":313,"2":0},"max":{"0":3,"1":40,"2":0}}' exact.log
[[ ! -s hits.tsv ]]
echo 'No surviving deficit-20 marked component at 5904 plays and total deficit 24.'
