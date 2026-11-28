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
