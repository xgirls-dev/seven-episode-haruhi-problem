#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
action=${1:?use: prepare|scan|finish workdir [start count]}
mkdir -p -- "${2:?specify a work directory}"
work=$(cd -- "$2" && pwd)
cd -- "$work"
bankhash=7f9d645a6373c66c4b097980da495e1e884905272306c222e32ff73292aabb88
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$src/$1.cpp" -o "$2"; }
bankcheck(){ printf '%s  %s\n' "$bankhash" pure1.bank | sha256sum -c -; }
case "$action" in
 prepare)
  compile verify-u22-shapes shapes
  compile verify-u24-bank9 bank9
  compile verify-u24-ticket-slice ticketslice
  compile verify-u22-cover purecover
  compile verify-u22-fill purefill
  ./shapes 14 14 > halves.tsv
  ./bank9 halves.tsv > high.tsv
  ./shapes 19 9 > direct.tsv
  diff -u <(awk '$1==19 {print $1,$2,$3}' direct.tsv | sort -u) <(grep '^19 ' high.tsv | sort -u)
  cat <(awk '$1<=18 {print $1,$2,$3}' direct.tsv) high.tsv |
   awk '$2<=8 && ($1%2==0 || $2<=6)' | sort -u > pure1.bank
  bankcheck
  node - "$src/verify-u22-ring.js" <<'NODE' > pure-cycles
const assert=require("node:assert/strict");
const {rings,rotors,pathFrom}=require(process.argv[2]);
function* perms(s,p=""){if(!s)yield p;else for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i]);}
const mask=g=>g.reduce((m,i)=>m|1n<<BigInt(i),0n).toString(16);
const extra=new Set([...perms("1234567")].map(s=>mask(pathFrom([[-1,"3555355535553555"]],s).ids)));
assert.equal(extra.size,1260);
for(const [k,seq] of [[0,rings.map(mask)],[1,rotors.map(mask)],[2,extra]])for(const m of seq)console.log(k,m);
NODE
  ;;
 scan)
  start=${3:?specify first shard}
  count=${4:?specify number of shards}
  [[ $start =~ ^(0|[1-9][0-9]?)$ && $count =~ ^[1-9][0-9]?$ ]]
  (( count <= 12 && start+count <= 32 ))
  bankcheck
  for ((k=start;k<start+count;k++)); do
   if [[ -e pure1.$k ]]; then echo "Shard $k already exists; choose an unfinished range." >&2; exit 2; fi
  done
  ./ticketslice pure1.bank 24 8 89 0 0 0 0 32 pure1 3 "$start" "$count"
  ;;
 finish)
  bankcheck
  inputs=()
  for ((k=0;k<32;k++)); do
   if [[ ! -f pure1.$k ]]; then echo "Missing shard $k" >&2; exit 2; fi
   inputs+=("pure1.$k")
  done
  sort -u "${inputs[@]}" | sed 's/^0:0:/0:1:/' > pure1.all
  [[ $(wc -l < pure1.all) -eq 1005684 ]]
  ./purecover pure-cycles pure1.all 96 0 > pure1.support
  [[ $(wc -l < pure1.support) -eq 606 ]]
  result=$(./purefill pure-cycles pure1.support 96 0)
  [[ $result == "1 606 15912 4101" ]]
  printf '%s\n' "$result"
  ;;
 *) echo "Unknown action: $action" >&2; exit 2;;
esac
