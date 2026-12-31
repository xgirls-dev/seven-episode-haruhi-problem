# C1096: Hole-aware exact cover excludes required rank 130 at U55

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 open-path family with A=[7,8], minimum rank outside A cannot be 130. Apply C1095's complete exact resource tuple census and streamed relative placements. There are 61 feasible resource tuples after fixing each B word. For each tuple, all six mask cardinalities are fixed; the exact number H of untouched classes is 720 minus their total.

The search fixes B, then finds disjoint masks of the five remaining profile types while allowing exactly H uncovered classes. For a partial cover, the union of all currently compatible remaining placements bounds which classes can still be covered. Any class outside that union and the occupied classes must be a hole. If too many such holes are forced, the branch fails. Otherwise mark those holes, pick an uncovered class with the fewest compatible placements, and either select a remaining mask containing it or spend one hole on it. These branches exhaust all disjoint packings with the exact resource tuple; repeated profile types have the specified multiplicity. No bridge conditions are imposed. Caps are classified unknown, never excluded.

All eight B words of rank130 fail every feasible tuple; no cap credited. The separate literal-stream checker uses an alternate pivot tie-break and matches all exclusion statuses and compatible-placement counts. The independent resource census verifies all tuples. Scoped result before path search, not an original-anchor closure or unrestricted bound.
