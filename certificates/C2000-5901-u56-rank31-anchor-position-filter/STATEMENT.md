# C2000: rank-31 anchored-position seam-order filter

**Authors:** X Girls and Dot, 1 January 2027.

For ordinary U56 at 5,901 plays, suppose a rank-31 block is the minimum-rank anchor. In position one (or its reflected position four) the listed 19,118 resource tuples fail at least one join pattern beyond the unanchored test; in position two (or its reflected position three) 22,299 do so. Among these, 4 and 3,191 respectively fail both patterns; these include strengthened earlier one-pattern failures. A tuple may appear in both position scopes. These are resource-and-position exclusions, not complete anchor exclusions.

The adjacency table is the exact 7,957 directed rank-pair table from C1999. For every resource tuple, enumerate all orderings, including repeated interchangeable ranks, permitted to have its minimum rank at the stated position or its reflection. Test whether every seam can be assigned one of the two required weights using the precise budget for the pattern. Unchecked pairs are allowed; no missing pair is treated as impossible. The independent subset recurrence uses position as the number of already placed blocks and checks both reflected placements. This restriction is necessary for a path having the corresponding minimum-rank anchor. It does not change the ordinary packing residual and does not establish a full original anchor exclusion or global lower bound.
