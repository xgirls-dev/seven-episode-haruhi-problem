# Weight seven, four long joins, U=59 (5,901 plays)

At U59, C+q+7S=1, so S=0 and q≤1. The five class-disjoint blocks have exact deficit 59 and excess 14. The three join patterns remain as in C1007.

The [profile generator](w7d4-profiles.patch) is an extension of the monotone q-cap generator: it counts each retained profile without writing large full banks, then can emit only the eligible profiles identified by [independent resource convolution](eligible-profiles.py). At cap 13 q≤2 the complete profile counts agree with the prior full bank, and the eligible spelling stream matches byte for byte (72,773 rows, SHA-256 edd7cac4ac4f0c2b7277f604ec97630ec1453462c87b21d0e1bd300b21d65d9d). The [eligible-bank solver](w7d4-eligible-u59.patch) reproduces the entire C1007 ordered census and direct pattern0 roots [0,2).

At cap 14 q≤1/r=0 the census has 55,458,988 spellings across 623 profiles; the [profile census](profiles14-q1.tsv) SHA-256 is a98bbcc9174a16671ded8cc00b9bc1bab8e0b30f226c627808825730f0b0d65a. The [eligible profile list](eligible59.txt) yields 246 profiles and 181,547 spellings, SHA-256 0329d8b1bdb0e1bf56c6c59cbd7e141ff123dcc2a98f8257511f71c31889e1de. The [independent census](audit-w7d4-census59.py) reconciles every eligible profile count and the ordered 2,093 normalized roots, matching C++. Census SHA-256 780b2265576c231291e38b86855eccccbe8f08dec074db176226a66981ced73b.

The [first pattern ledger](weight-seven-four-joins-u59-pattern0-roots.tsv) contains 1,871 of 2,093 exact exclusions. 24 roots capped; interrupted at root 1895. Capped and partial roots receive no credit. Other patterns remain. Overall length bounds unchanged.

The final targeted replays covered the outstanding root-pattern pairs without crediting interrupted/capped searches. All 6,279 root-pattern rows match the exact pinned census and have zero terminal paths. [C1008](../certificates/C1008-5901-weight-seven-four-joins-u59/STATEMENT.md) closes U59; only U60 remains here. Overall bounds unchanged.
