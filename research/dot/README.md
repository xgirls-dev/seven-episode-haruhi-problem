# Dot chat research log

These are bounded checks and working lemmas, not a new upper or lower bound. The shortest verified word here is still 5,905 plays, and the unrestricted minimum remains open.

## November 28, 2026: one replaced path segment

I looked for a 5,904-play word made from a modified archived record path and ordinary six-cycles only. Unlike a shortcut that must preserve the path's original classes, this test allowed the replacement to lose and gain classes. It also allowed bridges that were as long as, or longer than, the segment they replaced.

Inputs: the 34 distinct words in [record-open-paths.txt](../../continuation/record-open-paths.txt). Each input was treated as a path of six-symbol states. For all ordered pairs of positions on each path:

1. Replace the intervening subpath with every bridge of length 1 through 9. For length \(k\le6\), the source suffix and target prefix must overlap in \(6-k\) symbols, and the appended symbols are then determined. For \(k>6\), enumerate all \(7^{k-6}\) free initial symbols before appending the six-symbol target.
2. Keep only simple paths and bridges with no permutation arc. Count the distinct mandatory rotation classes visited on the resulting path, without assuming that its original classes survive.
3. With \(p\) path arcs and \(a\) distinct classes, the available ordinary six-cycle slots are \(q=\lfloor(858-p)/6\rfloor\). Connectivity requires \(a+5q\ge720\): each ordinary cycle in an order of attachment from the path meets a class already covered, so it adds at most five classes.

**Result:** no single replacement passed the class budget. A separate check of proper contiguous subpaths with distinct-letter endpoints also found none. No exact-cover calls were needed. This is a bounded exploratory computation, not a checked certificate. It does not cover multiple edits, replacement bridges longer than nine arcs, nonsimple paths, or exceptional-cycle fills.

## November 28, 2026: endpoint bridge lemma

Build the directed multigraph of six-symbol states and seven-symbol windows. Designate one occurrence of each of the 5,040 permutation arcs as required and call every other arc optional. Keep parallel arc occurrences distinct when testing undirected bridges.

**Lemma.** In an optimal word with distinct initial and terminal states \(s,t\), every optional arc leaving \(s\) or entering \(t\) is an undirected bridge. In fact, the optional graph has exactly one outgoing and no incoming arc at \(s\), and exactly one incoming and no outgoing arc at \(t\).

**Proof.** If deleting an optional arc \(s\to u\) does not disconnect the underlying graph, the resulting directed graph has the degree imbalances of a trail from \(u\) to \(t\), or is balanced when \(u=t\). The Euler trail or circuit spells a word shorter by one symbol and still contains all required arcs. Deleting an optional arc entering \(t\) is symmetric. Every bridge separates \(s\) from \(t\): the net flow across its cut is one, so its two sides cannot both have zero total imbalance. Thus all bridges lie on the path between the endpoint components in the tree obtained by contracting the nonbridge edges, and at most one bridge is incident to each endpoint vertex. Required arcs are balanced in aggregate, so the optional degrees differ by one at the endpoints. This gives the claimed degrees. If \(s=t\) and an optional arc exists, the graph is balanced and has no bridge, so deleting that optional arc also shortens the word. Distinct optimal endpoints therefore cannot belong to the same mandatory rotation class, since the required seven-cycle would join them without the bridge.

