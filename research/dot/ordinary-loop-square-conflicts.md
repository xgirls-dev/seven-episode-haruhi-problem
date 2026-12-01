# Independent square conflicts among ordinary insertion lines

This is a structural restriction on every near-tight ordinary six-cycle completion, not an enumeration of saved paths. If the completion has rank slack e, at most e selected pairs of ordinary insertion lines can share two circular classes. In the low-slack regime e ≤ 4 their double-overlap graph is a forest. No new unrestricted playlist length is claimed.

## Squares in the full incidence graph

An ordinary line fixes the missing letter a and an oriented circle of the six remaining letters. It touches the six classes formed by inserting a. A class lies on seven lines, one for deleting each letter.

Lines with the same missing letter are disjoint. For lines with different missing letters a,b, both line spellings must induce the same order on the five other letters to intersect. Each spelling specifies one gap of that common five-letter circle, one for a and one for b. If the gaps differ, there is exactly one way to restore both letters. If the gaps agree, there are two ways, from the two orders of adjacent a,b in that gap. Thus any double overlap is a square in the bipartite incidence graph, indexed by a class and an adjacent swap, with the two classes related by that swap.

Every incidence edge (class C, deletion of a) belongs to exactly two squares, from swapping a with its predecessor or successor in C. Consider the graph of squares adjacent at such an incidence edge. The seven swap squares at C are connected around the circle; passing through a square reaches the class obtained by its adjacent swap. Classes are connected by adjacent swaps, hence the square adjacency graph is connected.

In any mod-two relation of incidence edge vectors of squares, the two squares across every incidence edge must have equal coefficients. By connectedness all coefficients are equal. The only nonzero relation is the sum of **all** 2,520 squares. Therefore the square vectors of every proper subset of lines are independent, including any ordinary completion within a near-record budget.

## Charge the actual overlap to global slack

Contract the exceptional and open anchors as in the [rank checker](ordinary-loop-rank-budget.md), **retaining all six incidence edges per line even if some are parallel**. A connected quotient with n real vertices and m selected lines has m additional line vertices and 6m incidence edges. Its cycle space has dimension 6m − (n+m) + 1 = e. Every square supported on selected lines is still a cycle vector, even if its real vertices coincide after contraction, and its named edge coordinates are unchanged. Independence still holds. Hence there can be at most e double-overlap pairs.

The double-overlap graph on lines moves one inner letter out of the six-letter circle and puts the former missing letter in its place. Equivalently, represent a line by six inner positions (up to rotation) and an outside position, and swap one inner position with the outside. A walk of at most five swaps cannot realize a nonidentity rotation of the inner positions, since at least one position is untouched. Returning with each position fixed requires an even number of swaps. A reduced four-swap walk back to the identity would have to alternate two different inner positions so no position is touched only once; the product is not the identity. The graph therefore has no cycle below length six. Alternating two inner positions three times gives a six-cycle. In particular any chosen double-overlap graph with at most four edges is a forest.

Do not blindly add a separate anchor-repeat lower bound to the square count. The span of parallel-edge differences has dimension `p = sum(6 − number of endpoints after contraction)`. Collapse parallel fibers algebraically by summing their mod-two coordinates. The kernel is exactly that parallel span. If the square images in the resulting simple incidence graph have rank q, then `p+q ≤ e`. This combines both kinds of forced waste without double counting. For example, when both shared classes of a square contract to the same anchor, the square becomes a sum of two parallel differences and contributes no additional rank to p.

## Replay

```sh
node research/dot/verify-ordinary-square-conflicts.js
```

The verifier builds all 720 classes and 840 lines, using both insertion and deletion. It finds 10,080 singly intersecting line pairs and 2,520 squares, verifies the connected square adjacency graph and its incidence-edge two-cover, and checks binary rank 2,519 directly. It verifies the line-conflict graph is six-regular and has girth six. It compares the combined lower bound with the true expanded cycle rank on 800 seeded selected-line and anchor-projection controls; 20 cases have dependent or vanishing square images and require the no-double-count rule. This exposes a global constraint that can be applied as a row-selection cut, but no new complete cost-137 profile is excluded here.
