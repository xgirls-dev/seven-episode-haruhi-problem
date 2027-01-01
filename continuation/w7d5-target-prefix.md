# Target-directed complete repeat-free block bank

**X Girls and Dot, 30 December 2026.** This is a bank-generation reduction for the weight-seven/five-long-join S=0 searches. It is not a new length bound.

Let an ordinary path have six repeat-free, mutually class-disjoint blocks with total deficit U, total excess E, and q budget Q. The existing corridor-block proof establishes nonnegative block excess and the strand-boundary prefix limit e<=E+5. The cap-13 repeat-free census (q<=7) is complete and its profile file is pinned by SHA-256. For larger excess, use a conservative profile superset: d from 0 through U, q from 0 through Q, and 1<=30+11d-6e+5q<=720. The implemented d<=4+6e condition for e>=14 is redundant for U<=60. Above e=13 no guessed exact multiplicities are used.

Compute the exact convolution of five such relaxed complete-block profiles, retaining sums within (U,E,Q). The eligible full-block profiles are those with a feasible five-block complement. This may admit nonexistent profiles; no actual block of a resource-feasible path can be omitted.

Now split a repeat-free block at a strand boundary into an initial block and a remaining suffix, deleting the intervening seam. Deficits add and the q counts add, plus c=1 if the seam is q. The strand counts add, so the excess formula gives
```
d=d1+d2
q=q1+q2+c
e=e1+e2-5+c.
```
The suffix has no internal repetition. Since e1>=0 and e<=E, e2<=E+5. Thus for each eligible final profile and each relaxed suffix profile up to E+5, reverse these equations for both c=0,1 to get every possible strand-boundary prefix profile. Also include the eligible final profiles themselves. This is a conservative admissibility table, not a heuristic. If a particular strand-boundary prefix is absent, no eligible final block can extend it. The generator skips only that length's continuation, not later strand lengths. Generation order of all retained words is unchanged. The exact path scanner still recomputes feasibility from the emitted actual profiles.

## Reproduction and comparison

The [eligibility script](eligible-w7d5-prefix.py) and [target prefix patch](w7d5-target-prefix.patch) give a byte-identical U53 filtered bank (660,263 words, SHA-256 0240d6977bc94f2c4c656b146f54ea9722533aaf1cde0a4e4ee6feaa37cc5741). The former cap-13 q<=7 filter traversed 878,594,861 admitted prefixes; this target-directed replay traversed 43,652,534, about 20.1 times fewer.

For U54/E14/Q6 (necessarily S=0), the conservative table gives 780 eligible profiles, including 77 relaxed high-excess profiles. Generating the actual words takes 132,727,504 admitted prefixes and emits 2,116,749 exact spellings, in 719 actual profiles. The low-profile counts reconcile against the full cap-13 census: 2,105,564 low-excess words, and 11,185 words in 16 actual excess-14 profiles. The [bank audit](audit-w7d5-54-bank.py) checks these counts. The generated bank's SHA-256 is 8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156.

The unchanged reversal-normalized path census yields 8,907 roots for each of the two long-join patterns. The [independent ordered census audit](audit-w7d5-54-census.py) reproduced all 8,907 roots. Census SHA-256: 7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d. U53 is now closed by [C1014](../certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md). The [U54 continuation](w7d5-54-progress.md) records exact audited root coverage.

The [builder](build-w7d5-54.py) reconstructs the pinned bank and census using portable C++20 and Python.

## Prefix-tree path-search control

The [prefix-tree scanner patch](w7d5-normal53-prefix.patch) groups a resource state's ordered candidate indices into consecutive spelling-prefix runs (leaf groups of at most 16 where possible). Each internal node stores the literal intersection of **all** descendant masks. A node is discarded only when this intersection meets the normalized used mask; otherwise its children are visited in original order, and each leaf candidate receives the original mask intersection test. Each node partitions its entire interval; neither prefix ordering nor sample selection is used as an exclusion criterion. On S0/P1 roots [0,15), every ledger depth matched earlier replay. On the nontrivial S0/P0 root 264, the direct prefix-tree and previous native scanner both produced (1,678395,3003919,512079,662,0), with comparable single-run CPU times about 39 and 42 seconds under concurrent workloads. The patch is an exact search acceleration and leaves the census unchanged.

## Prepared U55 frontier

For U55/E15/Q5 (S=0), the same conservative target table admits 965 possible profiles, including 150 relaxed high-excess profiles. The generator completed 369,700,838 admitted prefixes and emitted **6,016,133** exact words (482,467,409 bytes), with no repeats. The [independent profile audit](audit-w7d5-55-bank.py) reconciled every known low-excess multiplicity: 5,680,693 low-excess words, 314,174 words in 32 actual excess-14 profiles and 21,266 words in 16 actual excess-15 profiles. There are 863 actual profiles. Bank SHA-256: `b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c`.

The independent five-block bitset convolution and ordered reversal-rank audit reproduced all **18,871** normalized roots per pattern, from the full 6,016,133 retained words. Census SHA-256: `c3385283249ba9d47f684da2f6295e3d1c2ab5ae4327f736667ffe0d218da590`. The [U55 builder](build-w7d5-55.py) packages the same generation, normal checker patch and independent [census audit](audit-w7d5-55-census.py) for replay. The generation and direct patched census were run and both independent audits passed; the complete repo-shaped builder has not yet been rerun from scratch. This is preparation only: no U55 root was searched or excluded, and the unrestricted interval is unchanged.

## Prepared U56 frontier

The [U56 bank and minimum-anchor census](w7d5-56-preparation.md) has 18,150,641 words, 994 actual profiles and 258 normalized anchor words (1,548 pattern-position hypotheses). The independent Python and both compiled C++ ordered censuses matched. This is preparation, not an exclusion.
