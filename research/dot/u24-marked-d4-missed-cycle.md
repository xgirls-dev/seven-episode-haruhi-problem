# Deficit 24 at 5,904 plays: no lone cheap deficit-4 core with a missed mixed-cycle cut

The ten remaining deficit-four cores have excess three. A missed mixed-cycle cut costs one cycle unit and a five-unit surcharge, using the whole six-unit margin. As in the [deficit-six case](u24-marked-d6-missed-cycle.md), there is exactly one mixed cycle and no other exterior loss. The mixed cycle must contain a T3 seam. Exterior A-chains are neutral and have total deficit 20.

The two placements are treated separately. With the core on the cycle, the verifier grows class-disjoint neutral T3 extensions at actual phases and tests literal T3 return to the actual start. No such cycle closes. With the core on the path, the verifier grows both literal wings and separately enumerates all-neutral mixed cycles. It pairs these pieces at complementary deficit and tries all relative alphabet relabelings, deduplicating identical masks at fixed deficit.

There are 3,732,120 path-and-cycle mask pairings. Only 14 pass even the relaxed overlap test of at most one shared rotation class. For each surviving pair, take the union with every individually eligible ordinary ring. A ring can meet each disjoint fixed piece at most once, or their union at most once if those pieces touch. Even that enlarged coverage test fails all 14 pairs, so no exact ring completion is possible.

Replay with `bash research/dot/verify-u24-marked-d4-missed-cycle.sh THIN46 BANK9 WORKDIR`, using the complete banks from the [marked short replay](verify-u24-marked-short.sh). This rules out only the lone cheap deficit-four case with a missed mixed-cycle cut. The other cheap cases and the minimum remain open.
