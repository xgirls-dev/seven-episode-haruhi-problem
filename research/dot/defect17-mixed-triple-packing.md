# Three capped components that cannot pack together

The [earlier mixed screens](defect17-three-link-packing.md) include pair rules. Here the three pairs can each attain their caps in separate placements, but a joint placement of all three is impossible.

The [frozen test list](defect17-mixed-triple-scopes.json) contains 588 triples of component types. A type is encoded as 64 times its link count plus its holes. The first selection pairs one two-link component with two link-free components. The second selection prioritizes types that occur in surviving high-weight profiles with no spare cap value. The ranking only selects tests; the exclusions do not assume it is complete.

For each of the forty types in the list, regenerate all capped footprints by the recursive last-link construction. Retain the actual right boundary until the component is complete, then deduplicate by circular-class footprint. Fix the largest footprint's alphabet frame. For each normalized footprint combination, enumerate the 5,040 relative relabelings of each of the two other footprints that avoid the anchor. Check all admissible pairs of relabelings for overlap. For a negative result, replay using explicit class marks for the second placement and independently filter the third placement's live relabelings. This distinguishes a genuinely three-way obstruction from an already impossible pair.

Of the 588 tests, 89 pass all three separate pair tests and 60 of those fail the joint test. The two modes agree on all 60 exclusions, covering 4,291 normalized negative footprint combinations and 8,117 admissible second placements in the literal replay.

Each exclusion contributes an inequality requiring at least one unit of combined shortfall among its three capped components. The exact deficit solver retains the previous constraint families. The mixed profile vector changes from [304332,472756,213260,16480] to [304267,472440,212811,16332], a reduction of 978. All removals are at retained weight at least 91.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-mixed-triple-packing.cpp -o /tmp/haruhi-mixed-triples
node research/dot/verify-defect17-mixed-triple-packing.js capD.txt capD_r.txt /tmp/haruhi-mixed-triples /tmp/haruhi-mixed-triples-input.txt
```

Append `rules-only` to verify just the input catalogues and geometry. This is a tightening of the mixed relaxation. It does not rule out a full playlist length; the unrestricted range remains 5,901–5,905.