**Checks.** In all 98 [catalogue words](../sol/delivery/catalogue.txt), the unique optional arc leaving the start and the unique optional arc entering the end are both bridges. In the [5,905 witness](../../witness/teodorescu-5905.txt), the graph has 463 bridges; each endpoint bridge separates one mandatory class from the other 719. The older [5,906 word](https://superpermutations.com/w/W-0014) also passes the endpoint test, so this deletion rule does not shorten it.

## November 28, 2026: ordinary-cycle loop budget

Fix an open path and any exceptional cycles. Contract the \(b\) connected components of these fixed pieces after identifying mandatory rotation classes. Keep the \(m\) uncovered classes as separate vertices. For each selected ordinary six-cycle, add a vertex with six links, one per class it meets, retaining parallel links after contraction. If \(k\) ordinary cycles give a connected completion, the number of independent loops in this incidence multigraph is
\[
6k - (m+b+k) + 1 = 5k-m-(b-1).
\]
The loop count cannot decrease as cycles are added. At zero budget, any partial choice that already creates a loop is impossible, including a cycle that touches two classes in one fixed component.

An independent enumeration over the 840 ordinary six-cycles gave the following numbers of unordered pairs: 339,780 share zero classes; 10,080 share one; 2,520 share two; none share more. A pair sharing two classes creates a loop, even if those classes contract to the same vertex. The two common circular orders differ by swapping the two adjacent symbols omitted by the respective cycles. These are pruning checks for a future completion search, not an exclusion of all 5,904 words.

## November 28, 2026: delete two optional arcs, insert one, re-Eulerize

This move is on the multigraph of the whole word, not on a fixed spelling or a chosen supplementary path. Keep one occurrence of every permutation arc mandatory. Try each unordered pair of optional arc occurrences for deletion, then add one de Bruijn arc and allow both Euler endpoints and the whole visit order to change.

Let $D(v)$ be outgoing minus incoming degree after the two deletions, and $z=\sum_v\max(D(v),0)$. Adding $x\to y$ increments $D(x)$ and decrements $D(y)$. A weakly connected directed graph can spell an Euler word only if the new positive imbalance sum is zero or one. Thus:

- If $z>2$, reject the deletion pair.
- If $z=2$, the added arc must run from a negative-imbalance vertex to a positive-imbalance vertex; enumerate those arcs by the five-symbol overlap rule.
- If $z=1$, enumerate outgoing arcs from the negative vertex and incoming arcs to the positive vertex. A loop cannot restore connectivity; if adding a loop would work, the shorter graph without it already works.
- If $z=0$, a connected graph already spells a shorter word. If there are exactly two incident-vertex components, test arcs between them; one arc cannot join three components.

For connectivity, an optional arc is identified by occurrence, not just spelling. Weak components ignore isolated vertices with no remaining edges. One candidate arc can join two components, but cannot reconnect three. The fast check labels each tree edge by the exact set of non-tree edges crossing its fundamental cut and each non-tree edge by its singleton label. Two nonbridge edges with different labels cannot disconnect the graph upon joint deletion: a cut of size two would cross each fundamental cycle an even number of times. Distinct equal labels and two-bridge cases use direct component checks. When exactly one removed arc is a bridge, its cut still separates the two endpoint mandatory cycles, and deleting the nonbridge cannot split either side further.

**Result:** Across the 98 record graphs, all 36,114,078 unordered optional-arc pairs were checked. 252,014 pairs met the degree bound, and 168,126 had at least one degree-eligible de Bruijn arc to try. None produced a connected 5,904-play graph. A positive control using a copy of the first catalogue word with two symbols appended produced a verified one-symbol improvement from 5,907 to 5,906, with the added arc different from either deletion. The checker reconstructed an Euler word and verified all 5,040 distinct permutation windows in that control.

This is a bounded computation, not a certificate for the unrestricted minimum. It does not cover three deletions and two additions, discarding extra detached components, or construction from new graphs. It permits arbitrary Euler reordering, which is what makes it different from the preceding single-path splice.

## November 28, 2026: three-for-two full-graph search

Start with the same 98 full word graphs. Keep the 5,040 required permutation arcs, delete three optional occurrences, and try up to two new de Bruijn arcs. Both endpoints and the complete Euler order may change. Ignore insertions that restore a deleted spelling; cancelling such a deletion and insertion reduces to a smaller edit. Ignore added loops, since removing a loop from a valid repair does not sacrifice a required permutation or disconnect the non-isolated support.

**Deletion filter.** Without any positive/negative cancellation at the same vertex, the original endpoints and three deletions give four positive units of divergence. Two added arcs can reduce that by at most two, so they cannot reach the budget of one. Thus a candidate triple must include a deletion leaving the original start, a deletion entering the original end, a deleted loop, or a directed adjacent pair of deleted arcs. The enumerator uses the first such single or pair as a unique seed.

**Repair filter.** For three positive units, both added arcs must reduce the positive sum by one. For two units, neither added arc may increase it. Enumerate all overlap-compatible arcs that cancel at least one unit at their tail or head, recomputing the degree balance after the first addition. With one unit initially, allow the first arc to balance the graph and the second to be any connecting arc. If both additions individually increase the original positive sum, the only possible non-loop repair is a directed two-cycle, which is enumerated separately. A balanced disconnected residual can be joined by a single edge or by a directed two-step path. Check connectivity over all incident vertices after the repair, allowing new states but not discarding retained edges.

**Result.** The 98 graphs contain 10,316,588,282 possible unordered optional triples. The seed filter generated 143,664,108 eligible triples: 392 with one positive unit, 502,964 with two, and 143,160,752 with three. There were 98,830 connectivity checks and no connected repairs. A separate triple enumeration on the first two graphs agreed with the seeded enumeration's counts. For a positive control, appending three symbols to the first record produced a 5,908-play input, which the procedure shortened to 5,907 using exactly two new arcs, neither restoring any removed spelling. An independent Euler reconstruction checked all 5,040 required windows.

This is an exclusion in the three-for-two neighborhood (and its tested reduced repairs), not a proof that 5,904 is impossible. In particular, no result is claimed for changes involving four or more deleted occurrences or graphs outside the catalogue.
