# No seven-long-join path at weight nine and 5,901 plays

**Scope.** At 5,901 plays, the exact corridor decomposition of a shortest word cannot simultaneously have long-join weight W = 9 and seven long joins. The weight counts a length-j join as j−2. This does not exclude other join counts at weight nine, or lower weights. The unrestricted interval remains 5,901–5,905.

[C984](../C984-5901-long-join-weight/STATEMENT.md) and [C985](../C985-5901-seven-long-joins/STATEMENT.md) reduce this case to corridor deficit U = 47 or 48. The seven-join multisets are five T3 and two T4, or six T3 and one T5. The single open path has eight mutually class-disjoint blocks. The surplus parameter S is zero, so it has no extra repeated rotation-class slots beyond the prescribed q endpoint mergers. Total block excess is U−40, and at most 48−U q seams are available. Only ordinary rings may remain outside the path. We test necessary open-path conditions, without using an exterior-ring filter.

## Normalization and pruning

An ordinary strand has between zero and five moves. Individual block spellings come from the [complete corridor-block bank](../corridor-blocks/STATEMENT.md), here regenerated through excess seven and eight. Filter out repeat charges and block resources that exceed the total. The final admissible spelling lists before orientation have 2,853 and 6,793 possible first blocks, respectively.

For a good state reverse its six known symbols while keeping the missing symbol in the last position. The code checks this reflection on all 5,040 states, all O/A/B/q moves, the rotation-class equivalence relation, and each join edge, with edge direction reversed. Reversing the path next reverses the lengths in every strand list, and relabeling restores the identity starting state. This preserves deficit, excess, seam count, and distinctness of the counted classes.

Rank each profile (deficit, excess, number of q seams) by its spelling multiplicity, breaking ties lexicographically. In at least one orientation the first block's rank is no higher than the last block's rank. We keep ties. A resource-only table records the greatest achievable final rank in each remaining resource cell. Rejection by this table cannot remove a valid oriented path. An independent resource census by pairs of end profiles and six exact interior profiles reproduces the complete ordered list of admitted first spellings: 187 at U=47, and 309 at U=48.

For each prefix the search tries each remaining join type and every spelling that can complete the resource profile. As in the [exact corridor construction](../../research/dot/README.md#november-28-2026-exact-corridor-accounting), an actual corridor's intermediate six-symbol windows are all bad. The checker keeps every good target satisfying that condition, without needing a separate minimal-overlap assumption. It obtains 8, 44 and 296 endpoints at lengths three through five; both endpoint generators agree. Each block is walked to build its class mask in the actual phase. The checker tests mask intersections, merging just the q endpoint class. Completion would require exactly eight blocks, seven joins, and the exact deficit and excess, with q not exceeding its cap.

Both join multisets exhaust all 187 oriented starts at deficit 47 and all 309 at deficit 48, with zero complete paths, before any exterior-ring check.

## Replay

Use `python3 certificates/C986-5901-weight-nine-seven-joins/verify.py` in an LF checkout. It verifies sources, regenerates both banks, checks the independent root census, and replays both join patterns at each deficit. The captured deficit-48 computation reused only fully completed root prefixes from capped jobs. The replay uses the exact nonoverlapping ranges in results.json, does not use the original logs, and checks per-root counters against their recorded digests. The ranges must account for every admitted root in exact order and report zero complete paths. The `--smoke` mode checks the census, the marked positive control, and the un-oriented U=44 control against the prior literal replay. Full replay uses no search cap and can take several minutes.
