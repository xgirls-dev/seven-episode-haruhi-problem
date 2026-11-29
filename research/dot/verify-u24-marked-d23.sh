#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
thin=$(realpath "${1:?supply complete thin46.tsv from verify-u24-marked-whole.sh}")
mkdir -p -- "${2:?supply a working directory}"
cd -- "$2"
echo "ba1f18fe01ce3bc5fd001e53bc0f6ade74fd7fc4c41537a2c5b4d6f39d299cc8  $thin" | sha256sum -c -
"${CXX:-g++}" -O3 -std=c++20 "$src/verify-u24-marked-thin57.cpp" -o thin57
HARUHI_GOALS=23 ./thin57 "$thin" 24 858 0 0 1 4 > cap53.tsv 2> cap53.log
grep -Fx 'core 23 visits 187 tests 38397 spellings 0' cap53.log
[[ ! -s cap53.tsv ]]
HARUHI_GOALS=23 ./thin57 "$thin" 24 858 0 0 1 3 > control54.tsv 2> control54.log
awk -F: '$1!=23 || $2!=8 {bad++} END{exit (NR!=88||bad)}' control54.tsv
[[ $(sort control54.tsv | sha256sum | cut -d' ' -f1) == b4968730dc63413e55e4b575ac50a237ed6f5a8a402c7c6149589a9b1f0552c8 ]]
echo 'No deficit-23 special component with charge at most 53.'
