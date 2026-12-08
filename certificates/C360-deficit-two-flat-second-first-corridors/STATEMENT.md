# C360: Six first corridors force a repeated class

In the class-disjoint unmarked eleven-join search with total deficit 24, no long penalty, no rotors and no extra incidence slots, consider first deficit 2 and first loss zero, followed by a second chain with zero deficit and loss. Only first corridor indices 0 and 6 can reach the end of the second chain without repeating a rotation class. The exclusion holds for any continuation requiring class disjointness.

The chain loss formula fixes the first chain at eight A steps and hence nine O runs. Its deficit is the sum of the shortfalls from five in each run. At deficit two there are exactly 45 run words: one run of three or two runs of four. Only `555535555` is class-disjoint. The second chain is necessarily `55555`. Relabeling normalizes the first start to `1234567`.

The checker independently generates all eight length-three corridor targets in the enumerator's ordering. The two chains have 82 total visits. Their distinct class counts by first corridor are `82,54,77,76,77,76,82,54`. A repeated class cannot be removed by extending a path. [C359](../C359-unmarked-eleven-join-first-2-loss-0-flat-second-corridor-0/STATEMENT.md) already eliminates corridor 0 in this eleven-join scope. Only corridor 6 remains at starting deficit 2. Starting deficits 0–1 and the unrestricted bound are unchanged.

Run `sha256sum -c SHA256SUMS && python3 verify.py`.
