# High two-odd profile: odd shortfalls (2, 8), even shortfalls (2)

This is an exclusion in the fixed (W=102,V=35), ten-weight-four-link scope with eleven chains, 42 holes and 127 rows. Exactly two chains have odd holes. Their shortfalls are 2, 8. The even-hole chains have nonzero shortfalls 2, and 8 chains of shortfall zero. The unique largest part 8 occurs on a chain of odd hole count; defer it. This is not a global length claim.

The two ordinary-run catalogues regenerate the exact zero-link templates for each permitted outer type. The [arithmetic prefilter](residual17-w102-ten-link-profile-arithmetic-pruning.md) is only a necessary completion test on the unused typed multiplicities and possible hole counts. Both independent occupancy passes reproduce the same coarse role-file bytes. At a boundary we keep the ordered triple and the full histories of hole counts and deficits, and quotient only by symbol relabelings that preserve both tests and the connecting overlap. Even and odd hole counts are checked for each chain type, not only by their total.

Unlike the [maximum-five checker](residual17-w102-ten-link-two-odd-max5-index.md), this high-shortfall scan does not need a deferred template catalogue. It enumerates each eligible role pair and independently tries every relative permutation of the seven labels. The connector is a weight-four overlap, so the next row starts with the required ordered three symbols and each ordering of the four remaining symbols is tried. After the right role is fixed, a recursive search in the exact complement chooses every legal row. It checks holes, deficits, the inherited cap on each pertinent row interval, class disjointness, and the exact final triple at an interior split. The endpoint has no required final triple. At split five, a deterministic comparison of the two resource histories keeps at least one orientation under whole-word reversal (both when tied). Thus the six listed split intervals cover all positions of the deferred chain up to reversal.

| Split | Left roles | Right roles | Eligible role pairs | Relative placements tried | Disjoint placements |
|---:|---:|---:|---:|---:|---:|
| 1 | 49 | 20,608 | 69,065 | 348,087,600 | 678,335 |
| 2 | 975 | 45,474 | 766,285 | 3,862,076,400 | 471,057 |
| 3 | 5,359 | 53,742 | 3,706,615 | 18,681,339,600 | 335,987 |
| 4 | 15,887 | 48,951 | 8,878,347 | 44,746,868,880 | 336,164 |
| 5 | 32,763 | 32,763 | 5,999,456 | 30,237,258,240 | 137,036 |
| endpoint | 2,536 | 1 | 2,482 | 2,482 | 2,482 |

No geometrically valid completion exists in the covered profile. The [certificate](two-odd-high-282-certificate.json) pins the role files and every complete interval, and replays every shard with both the packed-mask and the literal-ownership implementations. All recorded counters agree. The [high-shortfall index](residual17-w102-ten-link-two-odd-high-index.md) tracks this separately from the maximum-five and all-even classifications.

## Replay

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-high-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-high-fill.cpp" -o "$w/fill"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/fill" "$w/roles" 8 -204
node "$p/verify-residual17-w102-ten-link-two-odd-high-replay.js" "$p/two-odd-high-282-certificate.json" "$w/roles" "$w/chains.txt" "$w/fill"
```

Add `coverage-only` to verify the eight-profile table, role-file digests and contiguous intervals without running the geometry.
