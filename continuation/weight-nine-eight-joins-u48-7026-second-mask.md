# Literal second-block collisions at U48 root 7026

For fixed T3 first-choice key 0 or 2, a valid second block must occupy cyclic classes disjoint from the literal root block. The normalized-mask DFS rejects a collision before counting a second child. Reconstructing the same classes directly from the pinned bank and census therefore proves a singleton has exact depth counts `1,0,0,0,0,0,0,0,0` whenever the two class sets intersect. This also holds if the block is already rejected by resource feasibility, since no second child is visited in either case.

The Python checker `audit-weight-nine-eight-joins-u48-7026-second-mask.py` checks both SHA-256 pins, literal root and bridge census, filtered bank index, all block resources and class count. It emits only collision-proven singleton rows, leaving noncolliding cases open. Run:

```sh
python3 continuation/audit-weight-nine-eight-joins-u48-7026-second-mask.py bank13q0.tsv census48.txt continuation/weight-nine-eight-joins-u48-7026-second-mask-cases.tsv
```

The input is a headerless TSV (first key, second index); output is the standard second-coverage row without header. It identified 110 collisions in 235 requested gap cases. A separate control manifest selected both endpoints of eight previously exact zero-child intervals per first key; all 32 literal collision rows agree with the zero-child counts of those independent interval replays. The derived file records the collision evidence separately; when consolidating into an exact second ledger, do not add a row already covered by a direct interval. No unrestricted lower-bound claim is made.
