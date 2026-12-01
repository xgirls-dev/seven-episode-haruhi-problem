#!/bin/sh
set -eu
if [ "$#" -ne 6 ]; then
 echo "Usage: sh REBUILD.sh OUTER_GRID BUILDER REDUCER ROLE_DIR GAP STEP" >&2
 exit 2
fi
grid="$1"; build="$2"; reduce="$3"; dir="$4"; gap="$5"; step="$6"
test ! -e "$dir"
mkdir -p "$dir"
"$build" "$grid" "$dir/coarse" bits 0 "$gap" "$step" 10 > "$dir/coarse-bits"
HARUHI_COMPARE_PACKED=1 "$build" "$grid" "$dir/coarse" literal 0 "$gap" "$step" 10 > "$dir/coarse-literal"
cmp "$dir/coarse-bits" "$dir/coarse-literal"
for s in 1 2 3 4 5 10;do
 p="$dir/$s.bin"
 test ! -e "$p"
 HARUHI_FILL_LOAD_ROLES=1 HARUHI_FILL_BOUNDARY_ROLE=1 HARUHI_FILL_QUOTIENT_COUNTS=1 HARUHI_FILL_EXPORT_ROLES="$p" "$reduce" "$dir/coarse/$s.bin" "$gap" "$step" "$s" 0 0 > "$p.counts"
 cat "$p.counts"
 rm -- "$dir/coarse/$s.bin"
done
rmdir "$dir/coarse"
