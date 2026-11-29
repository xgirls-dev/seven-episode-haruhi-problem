#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
bank=$(realpath "${1:?supply the full loss-nine BANK9 from the README}")
mkdir -p -- "${2:?supply a working directory}"
cd -- "$2"
[[ $(wc -l < "$bank") -eq 74905 ]]
awk 'function w(x){return x==5?0:x==4?4:5}
 $1==24 && $2<=8 {n++;e=48+$2-w(substr($3,1,1))-w(substr($3,length($3),1));if(e<=46)bad++}
 END{if(n!=109||bad)exit 1}' "$bank"
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-thin-shapes thin-shapes
compile verify-u24-marked-core core24
compile verify-u24-marked-heavy-shapes heavy-shapes
compile verify-u24-marked-heavy heavy24
for k in {0..5}; do
 (./thin-shapes 23 46 "$k" > thin.$k.tmp && mv thin.$k.tmp thin.$k) &
 tasks[$k]=$!
done
for k in {0..5}; do wait "${tasks[$k]}"; done
cat thin.[0-5] > thin46.tsv
[[ $(wc -l < thin46.tsv) -eq 9689485 ]]
HARUHI_ROWS=9689485 HARUHI_GOALS=24 ./core24 thin46.tsv 24 857 0 0 0 0 > core24.tsv 2>core24.log
cat core24.log
grep -qx '24 56' core24.log
[[ ! -s core24.tsv ]]
awk 'function w(x){return x==5?0:x==4?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=5' thin46.tsv > tiny5.tsv
[[ $(wc -l < tiny5.tsv) -eq 43 ]]
node "$src/verify-u24-marked-tails.js" tiny5.tsv > tails5.tsv
[[ $(wc -l < tails5.tsv) -eq 45 ]]
node - <<'NODE' > heavy-gates
const z=require("fs").readFileSync("tails5.tsv","utf8").trim().split("\n").map(s=>s.split(" "));
const a=[0,1,2].map(i=>z.filter(p=>+p[0]===i));
for(let d=0;d<=24;d++)for(let e=47;e<=52;e++)for(let f=0;f<=2;f++)for(let b=0;b<=2;b++)
if(a[f].some(l=>a[b].some(r=>d+ +l[1]+ +r[1]===24&&e+ +l[2]+ +r[2]<=52&&(l[5]!=="-"||r[5]!=="-"))))console.log(d,e,f,b);
NODE
[[ $(wc -l < heavy-gates) -eq 105 ]]
for k in {0..5}; do
 (./heavy-shapes 24 52 "$k" heavy-gates > heavy.$k.tmp && mv heavy.$k.tmp heavy.$k) &
 tasks[$k]=$!
done
for k in {0..5}; do wait "${tasks[$k]}"; done
cat heavy.[0-5] > heavy-centers.tsv
[[ $(wc -l < heavy-centers.tsv) -eq 4654 ]]
./heavy24 heavy-centers.tsv tails5.tsv > heavy24.hits 2>heavy24.log
cat heavy24.log
grep -qx 'expensive shapes 4654 compatible tails 12380 spellings 0' heavy24.log
[[ ! -s heavy24.hits ]]
echo 'No deficit-24 special component with charge at most 52.'
