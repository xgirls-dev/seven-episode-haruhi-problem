# High two-odd profile: odd shortfalls (2, 2), even shortfalls (8)

This is an exclusion in the fixed (W=102,V=35), ten-weight-four-link scope with eleven chains, 42 holes and 127 rows. Exactly two chains have odd holes. Their shortfalls are 2, 2. The even-hole chains have nonzero shortfalls 8, and 8 chains of shortfall zero. The unique largest part 8 occurs on a chain of even hole count; defer it. This is not a global length claim.

The two ordinary-run catalogues regenerate the exact zero-link templates for each permitted outer type. The [arithmetic prefilter](residual17-w102-ten-link-profile-arithmetic-pruning.md) is only a necessary completion test on the unused typed multiplicities and possible hole counts. Both independent occupancy passes reproduce the same coarse role-file bytes. At a boundary we keep the ordered triple and the full histories of hole counts and deficits, and quotient only by symbol relabelings that preserve both tests and the connecting overlap. Even and odd hole counts are checked for each chain type, not only by their total.

Unlike the [maximum-five checker](residual17-w102-ten-link-two-odd-max5-index.md), this high-shortfall scan does not need a deferred template catalogue. It enumerates each eligible role pair and independently tries every relative permutation of the seven labels. The connector is a weight-four overlap, so the next row starts with the required ordered three symbols and each ordering of the four remaining symbols is tried. After the right role is fixed, a recursive search in the exact complement chooses every legal row. It checks holes, deficits, the inherited cap on each pertinent row interval, class disjointness, and the exact final triple at an interior split. The endpoint has no required final triple. At split five, a deterministic comparison of the two resource histories keeps at least one orientation under whole-word reversal (both when tied). Thus the six listed split intervals cover all positions of the deferred chain up to reversal.

| Split | Left roles | Right roles | Eligible role pairs | Relative placements tried | Disjoint placements |
|---:|---:|---:|---:|---:|---:|
| 1 | 11 | 3,759 | 9,158 | 46,156,320 | 114,599 |
| 2 | 178 | 9,189 | 134,362 | 677,184,480 | 78,292 |
| 3 | 881 | 10,484 | 657,639 | 3,314,500,560 | 53,867 |
| 4 | 2,566 | 9,382 | 1,548,062 | 7,802,232,480 | 61,685 |
| 5 | 5,704 | 5,704 | 1,013,901 | 5,110,061,040 | 28,416 |
| endpoint | 404 | 1 | 404 | 404 | 404 |

No geometrically valid completion exists in the covered profile. The [certificate](two-odd-high-22even8-certificate.json) pins the role files and every complete interval, and replays every shard with both the packed-mask and the literal-ownership implementations. All recorded counters agree. The [high-shortfall index](residual17-w102-ten-link-two-odd-high-index.md) tracks this separately from the maximum-five and all-even classifications.

## Replay

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-high-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-high-fill.cpp" -o "$w/fill"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/fill" "$w/roles" 8 -203
node "$p/verify-residual17-w102-ten-link-two-odd-high-replay.js" "$p/two-odd-high-22even8-certificate.json" "$w/roles" "$w/chains.txt" "$w/fill"
```

Add `coverage-only` to verify the eight-profile table, role-file digests and contiguous intervals without running the geometry.
