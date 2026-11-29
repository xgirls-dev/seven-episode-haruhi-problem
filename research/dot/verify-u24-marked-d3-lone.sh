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
HARUHI_GOALS=3 ./thin57 "$thin" 24 858 0 0 21 42 > thin3-all.tsv 2>thin3.log
[[ $(sha thin3-all.tsv) == 71fa07a596423515d08443e826205207f3f497e6fd50f6630631c3d767256ab8 ]]
awk -F: '$2<=7' thin3-all.tsv > thin3.tsv
[[ $(sha thin3.tsv) == 074ddbf2674652bb47c748fea8c87a9e25bdf982cad41955155abe3ed159e5c7 ]]
node "$src/verify-u24-marked-body57.js" thin3.tsv /dev/null 3 > bodies.tsv 2>bodies.log
grep -Fx '{"thin":80,"heavy":0,"distinct":80,"by":{"4":4,"5":20,"6":28,"7":28}}' bodies.log
awk '$1<=21&&$2<=5' "$bank" > wings.tsv
echo 'e906ce1e57609edb30845903f783da32bcf8dada2124c960aeb25282f28ff4da  wings.tsv' | sha256sum -c -
node "$src/verify-u24-marked-d3-lone-cuts.js" bodies.tsv wings.tsv > one.tsv 2>one.log
grep -Fx '{"rows":80,"count":{"0:4":20,"0:3":28,"0:2":28,"0:5":4},"mixed":[],"bodies":80}' one.log
echo '260c33d0b5f507c5e4c390067ec2d04f029d445d85baa252c360fd58fbf02d68  one.tsv' | sha256sum -c -
split -l 25 -d one.tsv shard.
for i in {00..03}; do
 ./wings57 wings.tsv "shard.$i" 0 > "shard.$i.support" 2>"shard.$i.log"
 [[ ! -s "shard.$i.support" ]]
done
for i in {00..03}; do awk '/^X [012] tests|^supported/' "shard.$i.log"; done > wing-summary.tsv
echo '5ab990b9732fcc15d5fd92855ff92abfe9320b01d503e3bfa1ed3944e74377cc  wing-summary.tsv' | sha256sum -c -
echo 'No lone deficit-three marked component at 5904 plays and total deficit 24.'
