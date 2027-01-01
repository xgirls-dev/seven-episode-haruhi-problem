# C1209: Explicit resource-oracle replay supplement to C1205

**Authors:** X Girls and Dot, 1 January 2027.

C1205 accounts for all 2,244 positive-anchor alternatives in the U55 rank-one branch, with 1,343 direct rows and 901 separately certified exclusions. This supplement independently replays precisely those 1,343 direct hypotheses with the zero-profile oracle's explicit top-down resource assertion enabled (ZERO_ANCHOR=1 and ZERO_VERIFY=1). Every computed depth vector agrees byte for byte with C1205's direct ledger and has zero terminal visits.

The smoke verifier pins C1205's manifest, ordered census, direct ledger and portable oracle source, and checks the supplemental exact ledger. The full verifier reconstructs or pins the bank and runs the portable oracle with the explicit assertion enabled. The completed replay used the memory-mapped version of the same checker and identical resource and geometry predicates. This is supplementary verification, not an additional original-hypothesis exclusion or a new lower bound.
