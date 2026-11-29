#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv from the marked whole replay}")
bank=$(realpath "${2:?supply complete BANK9}")
mkdir -p -- "${3:?supply working directory}"
cd -- "$3"
[[ $(wc -l < "$bank") -eq 74905 ]]
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
compile verify-u24-marked-heavy-shapes57 shapes
compile verify-u24-marked-heavy57 heavy
compile verify-u24-marked-t4-wings wings
awk 'function w(x){return x==5?0:x==4?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=10' "$thin" > tiny.tsv
[[ $(wc -l < tiny.tsv) -eq 224 ]]
node "$src/verify-u24-marked-tails57.js" tiny.tsv 10 > tails.tsv
[[ $(wc -l < tails.tsv) -eq 387 ]]
node "$src/verify-u24-marked-gates57.js" tails.tsv 57 > gates.tsv
[[ $(wc -l < gates.tsv) -eq 312 ]]
for k in 0 1 2 3 4 5; do
  (./shapes 24 57 "$k" gates.tsv > "centers.$k.tmp" && mv "centers.$k.tmp" "centers.$k") &
  tasks[$k]=$!
done
for k in 0 1 2 3 4 5; do wait "${tasks[$k]}"; done
cat centers.[0-5] > centers.tsv
[[ $(wc -l < centers.tsv) -eq 3028463 ]]
./heavy centers.tsv tails.tsv 57 > hits.tsv 2> heavy.log
grep -Fx 'expensive shapes 3028463 compatible tails 29026173 spellings 12' heavy.log
echo '7cc70c30cbaf386ca4a71d5a1a87b61c06378430112cf3f6264222e8c48441de  hits.tsv' | sha256sum -c -
node "$src/verify-u24-marked-body57.js" /dev/null hits.tsv > bodies.tsv
awk '$1==0' "$bank" > wings.tsv
[[ $(wc -l < wings.tsv) -eq 5 ]]
./wings wings.tsv bodies.tsv 0 > support.tsv 2> wings.log
grep -Fx 'distinct 24 0 0 0 0' wings.log
grep -Fx 'supported 18 0 0 0 0' wings.log
node - "$src/verify-u22-ring.js" support.tsv <<'NODE'
const {labels,solveMany}=require(process.argv[2]),a=require("node:assert/strict"),fs=require("node:fs");
const rows=fs.readFileSync(process.argv[3],"utf8").trim().split("\n");
a.equal(rows.length,18);let visits=0;
for(const row of rows){
 const [k,h]=row.split(":"),b=BigInt("0x"+h);a.equal(+k,0);
 const result=solveMany(labels.map((_,i)=>i).filter(i=>b&(1n<<BigInt(i))),0,Infinity);
 a.equal(result.status,"impossible");visits+=result.nodes||0;
}
a.equal(visits,12);
NODE
echo 'No heavy whole-deficit special component completes at 5904 plays.'
