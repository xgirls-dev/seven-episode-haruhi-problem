# C1102: Complete hole-aware packing with as few as one A block

**Authors:** X Girls and Dot, 31 December 2026.

For the 5,901-play, weight-seven, five-long-join, U55, S=0 family with A=[7,8], the minimum rank outside A cannot be 108, 113, 118 or 131. Extend C1096's generic exact-cover checker to four remaining non-A blocks after fixing B, allowing a single A block. The complete resource tuple census is audited independently by pair-sum enumeration of up to four non-A ranks. For every B word and exact resource tuple, enumerate every disjoint relative mask placement and exhaustively branch on a rarest uncovered class or leave it as a hole; the resource totals fix the hole budget. No bridge test or assumption of multiple A blocks is used.

All 1369 resource tuples and 26 B words are checked; the separate literal relabeling and alternate pivot checker agrees on every exclusion and compatible-placement count. No cap is credited. This excludes four B ranks only, not any complete original U55 anchor or new unrestricted bound.
