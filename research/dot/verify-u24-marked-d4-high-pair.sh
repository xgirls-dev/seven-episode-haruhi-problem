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
awk 'function w(x){return x==5?0:x==4?4:5} $1<=4&&2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=17' "$thin" > even-bank.tsv
[[ $(wc -l < even-bank.tsv) -eq 279 ]]
for u in 2 4; do
 HARUHI_GOALS="$u" ./thin57 even-bank.tsv 24 858 0 0 "$((24-u))" "$((52-2*u))" > "even.$u" 2>"even.$u.log"
done
cat even.2 even.4 > even.tsv
[[ $(sha even.tsv) == bbd3b9fe59fb4b8e9c0e74eade71bfc6a675c5bd341a6ca1a5f3b803f201191e ]]
awk '$1<=20&&$2<=2&&$1%2==0' "$bank" > wings.tsv
echo '1429dcbc697cb69c5adbca58d8ba7eee24e5541a94f4e7fe6857fd9e248955c1  wings.tsv' | sha256sum -c -
awk '$2>=3 {$2=2; print}' bodies.tsv > primary-ends.tsv
node "$src/verify-u24-marked-d4-high-lone-cuts.js" primary-ends.tsv wings.tsv > primary-ends.out 2>primary-ends.log
grep -Fx '{"rows":140,"count":{"0:2":140},"mixed":[],"bodies":140}' primary-ends.log
node "$src/verify-u24-marked-d4-high-pair-ends.js" even.tsv wings.tsv > ends.log
grep -Fx '{"small":87,"shapes":18,"ext":0,"tests":762,"closed":0,"closedExt":0,"cases":{}}' ends.log
node "$src/verify-u24-marked-d4-high-pair-two.js" bodies.tsv even.tsv wings.tsv > two.tsv 2>two.log
grep -Fx '{"large":140,"small":87,"shapes":56,"repeatTests":1843,"repeatOK":1,"mixed":[],"visits":4180370,"tests":33442960,"physical":441136,"bodies":620468}' two.log
./wings57 wings.tsv two.tsv 0 > support.tsv 2>wings.log
grep -Fx 'X 0 tests 316055 physical 3761 by rotor 2327 1398 36 0 0 0 0' wings.log
grep -Fx 'X 1 tests 0 physical 0 by rotor 0 0 0 0 0 0 0' wings.log
grep -Fx 'supported 0 0 0 0 0 0 0' wings.log
[[ ! -s support.tsv ]]
echo 'No higher-excess deficit-four core paired with another marked core.'
