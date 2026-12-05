# First-interior (4,42) checkpoint, December 5, 2026 UTC

This checkpoint is confined to the [first-interior (4,42) case](residual17-w102-315-interior-4-42.md) in the cost-137 W102/V35 slice. It does not change the unrestricted 5,901–5,905 interval.

| Disposition | Original orbits | Normalized placements |
|---|---:|---:|
| Reachability exclusion | 4,281 | 547,968 |
| Direct single-row integer certificates | 283 | 36,224 |
| Conditioned certificates after two forced rows | 44 | 5,632 |
| Open, lower-threshold attempt inconclusive | 46 | 5,888 |
| Open, not yet tested by either phase certificate | 1,096 | 140,288 |
| **Total** | **5,750** | **736,000** |

The 44 conditioned exclusions are the complete union of two earlier batches of 15 and 29 orbits for which the first single-row check did not give a certificate. Each orbit has two forced singleton rows at the start of the reverse walk. Removing those rows leaves 72 rows and 400 classes, with two or three possible starting phases. We checked all 125 such starts using 64 single-row certificates and 61 disjoint two-row certificates. An original orbit is counted only after every starting phase is excluded. All 44 orbits were excluded.

The last two rows of the table are still open. The 46 inconclusive states failed to produce an exact certificate in the bounded threshold attempt; that is neither an exclusion nor evidence of a valid playlist.

**Public replay scope:** The [reachability verifier](residual17-w102-315-interior-4-42.md#replay-the-reachability-exclusion) covers 547,968 placements. The [optimizer-free conditioned sample](residual17-w102-315-interior-4-42-conditioned-sample.md#replay-without-an-optimizer) includes both certificates for one of the 44 orbits (128 placements). This status note does not add the other precomputed weights.
