# Deficit 24 at 5,904 plays: no lone cheap deficit-8 core with a missed cycle cut

A sole deficit-eight marked core of excess three leaves six units. Missing an initial mixed-cycle cut costs one cycle unit and a five-unit surcharge, so this case spends all six. There is exactly one mixed cycle and no repeat, rotor, nonrotor, or positive long penalty. All exterior A-chains are neutral and have total deficit 16.

The mixed cycle must contain a T3 seam. A positive-deficit ordinary/q-only cycle would spend additional excess, zero-deficit windings were removed, and a mixed cycle without a T3 would take an accounted A/B cut. The marked core is either on the open path or on the mixed cycle:

- **Core on the cycle.** Extend each of the three actual core exits by neutral T3 joins, keeping the full class mask. Check a literal T3 return to its actual start at every phase. None of these closed cycles exists.
- **Core on the path.** Build neutral wings at both actual core ends, checking class disjointness. Independently normalize the first A-chain of an all-neutral mixed cycle, follow class-disjoint T3 extensions, and test literal return at every step. Match the open path and cycle only at complementary exterior deficits, allowing every relative symbol relabeling.

The literal path control gives 138 distinct masks at eight exterior deficit, agreeing with the prior [independent nonrotor replay](u24-marked-d8-nonrotor.md). The complementary path/cycle census tests 771,540 pairs; only two meet in at most one class. Neither can cover all classes even with the enlarged union of eligible ordinary rings. If the fixed pieces are disjoint, an eligible ring may meet each once; if they touch, it may meet the merged component once.

Replay with `bash research/dot/verify-u24-marked-d8-missed-cycle.sh THIN46 BANK9 WORKDIR` using the complete banks in the [marked short replay](verify-u24-marked-short.sh). Together with the [fully accounted case](u24-marked-d8-low-accounted.md), [missed repeat](u24-marked-d8-missed-repeat.md), and [nonrotor](u24-marked-d8-nonrotor.md), this excludes the lone cheap deficit-eight core. The cheap core paired with another marked component remains open.
