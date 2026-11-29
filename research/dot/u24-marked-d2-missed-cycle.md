# Deficit 24 at 5,904 plays: no lone cheap deficit-2 core with a missed mixed-cycle cut

This treats the four deficit-two core forms of excess three. As in the [deficit-four replay](u24-marked-d4-missed-cycle.md), the one missed mixed cycle costs one unit plus a surcharge of five. It uses the entire remaining margin. Thus all exterior A-chains are neutral, their total deficit is 22, and the mixed cycle must have a T3 seam.

There are two placements. When the core lies on the cycle, the verifier grows class-disjoint neutral T3 extensions at the actual exit phase and checks a literal T3 return to the start. No such closure exists. When the core lies on the path, it grows both wings and independently enumerates the all-neutral closed mixed cycle. The two pieces are matched at complementary exterior deficits, allowing every relative symbol relabeling. Mask deduplication at fixed deficit preserves the overlap test.

With the core on the open path there are 3,568,320 path/cycle pairings. Every one shares at least two rotation classes, so all fail even the relaxed check allowing one shared class. Neither placement reaches ring assignment.

Replay with `bash research/dot/verify-u24-marked-d2-missed-cycle.sh THIN46 BANK9 WORKDIR` using the banks from the [marked short replay](verify-u24-marked-short.sh). This is a bounded exclusion for one cheap deficit-two case only, not a proof of optimality.
