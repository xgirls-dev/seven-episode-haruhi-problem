# A 5,901-play candidate needs corridor deficit at least 41

**Claim.** In the exact corridor decomposition of a shortest seven-symbol
superpermutation of length at most 5,901, the corridor deficit is $U\ge41$.
This excludes a deficit, not a length. The unrestricted 5,901–5,905
interval is unchanged.

At length 5,901 put $R=L-5046=855$ and $E=U-30$. The
[5,901 cutoff](../corridor-5901-u40/STATEMENT.md) already excludes
$U<40$. This work excludes precisely $U=40,E=10$. To phrase the result
as a bound for length at most 5,901, use the existing [5,901 lower
bound](https://github.com/jhalfar/superpermutations/tree/507371d10375cd0906c3b0c0033f22a81136dd7b/proofs/n7_5901)
to rule out shorter lengths.

## Longer joins

After cutting the open path at all long joins, an additional length
unit beyond three costs five units of excess. Opening a cycle at a
length-four or longer join already costs at least eleven. At $E=10$
there cannot be a length-six join. One length-five join or two
length-four joins would spend all ten excess units. The exact budget
is $U+C+q+7S+6T_3+12T_4+18T_5+24T_6=102$. At $U=40$ these cases each
allow at most nine blocks in the path. The three zero-cost blocks
have deficits $0,2,4$, so the total deficit would be at most 36.

With exactly one length-four join, five excess units remain. An
exceptional cycle or extra incidence rank costs at least six, so all
path blocks are mutually class-disjoint, and the exterior contains only
ordinary rings and rotors. The cap-five bank is exhaustive for the
blocks. Reserving the length-four join's extra six capacity units
leaves at most ten blocks. With score $4(d-e)-13$, the final score is
at least $4(40-5)-13\cdot10=10$; the last-minimum anchor and the
right-turn bound apply. The one-length-four enumerator rejects all
3,046 bank anchors, finding zero budget-admissible paths. An alternate
score coefficient of nine agrees.

## All joins of length three

At total excess ten, an exceptional cycle and an extra rank unit
cannot coexist, and at most one of either is possible. In either
case $S\ge1$, so $q+6D\le55$ when $U=40$. The
[excess-nine reduction](../corridor-rank-nine/STATEMENT.md) identifies
the exceptional classes; the residual cap is now four. An O/q cycle
of deficit two can have one length-three strand or two length-four
strands. A direct normalized closure check finds none. Opening an
A/B cycle now allows block cost nine, adding three literal A
closures at deficit eight. Opening a T3 cycle allows block excess at
most four. With the updated finite bank, the residual test admits
265,440 exceptional T3 path–cycle pairs; none passes the initial
support check. The two rank cases and the O/q and A/B cases yield
zero budget admissions.

It remains to check mutually class-disjoint blocks on the open path,
ordinary rings, and possibly rotors. Repetitions within one block are
still charged by the bank. The cap-ten bank has 1,180,617 normalized
spellings. A shared operation trie stores the least block cost
reachable below each node; this is a representation change, not
another assumption about paths.

At each prefix, the scalar filter ignores order and geometry and
lower-bounds the cost of completing its remaining deficit/excess.
Each new block costs $6+q+7r$ in capacity; each excess unit left after
buying the new blocks costs seven for a rotor. A min-cost table over
the bank profiles handles this bound. A block with zero deficit and
zero excess can never decrease the minimum, so omitting it from the
table is safe; it remains available in the actual search. The
ordinary-ring count is nonnegative. The original last-minimum anchor
argument uses score $4(d-e)-10$ (at most 11 blocks); the lower bound
on the score at the right turn is not imposed on partial left
extensions. All 1,180,617 anchor entries were completed. No path fit
the budget, so no exact-fill step is needed.

## Reproduce

From an LF checkout with Python 3 and a GNU-compatible C++20 compiler:

```sh
(cd certificates/C973-corridor-5901-u41 && sha256sum -c SHA256SUMS)
python -B certificates/C973-corridor-5901-u41/verify.py
```

This is a computer-assisted result. The T3-only search runs a full
census with no time or node limit; on a single core it can take tens
of minutes. The recorded run used disjoint [checkpoint ranges](t3-checkpoints.tsv).
The first 10,000 anchors used the equivalent shared trie without the
scalar filter, so the diagnostic prefix counters are not directly
comparable to the uninterrupted scalar-filtered replay.
