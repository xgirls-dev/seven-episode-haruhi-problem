# Giant ring with two permitted final symbols: a 120-row cover audit

Scope: the [cost-137, W88/V38 giant-ring residual](residual15-giant-ring.md) with the 52-class tail and five full rows in the open kernel. The ring contains the 638 classes absent from the kernel and one borrowed class, and uses exactly 120 weight-3 joins. In this audit each owned entry may end in either of two specified symbols. The borrowed entry may end in any symbol. This is a necessary-condition scan, not a complete ring search.

## Reproduce

```sh
node research/dot/verify-residual15-two-symbol-cover.js
```

The script reconstructs the unique normalized 52-class suffix and all 24 ordered open kernels. Two have a strict free-end reorder. The other 22 group into 11 exact masks of 82 classes, two ordered kernels per mask. The tests below depend only on the mask and the physical borrowed entry, so grouping is exact. Geometric slot or literal checks must still distinguish the two ordered kernels.

For each exact mask, each unordered symbol pair and each of the 574 borrowed entries, include the two owned phases per class and the fixed borrowed phase. Use only legal weight-2/3 joins.

1. Reject if the borrow cannot have both a predecessor and a successor, or if its strongly connected component misses an owned class. Any single legal ring lies in that component.
2. In the remaining graph, take a bipartite graph of classes: a left-to-right edge is available if any retained phase join realizes it. A true ring yields a perfect matching. Iterate phase removals at missing in/out degree or when both neighbors must be the same class (impossible in a simple 639-class cycle). If all surviving joins force a class to use the same predecessor or successor class, remove joins contradicting that requirement. Retest the class matching.
3. Use only the surviving weight-2 joins in the **physical phase graph**. Its weak components are segments of the weight-2 rotation orbits, including intact orbits. Each actual row lies in one segment: it cannot cross from one segment into another until it uses a weight-3 join. Even an intact occupied orbit takes at least one row; no free disconnected weight-2 cycles are counted as legal rows. A ring has exactly 120 rows, so there can be at most 120 occupied segments.

Step 3 is an exact relaxation of the row budget. Mark segments required by a class with only one live phase (including the fixed borrow). Remove classes already covered by those segments. Each remaining class has two phase choices in different color partitions and is an edge between its two possible segments. The occupied segments form a vertex cover of this bipartite graph. A matching of size (m) witnesses at least (m) additional segments, since its edges are vertex-disjoint. Thus the number of mandatory segments plus (m) is a lower bound on rows. The verifier checks the matching witness, and the bound does not assume that a surviving segment can be filled as a single row. With two phases per class this bound equals the minimum number of segments that can be covered, by bipartite matching/vertex-cover duality. As a separate check, 512 small induced instances agreed with exhaustive phase selection on this relaxed quantity.

## Result

Counts below use the 11 distinct masks rather than the 22 ordered kernels.

| Outcome | Mask, symbol pair and borrowed entry choices |
|---|---:|
| Tested | 132594 |
| Borrow has no predecessor or successor | 98302 |
| Borrow's component misses a class | 22641 |
| Class matching fails before phase propagation | 505 |
| Forced-neighbor propagation fails | 1099 |
| Class matching fails after propagation | 8 |
| Segment cover requires more than 120 rows | 5409 |
| Passes all these necessary conditions | 4630 |

Of the 11,651 choices that pass the degree and SCC tests, 7,021 fail these stronger checks. The row budget supplies 5,409 of those exclusions. Every mask still has 370–455 survivors. Those survivors have not been glued into a cycle or checked against the physical borrowed slot. This does not rule out the two-symbol subcase, the unrestricted giant ring, or any playlist length.

The cover certificates can also be reused as search cuts: after a phase or join is fixed, recompute the available weight-2 segments from that branch's domains. Exceeding 120 still excludes the branch. A tight cover of 120 leaves no spare rows for any occupied segment to split.
