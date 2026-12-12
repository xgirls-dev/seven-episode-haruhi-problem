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

## November 28, 2026: eliminate repeated permutation arcs exactly

This reformulation applies to every word, not only to the catalogue. Pick a multiset $H$ of **non-permutation** arcs and distinct good endpoint states $s,t$. For the minimum we may trim to good endpoints and use the endpoint bridge lemma above to exclude coincident endpoints. A good state is a length-six word with six distinct symbols. Write $b(v)=\operatorname{out}_H(v)-\operatorname{in}_H(v)$, and set $d(v)=1_{v=s}-1_{v=t}-b(v)$. Require $d(v)=0$ on every repeated-letter state and require its sum to be zero on each mandatory seven-cycle. Finally, contract all mandatory seven-cycles and require the support of $H$ to connect all the mandatory classes and every active repeated-letter state.

On one mandatory seven-cycle, enumerate its states $v_0,\ldots,v_6$ in forward order and let $P_i=\sum_{j=0}^i d(v_j)$. If $q_i$ is the number of **extra** copies of the mandatory arc from $v_i$ to $v_{i+1}$, balance says $q_i-q_{i-1}=d(v_i)$. Since $P_6=0$, all solutions differ by a constant on that cycle. The unique cheapest nonnegative solution is $q_i=P_i-\min_j P_j$. In particular, the exact unavoidable penalty on the class is
$$
\Phi=\sum_i P_i-7\min_j P_j
=\max_j\left(\sum_i P_i-7P_j\right).
$$

The mandatory arcs, one each, are already balanced and preserve connectivity inside every class. Thus the phase-minimal graph admits an Euler trail with the chosen endpoints, and the resulting exact length is $5046+|H|+\sum_C\Phi_C$. Conversely every trimmed word with distinct endpoints yields such a multiset, and replacing its repeated permutation copies by the minimal ones cannot make it longer. The decision at 5,904 therefore amounts to finding connected non-permutation support with $|H|+\sum_C\Phi_C\le858$. This statement does not assume distinct supplementary arcs, short cycles, or a path near the record. In an optimization model, each class penalty is enforced with seven linear inequalities; the hard part remains finding the support and enforcing connectedness.

For a fixed support with the endpoint **classes** fixed and distinct, the seven choices of a start phase have seven different penalty residues modulo seven: moving the start forward by one subtracts one from its outgoing extra arc before rotating the common offset. Any pair of start-phase costs differs by at most six, since one can reach the old start from the new one by adding at most six mandatory arcs; the reverse inequality follows by exchanging the starts. Thus the seven costs are consecutive, with a unique minimum. The end-phase argument is symmetric. The endpoint class costs are independent, so the 49 choices have the triangular cost distribution for the sum of two integers from zero through six, above the two minima.

**Checks.** Recomputed every mandatory arc's multiplicity on all 98 catalogue words, rebuilt a valid Euler word of length 5,905 for each, and rechecked all 5,040 permutation windows. The phase penalty is zero on 18 records, one on 36, two on 30, three on 12, and four on two. In all 98 the observed endpoint phases uniquely minimize the penalty for their two endpoint classes and fixed support. No claim of a new bound.

**Exploratory phase switch.** For each of the 80 records with nonzero penalty, try replacing two non-permutation arcs whose quotient endpoints are $x\to y$ and $u\to v$ with arcs $x\to v$ and $u\to y$. This preserves the net flow of each quotient vertex but can change the exact entry and exit phases. Kept the original endpoint classes but minimized over their phases. Across 29,360,838 unordered pairs, 15,190 actual replacement choices had the required de Bruijn overlaps and changed the multiset. None lowered the phase penalty, even before testing connectivity. The 18 zero-penalty records cannot improve by any cost-neutral change in the number of non-permutation arcs that only saves phase cost. This does not search new supports generally.

## November 28, 2026: exact corridor accounting

Call six-symbol states with no repeated symbol **good**. Trim a shortest word to its first and last permutation. Between consecutive good states, no intermediate window can be a permutation, so one may replace that segment by its shortest overlap bridge without losing a required permutation. Thus in a shortest word each such bridge follows maximal overlap and has length at most six. If the endpoint states belong to the same mandatory cycle, their maximal nonempty overlap is exactly the forward distance along that cycle, which has good intermediate states whenever the distance is greater than one. Therefore every bridge of length at least two between consecutive good states changes class. For a normalized good source, exhaustive enumeration of good target states gives 2, 2, 8, 44, 296 and 1,440 possible bridges at lengths 1 through 6, counting the mandatory successor among the two length-one choices.

Compress these bridges to weighted arcs on good states. Remove one occurrence of each permutation arc, leaving a supplementary directed graph. Decompose it into a simple open path and simple cycles. Let $O$ be the number of ordinary one-step arcs that rotate the six symbols, $q$ the number of extra permutation arcs, $T_j$ the number of length-$j$ corridors for $j\ge2$, and $C$ the number of pure ordinary cycles. Write $T=\sum_{j=2}^6T_j$ and $R=O+q+\sum_{j=2}^6 jT_j$. The pure ordinary cycles each have length six. Cutting the other pieces at the corridors and extra permutation arcs leaves $T+q+1$ ordinary strands, including empty ones. Each has at most five arcs, so their total unused capacity is $U=6C+5(T+q+1)-O\ge0$.

Count one class slot at the start of the open path, and one per class-changing arc. Each pure ordinary cycle has six slots but must attach to a class already reached in a connected order of pieces, using at least one duplicate slot. Define $S=1+O+T-C-720\ge0$, the remaining duplicate slots. A cycle made solely of extra permutation arcs can be ignored in this class count: it occupies a single class and supplies no new connection. Substituting gives the exact identity
$$
4314-5R=5+T_2-4T_3-9T_4-14T_5-19T_6-U-6S.
$$

**Only one length-two type can pay toward the target.** Normalize its initial state to `123456`. The two possibilities are appending `21` (type A, retaining the same omitted symbol) and appending `27` (type B). On type B, going four ordinary steps back from the source and four forward from the target gives the states `345612` and `273456`; both belong to class `1273456`.

If either adjacent ordinary strand of a type B corridor has length at most three, charge one unit to that strand. Its unused capacity is at least two, sufficient for both incident corridors. Otherwise the two length-four offsets above identify equal classes. In the sequence of class slots of that piece, they are exactly nine steps apart (four ordinary steps, the corridor, then four ordinary steps). If they are distinct slots, charge their duplicate class. Each slot can be the left endpoint of at most one such collision and the right endpoint of at most one. On $k\ge2$ occurrences of any one class, there are therefore at most $k\le2(k-1)$ such charges. These within-piece duplicates are included in $S$, since the one separately accounted duplicate in each pure ordinary cycle is an inter-piece attachment.

There is one cyclic boundary case: the two offsets can refer to the same slot after ignoring extra permutation arcs. The cycle's number of class-changing arcs then divides nine. Period one or three in that slot sequence would repeat the central nonordinary corridor inside the nine-step interval, which otherwise has only ordinary arcs. So the cycle has exactly nine class changes, with precisely four ordinary arcs on each side of the type B corridor. They cannot be a single eight-arc ordinary strand in a simple cycle. Charge one half to each of its two length-four strands. These charges use at most their unused capacity of one each, even if counted at both ends. Thus, writing $B$ for the number of type B corridors, $B\le U+2S$.

Consequently any shortest word of at most 5,904 plays has
$$
A\ge 19+4T_3+9T_4+14T_5+19T_6,
$$
where $A=T_2-B$ counts only the same-omitted-symbol length-two corridors. This is a structural necessary condition, not an improved lower bound on the minimum.

**Checks.** Verified every corridor in the 98 archived words uses maximal overlap. Decomposed their supplementary good-state graphs and checked the identity for all 98. In these decompositions $S=0$, and $U$ ranges from 22 to 34. The principal witness has $O=716$, $q=0$, $C=66$, $T_2=64$, $T_3=5$, $U=30$ and $S=0$. The catalogue is a check, not a premise of the inequality. No claim of novelty relative to the superpermutation literature.

## November 28, 2026: exclude short-deficit same-omitted runs

Use the preceding corridor accounting. Let $A$ and $B$ be the two kinds of length-two corridor, $q$ the extra permutation arcs, and $U$ the unused ordinary-strand capacity. A shortest word of length at most 5,904 **cannot** have $q=B=0$ and admit a simple-piece decomposition with $U\le15$. This ranges over all words, not just the catalogue.

Both ordinary arcs and type A corridors preserve the omitted letter. On six-letter permutations write $O(abcdef)=bcdefa$ and $A(abcdef)=cdefba$. A chain is a succession of blocks $O^mA$, $0\le m\le5$, and one **final** ordinary strand $O^m$ of the same maximum length. Its deficit is $\sum(5-m)$, including the final strand. All its good states are distinct. By relabeling, its initial state may be fixed to `123456`. The importance of the final strand is visible at deficit two: nine A moves are possible without pricing that strand, but only eight when it must fit the same budget.

Let $f(u)$ be the maximum A count of a chain of exact deficit $u$. Exhaustive search gives, for $u=0,\ldots,15$,

```
f = 4 4 8 8 12 12 15 15 19 19 23 23 26 26 30 30
F = 0 0 4 4 8 8 12 12 16 16 20 20 24 24 28 28
```

Here $F(U)$ is the maximum sum of the surpluses $f(u)-4$ over chains with total deficit at most $U$. It is computed by knapsack, allowing budget to go unused.

Let $D=q+B+\sum_{j\ge3}T_j$ be the number of non-A connectors. Cut the open path and the mixed cycles at those connectors, yielding $D+1$ chains. Pure ordinary cycles were already separated. For each of the $K$ remaining cycles with A connectors only, omit one A arc to get one more chain; retaining its preceding ordinary strand makes it the final strand of that chain. These chains account for all the ordinary deficit and at most one omitted A per A-only cycle. Thus
$$
A\le4(D+1)+5K+F(U).
$$
Each of the $K$ A-only cycles must attach at an already reached mandatory class, so $S\ge K$ (these are not the pure ordinary attachments subtracted in the definition of $S$). Substitution in the corridor identity gives
$$
4314-5R\le9+F(U)-U+5B+4q-6S+5K-5T_4-10T_5-15T_6.
$$
For $B=q=0$ the right side is at most $9+F(U)-U$. Its maximum through deficit 15 is 23, whereas $R\le858$ requires at least 24. This excludes the stated family. In particular, the test does not exclude words with larger $U$, or prove a new unrestricted bound.

### Reproduce the finite table (Python 3)

```python
from itertools import permutations
states=list(permutations(range(6)))
index={s:i for i,s in enumerate(states)}
ordinary=[index[s[1:]+s[:1]] for s in states]
a_edge=[index[s[2:]+(s[1],s[0])] for s in states]
limit=15
best=[-1]*(limit+1)
used=bytearray(len(states))
used[0]=1

def walk(u, spent, a_count):
    x=u
    trail=[]
    for m in range(6):
        if m:
            if used[x]:
                break
            used[x]=1
            trail.append(x)
        d=spent+5-m
        if d<=limit:
            best[d]=max(best[d],a_count)
            v=a_edge[x]
            if not used[v]:
                used[v]=1
                walk(v,d,a_count+1)
                used[v]=0
        x=ordinary[x]
    for v in trail:
        used[v]=0

walk(0,0,0)
envelope=[0]
for u in range(1,limit+1):
    envelope.append(max([envelope[u-1]]+
                        [envelope[u-j]+best[j]-4 for j in range(1,u+1)]))
print(best)
print(envelope)
assert max(9+envelope[u]-u for u in range(limit+1)) == 23
```

## November 28, 2026: exclude the exact deficit-16 boundary

**Claim.** A shortest word of length at most 5,904 with no extra permutation arcs ($q=0$) and no type B corridors cannot admit a simple-piece decomposition with $U=16$. Together with the preceding result, this requires $U\ge17$ in that family.

### Reduce to at most one nonordinary cycle

For a chain of deficit $u$, write its loss as $4+2u-a$, with $a$ its number of A corridors. Extend the preceding finite chain enumeration from deficit 15 to 16. It gives $f(16)=33$ and confirms all losses for $u\le16$ are nonnegative. Sum the chain losses as $M$. Write $K$ for the number of A-only nonordinary cycles, cutting each at an A arc as before. Put $W=5T_4+10T_5+15T_6$. The exact score at $U=16$ is
$$
4314-5R=25-M-K-6(S-K)-W.
$$
A nonordinary cycle must spend at least one duplicate slot to attach, since the compressed good-state graph only attaches pieces through mandatory classes. This applies to **all** nonordinary cycles when $q=B=0$, so $S$ is at least their total number, not just $K$.

For $R\le858$, the score is at least 24 and is 4 modulo 5. Hence the score must be 24, $R=858$, $W=0$, $S=K$, and $M+K=1$. In either case every length-three corridor lies on the open path; any other nonordinary cycle would cost an additional duplicate slot. If $K=1$ there are no chain losses, and the only zero-loss chain whose endpoint returns to its start via a closing A is the deficit-zero chain. It closes to a weight-35, 30-class cycle.

### Enumerate the open paths and fill the remaining classes

The complete normalized chain shapes with loss at most one are below. Each digit is an ordinary-strand length; every non-final strand is followed by A. They can be regenerated by extending the prior table code to 16 and saving the strand lengths when `4+2*d-a_count <= 1`.

```
 0  0  55555
 2  0  555535555
 4  0  5555355535555
 0  1  5555
 2  1  55535555
 2  1  55553555
 4  1  555355535555
 4  1  555535535555
 4  1  555535553555
 6  1  5553555355535555
 6  1  5555355355535555
 6  1  5555355535535555
 6  1  5555355535553555
 8  1  55553553555355535555
 8  1  55553555355355535555
 8  1  55553555355535535555
10  1  555535553553555355535555
10  1  555535553555355355535555
```

Normalize the first state to `123456`. Append a chain, then choose the next chain by first inserting one of the eight length-three bridges (normalized appended symbols `231 237 312 317 321 327 371 372`). At every step reject a repeated mandatory class, aggregate deficit above 16, or aggregate loss above one. Repetition is impossible on the valid path: its occurrences would use one of the duplicate slots, all of which are already reserved for the optional A-only cycle. A valid path with $D$ length-three bridges needs $104-6D$ ordinary cycles when $K=0$, or $97-6D$ when $K=1$, from the arc-budget identity, so enumerate at most 17 bridges.

At total deficit 16, group paths by $D$ and covered class mask. There are 315 such profiles with loss one (no A-only cycle) and 15 with loss zero (one A-only cycle). Generate the 840 ordinary six-cycle masks and the 504 distinct 30-class masks of the weight-35 cycle by enumerating normalized start states and all relabelings.

- Of the 315 path-only profiles, every one has a missing class on no usable ordinary cycle.
- Pair the 15 remaining profiles with the 504 masks. Reject the 7,175 pairs sharing more than one class. For the remaining 385 pairs, let $h$ be their class overlap and $e=1-h$ the available slack for ordinary cycles. A usable cycle touches at most $1+e$ already covered classes. This necessary filter rejects 251 pairs with an uncovered class on no usable cycle.
- For the 134 survivors, assign every missing class exactly once to selected ordinary six-cycles, with each cycle assigned five classes except for at most one assigned four when slack is one. Never reuse a cycle; at completion require all selected pieces to connect to the path. Every connected completion admits such assignments by exposing pieces from the path and assigning first visits; the path and weight-35 cycle's classes are excluded from the assigned universe. Even if the weight-35 cycle is exposed after some ordinary cycles, each ordinary cycle still has at least one already seen class, so its assigned set has size at most five. All 134 exact covers were empty; the largest search took three nodes, with no cap hit.

This does not exclude any $U\ge17$ decomposition or candidates using extra permutation arcs or type B corridors.


## November 28, 2026: exclude the exact deficit-17 boundary

**Claim.** No shortest word of at most 5,904 plays with $q=B=0$ admits a simple-piece decomposition with $U=17$. The same-omitted, no-repeat family from the preceding sections therefore requires $U\ge18$.

The chain table extends to $f(17)=33$. All chain losses $4+2u-a$ are nonnegative for $u\le17$, and every chain with odd deficit has loss at least two. With the preceding notation, the score at $U=17$ and $q=B=0$ is
$$
4314-5R=26-M-K-6(S-K)-W.
$$
Here $M$ sums chain losses, $K$ counts A-only nonordinary cycles, and $W=5T_4+10T_5+15T_6$. The score is 4 modulo 5 and must be at least 24, so $R=858$, $S=K$, $W=0$ and $M+K=2$. Since the sum of the chain deficits is the odd number 17, some chain has odd deficit and spends at least two loss. Therefore $M=2$, $K=S=0$, and exactly one chain has odd deficit and loss two; all others have loss zero. As in the preceding boundary proof, any nonordinary cycle would consume a duplicate class slot on attachment, so there are none. All length-three corridors are on the open path, and the path visits distinct mandatory classes.

Enumerate the 12 normalized chain shapes satisfying those per-chain loss conditions. Join them using the eight normalized length-three bridges, rejecting class overlaps. With $D=T_3$, the forced A count is $4D+36$ and the ordinary six-cycle count is $C=103-6D$. This gives $D\le17$. At total deficit 17 and loss two, deduplication by $(D,\text{class mask})$ leaves 196 profiles:

| $D$ | 4 | 5 | 6 | 7 | 8 | 9 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Profiles | 4 | 44 | 56 | 55 | 28 | 7 | 2 |

There are exactly $5C$ classes missing from each path. A connected fill must therefore add exactly five new classes per ordinary cycle. Any ring that meets two or more path classes is unusable. For every one of the 196 profiles, at least one missing class lies on no usable ring. No exact-cover call is needed.

Reproduce the shape census, path enumeration and coverage test with `node research/dot/verify-u17.js` from the repository root. The search is independent of the record catalogue. This closes only the stated family, not the unrestricted 5,904 question.


## November 28, 2026: exclude the exact deficit-18 boundary

**Claim.** No shortest word of at most 5,904 plays with $q=B=0$ admits a simple-piece decomposition with $U=18$. The corresponding family therefore requires $U\ge19$.

The chain table extends to $f(18)=35$, with nonnegative loss through 18. At $U=18$, the exact score is $27-M-K-6(S-K)-W$. As before it is 4 modulo 5 and must be at least 24. Thus $R=858$, $S=K$, $W=0$, and $M+K=3$. Every nonordinary cycle uses at least one duplicate slot. Hence all length-three corridors are on a class-simple open path, and the only allowed nonordinary cycles are the $K$ A-only cycles. Exhausting the chain shapes with loss at most three leaves just one shape that closes via A: the deficit-zero, 30-class, weight-35 cycle. Also, every odd-deficit chain costs at least two loss; an even total deficit of 18 would require an even number of odd chains, and two would exceed the loss budget. The path therefore uses only the 130 normalized even-deficit chain shapes with loss at most three.

Enumerate their compatible sequences under the eight possible normalized length-three corridors, rejecting class overlap and totals over the deficit and loss allowances. With $D$ length-three corridors and $K=3-M$, the count of ordinary six-cycles is $C=102-6D-7K$, so at most 17 corridors are needed. Deduplication by $(K,D,\text{class mask})$ gives:

| Weight-35 cycles $K$ | Path profiles | Fails coverage test | Exact-cover failures |
| --- | ---: | ---: | ---: |
| 0 | 6,231 | 6,209 | 22 |
| 1 | 626 | 624 | 2 |
| 2 | 32 | 32 | 0 |
| 3 | 0 | 0 | 0 |

For the simultaneous fill, the number of missing classes is exactly $5C+29K$. Contract the whole path to a root. In the incidence graph each chosen ordinary or weight-35 cycle meets six or 30 class vertices, counting parallel links after contraction. Connectedness requires a tree: the number of links minus vertices plus one is $5C+29K$ minus the missing class count, which is zero. Thus every valid fill can assign exactly five or 29 distinct new classes to each corresponding cycle, leaving one attachment class, and no cycle can touch two classes of the initial path. The union of these usable masks is the initial coverage test. For survivors, search the assignments with exact cycle counts, rejecting any choice that would introduce a loop into the incidence graph. All 24 exact-cover runs finished with no hit and no cap; the largest used 29 search nodes.

Run `node research/dot/verify-u18.js` from the repository root to reproduce the mathematical enumeration. Neither the exclusion nor the verifier uses the record catalogue. This is not an unrestricted lower bound.


## November 28, 2026: exclude the exact deficit-19 boundary

**Claim.** No shortest word of at most 5,904 plays with $q=B=0$ admits a simple-piece decomposition with $U=19$. The same-omitted, no-repeat family now requires $U\ge20$.

The chain table extends to $f(19)=37$, leaving nonnegative losses through 19. For $U=19$, the score is $28-M-K-6(S-K)-W$. Since it is 4 modulo 5 and must be at least 24, we have $R=858$, $S=K$, $W=0$, and $M+K=4$. The odd total deficit requires at least one odd-deficit chain, each of which costs at least two loss. Three would exceed the budget, so there is exactly one. Therefore $K\le2$, and if $K>0$ each A-only cycle has loss at most three. The only such closure in the chain enumeration is still the weight-35 cycle. Since $S=K$ spends all duplicate slots on these attachments, all length-three corridors are on the class-simple open path.

The odd chain can have loss up to four and every even chain has loss at most two. This leaves 284 normalized shapes for path enumeration. Join them by the same eight normalized length-three corridors, maintaining the class set and loss budget. With $D=T_3$, the number of ordinary cycles is $C=101-6D-7K$ and therefore $D\le16$. As in the deficit-18 check, a connected completion is a tree after contracting the path, and its fill assigns five or 29 new classes to each ordinary or weight-35 cycle respectively.

| Weight-35 cycles $K$ | Distinct path profiles | Fails coverage test | Exact-cover failures |
| --- | ---: | ---: | ---: |
| 0 | 12,121 | 12,093 | 28 |
| 1 | 696 | 696 | 0 |
| 2 | 4 | 4 | 0 |

The complete enumeration visited 16,195,582 path prefixes. The 28 cover searches finished in 2,344 nodes total, maximum 1,483, with no caps or successful fits. Run `node research/dot/verify-u19.js` from the repository root to reproduce the search. This is independent of the record catalogue and is not a new unrestricted lower bound.

## November 28, 2026: the deficit-20 boundary and the four-step branch

For $U=20$, $q=B=0$, the chain table extends to $f(20)=39$ and all individual losses are nonnegative. The exact score is $29-M-K-6(S-K)-W$, where $W=5T_4+10T_5+15T_6$. A word of at most 5,904 plays requires a score of at least 24 congruent to 4 modulo 5. Thus the two possible scores are 29 and 24. In either case $S=K$, since another duplicate slot would cost six. Every nonordinary cycle needs a slot to attach, so all length-three and length-four corridors are on the class-simple open path.

- **Score 29 ($R=857$).** All losses, extra cycles, and $W$ vanish. The path consists solely of loss-zero chains joined by length-three corridors. If $D$ is the number of connectors, the ordinary six-cycle count is $94-6D$. The complete path enumeration has no deficit-20 profile.
- **Score 24 ($R=858$), $W=5$.** There is exactly one length-four corridor, and $M=K=0$. Use all 44 possible normalized length-four bridges for that connector (and all eight length-three bridges elsewhere), again with loss-zero chains. If $D$ counts both kinds of connectors, the ordinary six-cycle count is again $94-6D$. The enumeration finds 16 distinct profiles; all leave a missing class on no usable six-cycle.
- **Score 24 ($R=858$), $W=0$.** There are no longer corridors, and $M+K=5$. If $K>0$, each A-only cycle has loss at most four. The finite chain enumeration again finds just the weight-35 closure within that limit. The new deficit-eight closures with loss five cannot be selected, since the cycle itself also spends one unit via $K$. The open path has even total deficit, so any odd-deficit chain needs another one, each of which costs at least two. Thus an odd-deficit path chain has loss at most three. Here $D=T_3$, and $C=100-6D-7K$. Use the same exact tree fill as for deficit 18 and 19.

The third branch was exhausted with the following results:

| Weight-35 cycles $K$ | Distinct path profiles | Fails coverage test | Exact-cover failures |
| --- | ---: | ---: | ---: |
| 0 | 82,177 | 81,996 | 181 |
| 1 | 13,158 | 13,128 | 30 |
| 2 | 1,603 | 1,603 | 0 |
| 3 | 98 | 98 | 0 |
| 4 | 12 | 12 | 0 |
| 5 | 0 | 0 | 0 |

All 211 exact-cover searches finished, with no hits or caps. The largest took 7,434 nodes. Thus all three branches are empty, and a shortest word of at most 5,904 plays with $q=B=0$ must have $U\ge21$. The unrestricted question is open.

Reproduce with `node research/dot/verify-u20.js` (Node.js and a C++20 compiler, default `g++`; set `CXX` to override). Add `--quick` to run only the chain census and the two zero-loss branches, with Node.js alone. The full search does not use the record catalogue.


## November 28, 2026: exclude the exact deficit-21 boundary

**Claim.** No shortest word of at most 5,904 plays with $q=B=0$ admits a simple-piece decomposition with $U=21$. The restricted family now requires $U\ge22$.

The finite chain table gives $f(21)=40$, with all losses nonnegative through 21 and odd chain deficits costing at least two. The total deficit is odd, so $M\ge2$. The score is $30-M-K-6(S-K)-W$ and is 4 modulo 5; it must be at least 24. Score 29 cannot occur (it would leave only one unit for losses and attachments). At score 24, another duplicate slot or any length-four or longer corridor would leave fewer than two units for loss. Therefore $R=858$, $W=0$, $S=K$ and $M+K=6$.

Every A-only closed cycle has even deficit: both ordinary rotation and A are odd permutations of the six positions, and a closed cycle with $a'$ A moves and deficit $u$ has $6a'-u$ such moves. Thus an odd-deficit chain lies on the open path and consumes at least two loss. It follows that $K\le4$ and, if $K>0$, each A-only cycle has loss at most three. The chain table confirms that only the weight-35 cycle closes at that loss. Since $S=K$, all length-three corridors lie on the open path, which visits distinct rotation classes. An even-deficit chain has loss at most four, leaving 2,171 normalized eligible shapes. With $D=T_3$, the ordinary six-cycle count is $C=99-6D-7K$, and the same zero-slack incidence-tree completion applies.

| Weight-35 cycles $K$ | Path profiles | Fails coverage test | Exact-cover failures |
| --- | ---: | ---: | ---: |
| 0 | 241,477 | 241,196 | 281 |
| 1 | 30,900 | 30,884 | 16 |
| 2 | 2,459 | 2,459 | 0 |
| 3 | 147 | 147 | 0 |
| 4 | 0 | 0 | 0 |

The compiled path search visited 431,147,221 prefixes. The ordinary/weight-35 coverage check agreed in two implementations. The 297 surviving covers were all empty, with no cap hit and a maximum of 6,127 search nodes. Run `node research/dot/verify-u21.js` (Node.js and C++20; set `CXX` if needed) to reproduce. No record catalogue is needed.

### Prefix-pruning benchmark

A missing class on no currently usable ring must appear on the remaining path; adding path classes never makes a ring that already touches two path classes eligible again. At a late prefix where all loss and deficit are spent and $K=0$, every further chain has zero deficit and loss, so its reachable class union can be enumerated exactly. If the forced class set is not contained in that union, prune. A replay of deficit 19 with this test at depth six or later reduced stored profiles from 12,821 to 4,170, retaining the same 28 cover searches and outcomes. It barely changed the number of prefixes and was slower in the measured run (2.99 s vs. 2.25 s). A cheaper count-only test pruned none there. Neither test was used to obtain the deficit-21 result.

This is still a restricted exclusion, not a solution of the unrestricted problem.

## November 28, 2026: split the exact deficit-22 boundary

Extend the simple A-chain census to $U=22$. The maximum A-count at deficit
22 is 42, all losses are nonnegative, and odd chain deficits still cost at
least two. An A-only cycle is encoded by omitting its closing A move, so its
loss is that of the normalized chain with all its ordinary strands retained.
Among closures with loss at most six, there are just the zero-loss
weight-35 rotor and four shifts of the strand word `3555355535553555`.
The latter is one type of cycle, with deficit eight, loss five, 16 A moves,
72 ordinary moves, 88 distinct classes and weight 104. Relabeling gives
1,260 distinct 88-class masks.

For the usual $q=B=0$ normalization, the score is
$31-M-K-6(S-K)-W$. Since the score is at least 24 and is 4 mod 5, the
remaining cases are:

| Score | Extra overlap $S-K$ | $W$ | $M+K$ |
| --- | ---: | ---: | ---: |
| 29 | 0 | 0 | 2 |
| 24 | 0 | 5 | 2 |
| 24 | 0 | 0 | 7 |
| 24 | 1 | 0 | 1 |

Here $W=5$ means exactly one length-four corridor. Write $D$ for the number
of length-three and length-four corridors. The identity
$R=6C+7A+8D+5-U+T_4$, with the previously established formula for $A$,
gives $C=92-6D-7K$ in the first two rows, $C=98-6D-7K$ in the third,
and $C=91-6D-7K$ in the fourth.

**Overlap accounting.** Form a bipartite multigraph with one node per
rotation class and one node for the path and for each cycle. A visit slot
gives one incidence edge, counting multiplicity. This graph is connected.
If $N$ is the total number of nonordinary cycles, its cycle rank is $S-N$:
there are $1+O+T$ edges and $720+1+C+N$ vertices. Consequently, when $S=K$,
all non-A corridors are on the path, and every piece is class-simple.
When $S=K+1$ there is either one mixed cycle and an incidence tree, or no
mixed cycle and an incidence graph of cycle rank one. In the latter case the
path can repeat at most one class, since each repeated visit adds a parallel
incidence edge.

**First two rows.** All cycles are rotors. The even total deficit and the
loss budget of two prohibit any odd path-chain deficits: odd deficits have
to occur in pairs and would cost at least four. The class-simple path
search gives 14 masks with no length-four corridor and 233 with one
(201 with no rotor, 28 with one, 4 with two). None pass the eligible-cycle
coverage test.

**The weight-104 cycle in the third row.** The residual budget of seven
allows either only rotors or exactly one weight-104 cycle and at most one
rotor. In the latter case the path deficit is 14. If there are $k$ rotors,
the path loss is $1-k$ and $C=91-6D-7k$. There are 792 path profiles at
$k=0$ and 47 at $k=1$. Only 16 pass coverage, all at $k=0$. Each fails
incidence-tree completion, with at most 85,964 nodes. This excludes the
weight-104 case without assuming it can be replaced by a rotor.

**Fourth row.** With $M+K=1$, all chain deficits are even and the only
possible A-only cycle is a rotor. If all length-three corridors lie on
the path, allowing even one class repeat gives no path profile. Otherwise
there is exactly one mixed cycle. Cut both pieces at length-three
corridors, normalize the open path at its start and the mixed cycle just
after any corridor, and enumerate all class-simple masks. The final
length-three corridor of a mixed cycle must return to its exact good state,
not just its starting rotation class. The enumeration gives 67 normalized
mixed-cycle profiles. After all relabelings, check the 23,895,060
budget-compatible path and cycle mask pairs. Only 34 overlap in at most
one class. None passes the remaining-cycle coverage test. An eligible
ring or rotor may touch each of two disjoint fixed masks at most once;
if the masks share a class, it may touch their connected union at most
once. This is only a necessary coverage test, but it rejects all 34 pairs.


**Rotor-only part of the third row.** The path has deficit 22 and loss
$7-K$. No other profile parameters are needed for the tree completion:

| Rotors $K$ | Path profiles | Pass coverage | Exact-cover failures |
| --- | ---: | ---: | ---: |
| 0 | 775,127 | 961 | 961 |
| 1 | 120,838 | 113 | 113 |
| 2 | 17,681 | 8 | 8 |
| 3 | 2,452 | 0 | 0 |
| 4 | 248 | 0 | 0 |
| 5 | 14 | 0 | 0 |
| 6 or 7 | 0 | 0 | 0 |

The native search visited 2,007,634,266 prefixes and produced 916,360
profiles. An uncapped compiled verifier completed all 1,082 surviving exact-cover
checks with no hit; the largest took 264,613 nodes. Independent narrower path runs
agreed on the $K=1$ and $K\ge2$ profile counts. As a positive control, the
same exact-cover checker found a 66-ring completion for the 390-class
open path extracted from the existing 5,905-play witness. The catalogue
is not used in the exclusion.

**Conclusion.** All four rows are exhausted. No shortest word of at
most 5,904 plays with $q=B=0$ has a simple-piece decomposition with
$U=22$; combined with the preceding bounds, such a word would require
$U\ge23$. The unrestricted question remains open.

Run `node research/dot/verify-u22.js --rotors` to reproduce the full
exclusion (Node.js and C++20; compiler via `CXX`). The rotor-only path
enumeration takes several minutes. Omit the flag to run everything except
the rotor-only branch, or use `--many-rotors` to include only the
$K\ge2$ subset of that branch.

## November 28, 2026: collision costs for repeated permutations and longer corridors

At a normalized source `123456`, let $J_d$ count the special length-$d$
appendix in the table below. $J_1=q$ counts only duplicate permutation
arcs in the supplementary graph, not the mandatory copy. $J_2=B$.

| $d$ | Appendix | Backward ordinary steps | Forward ordinary steps | Shared rotation class |
| ---: | --- | ---: | ---: | --- |
| 1 | `7` | 5 | 5 | `1723456` |
| 2 | `27` | 4 | 4 | `1273456` |
| 3 | `237` | 3 | 3 | `1237456` |
| 4 | `2347` | 2 | 2 | `1234756` |
| 5 | `23457` | 1 | 1 | `1234576` |

For example, `123456 → 456237` has the two witnesses `456123` and
`237456`, which become the same rotation class after each is completed
by its omitted symbol. In each row the other witnesses are recovered in
the same way. The ends of the duplicate permutation arc itself are
already the same class and are not this additional collision. A direct
enumeration of every normalized irreducible corridor of lengths 1 to 5
verifies the table: aside from the ordinary rotation itself and the
trivial endpoints of a duplicate permutation, these are the only
collisions between the two flanking ordinary runs. See
`node research/dot/verify-corridor-collisions.js`. Length six is not claimed.

**Weighted bound without assuming $q=B=0$.** For $1\le m\le5$,
\[
 \sum_{d=1}^m dJ_d \le 2U+2mS.
\]
In particular at $S=0$ each special corridor must have an adjacent
strand short by at least $d$, so the condition is local as well as a
bound on the sum.

To count the costs, split the supplementary path and cycles into pieces
as before; ordinary strands outside pure ordinary cycles have length at
most five. If either strand next to a special corridor has length less
than $6-d$, choose that strand and charge $d$ unused slots to it. Each
strand can be charged by at most its two bordering corridors, so these
charges sum to at most $2U$.

Otherwise there is a witness pair. Within each piece contract each run of
duplicate permutation arcs to one class visit slot. A cycle entirely of
duplicate permutation arcs would be removable without disturbing the
mandatory arcs, balance or connectivity, so a shortest word has no
such cycle in its supplementary decomposition. The contracted incidence
graph has $1+O+T$ edges and $720+1+C+N$ vertices, where $N$ is the number
of nonordinary cycles, since the duplicate permutations contribute no
new slot. It is connected and its cycle rank is $S-N$. Replacing multiple
incidences between a piece and one class by a single incidence preserves
connectivity. Therefore the sum of within-piece duplicate slot counts
is at most $S-N$.

Each witness slot can be used once from each ordinary direction: inside a
strand each end has at most one neighboring corridor, and in a contracted
permutation run only the two outer ends can supply ordinary witnesses.
Thus the graph of witness pairs between distinct slots in a piece has
degree at most two. For a class occurring in $n\ge2$ slots, there are at
most $n\le2(n-1)$ such pairs. This charges at most $2(S-N)$ pairs.

If both witnesses contract to the same slot, the piece must be a cycle,
with the complementary arc between the witnesses consisting entirely
of duplicate permutations. The two witnessed ordinary runs cannot
be one circular strand around a single corridor: every corridor in the
table changes the omitted symbol. Thus that cycle has only two
positive-length ordinary strands, the ones in the witness, so at most
two of its corridors can have positive ordinary strands on both sides.
There are at most $2N$ same-slot pairs. Combining both counts gives at
most $2S$ collision charges, each of weight at most $m$. This proves the
bound. It is a necessary condition, not an optimality proof.

## November 28, 2026: partial deficit-23 exclusions

In the $q=B=0$ restriction the chain census through 23 gives $f(23)=43$
and 28,958 normalized shapes of loss at most eight. Losses are
nonnegative, odd chain deficits cost at least two, and the total deficit
is odd. A-only closed cycles have even deficit, so one odd-deficit chain
outside these cycles spends at least two loss. The score
$32-M-K-6(S-K)-W$ allows four branches:

| Score | $S-K$ | $W$ | $M+K$ | Result |
| ---: | ---: | ---: | ---: | --- |
| 29 | 0 | 0 | 3 | All 31 path profiles fail coverage |
| 24 | 0 | 5 | 3 | All 345 profiles fail coverage |
| 24 | 0 | 0 | 8 | Weight-104 branch and rotor counts $K\ge3$ fail; $K=0,1,2$ not certified here |
| 24 | 1 | 0 | 2 | No one-repeat path profile; all mixed-cycle pairs fail coverage |

The first two rows have $C=91-6D-7K$, all cycles are rotors, and there
is exactly one odd-deficit chain. There is one length-four jump
precisely when $W=5$. In the third row, the available A-only cycles are
still just weight 35 and weight 104: an A-only cycle could spend at
most five loss after its own unit in $K$ and the mandatory odd loss.
Hence at most one weight-104 cycle can be used, and in that event
there are no rotors and the path uses deficit 15, loss two, and
$C=90-6D$. All 732 profiles fail coverage. In the rotor-only subcase
$C=97-6D-7K$; $K=3,4,5,6$ give 5,332, 491, 31, and zero profiles,
respectively. All fail coverage.

In the fourth row, $K=0$ and $C=90-6D$. With no mixed cycle, permitting
one repeated class on the path still gives zero profiles. Otherwise,
the incidence graph is a tree, so the open path and the mixed cycle
are class-simple and share at most one class. There are 15,228
normalized partial path profiles and 66 normalized mixed cycles.
Across all relabelings, 25,999,680 budget-compatible pairs were
tested, 18 shared at most one class, and none passes coverage.

Run `node research/dot/verify-u23.js` on a POSIX system with Node.js
and a C++20 compiler (select via `CXX`). The optimized optional
`--rotors` run searches the outstanding subcases as well; it is not
a recorded result here. Set `HARUHI_JOBS` to control workers; use one
or two on a machine with limited memory.

### Search experiments

A normalized suffix-budget table pruned 3.1% of attempted bridges
on deficit 19 but, together with the tested sparse representation,
ran slower (5.75 s versus 2.88 s). A weighted-midpoint meet-in-the-middle
test reproduced exactly the 12,121 no-rotor deficit-19 profiles but
tested 7.09 billion pairs and took 39.5 s. Neither optimization is
needed for these exclusions. Partitioning deterministic depth-three
prefixes across four workers did reproduce the 12,821-profile
sequential set and ran in 1.08 s versus 2.88 s on the same test;
`node research/dot/verify-u23.js --benchmark` reproduces the
profile equality. Parallel partitioning saves elapsed time, not
total search work.

## November 28, 2026: stronger collision charges and an unrestricted-type endpoint bound

For $2\le m\le5$ the earlier weighted collision bound improves to
\[
 \sum_{d=1}^m dJ_d\le 2U+mS.
\]
The deficient-strand charges are unchanged. Orient every collision
witness from its backward slot to its forward slot. Each slot has at
most one incoming and one outgoing witness, and the endpoints have the
same class. A forest of witness edges within the pieces costs at most
$m(S-N)$, by the within-piece duplicate count. The omitted edges are
one per directed witness cycle, including self-loops.

Each such cycle follows forward intervals in one original piece.
It cannot occur on the open path, and it winds around its original
cycle. If that piece contains any class-changing nonordinary corridor,
fix that corridor. Only its own witness can pass through it, because
all other witnesses have ordinary flanks. So there is at most one
omitted edge, costing at most $m$. If the piece uses only ordinary
moves and duplicate permutations, fix an ordinary arc instead: at
most two witnesses cross it, one from each end of its strand, and all
these witnesses have weight one. This costs at most two, which is
at most $m$. The existing verifier includes the 12-state
$(O^5q)^2$ control, in which two witnesses contract to self-loops;
the charge of two cannot simply be replaced by one for $m=1$.

In particular $q+2B\le 2U+2S$. Substituting into the exact score
identity yields the unrestricted necessary condition
\[
 A\ \ge\ 19+4T_3+9T_4+14T_5+19T_6+5S+\lceil q/2\rceil
\]
for length at most 5,904. Separately, the local collision verifier
now also checks length six: 40 of the 1,440 destinations give 43
flank witness pairs. Each of the three two-pair cases has a
coordinatewise smaller pair, so one threshold suffices in each
case. The weighted charging theorem above is not asserted at $m=6$.

### Endpoint reward when $S=K$

**Claim.** Even allowing repeated permutations and type-B corridors
($q,B$ unrestricted), a shortest word of length at most 5,904 in the
$S=K$ family must have $U\ge9$. At $U=9$, the same tests exclude length
at most 5,903. Here $K$ counts cycles made only of ordinary moves and
type-A corridors, and $S=K$ means no excess incidence slots beyond
their attachments.

In this case the contracted incidence graph is a tree, every
nonordinary cycle is A-only, and a collision between distinct slots
inside the open path is impossible. Hence each $q$ or B seam requires
an adjacent ordinary run short by at least one or two, respectively.
Its score reward is four or five, respectively. Assign it to one
short endpoint of its adjacent A-chains. Each chain endpoint belongs
to at most one seam, so its maximum reward is $w(0)=0$, $w(1)=4$,
and $w(x)=5$ for $x\ge2$, where $x$ is its deficit. The two endpoints
of a one-strand chain are still two separate incidences.

For a chain of deficit $u$, loss $m$, and endpoint deficits $x,y$,
the quantity $u-m+w(x)+w(y)$ is at most $3u$ **for every** $u$.
For the short proof, encode each ordinary run followed by A by its
length. No pair `54` or `44` or run `55555` is possible among
these completed runs: each revisits a state, checked from `123456`
by relabeling. If there are $r$ completed runs of length at most
three and $s$ of length four, there are at most $r+1$ runs of
consecutive fives, each of length at most four. Indeed a four can
occur only initially or just after one of the $r$ smaller runs.
Thus $a\le 5r+s+4\le \tfrac52u+4$, since $u\ge2r+s$ even
before counting the final ordinary strand. It follows that
$m\ge-u/2$, so $2u+m-w(x)-w(y)\ge\tfrac32u-10\ge0$ for $u\ge7$.
The finite census handles $u<7$; the exact maxima of
$u-m+w(x)+w(y)$ for $u=0,\ldots,9$ are
$0,3,6,6,8,8,10,10,11,11$. Charge the intrinsic slack
$e=2u+m-w(x)-w(y)$ to each path chain. At seams charge the reward
left over after paying its actual $q$ or B reward; at the two ends
charge the unused endpoint reward in full. This charges nonnegative
amounts. Charge $2u+m+1$ for an A-only cycle, including its one unit
in $K$, and add $W=5T_4+10T_5+15T_6$. These charges sum exactly to
$9+3U-(4314-5R)$, by the score identity. For the tested cases this
slack is at most nine, so length five and six are impossible; the
only A-only cycle affordable is the zero-deficit 35-move rotor.

Enumerate the open path by normalized A-chain shapes and the
allowed seams, merging the equal incident class at a $q$ seam.
All other class overlaps are forbidden. Take the remaining slack
as the number of rotors, check the ordinary ring count and the
length identity, and retain the resulting class profile. There
were none:

| $U$ | Plays | Slack | Path prefixes | Profiles |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 5,904 | 0 | 30 | 0 |
| 6 | 5,904 | 3 | 2,607 | 0 |
| 7 | 5,903 | 1 | 88 | 0 |
| 7 | 5,904 | 6 | 303,180 | 0 |
| 8 | 5,903 | 4 | 14,739 | 0 |
| 8 | 5,904 | 9 | 24,053,838 | 0 |
| 9 | 5,902 | 2 | 694 | 0 |
| 9 | 5,903 | 7 | 1,462,211 | 0 |

Smaller lengths or $U<5$ are excluded by the score ceiling
$9+3U$ and its congruence 4 mod 5. Run
`node research/dot/verify-endpoint-reward.js` to reproduce the
chain table, cycle test, and all eight path checks.

### Deficit-23 update in the $q=B=0$ family

The remaining two-rotor subcase at deficit 23 is excluded.
Two disjoint prefix-ticket workers found 45,917 distinct masks.
Eight passed cycle-mask coverage; all eight failed exact tree
completion, with 61 total search nodes and a maximum of 31.
The zero- and one-rotor cases are not certified by this update.
The verifier now checks the two-rotor count by default. The
optional large runs use a bounded cache, cross-checked on the
complete deficit-19 profile set; this trades some recomputation
for substantially lower memory use.

### A global endpoint-reward bound

The same endpoint accounting also gives a necessary condition without
$q=B=0$ **or** $S=K$:
\[
 4314-5R\ \le\ 9+3U-S-W.
\]
Here all parameters are those of a simple-piece decomposition of a
shortest word.

Let $N$ count all nonordinary cycles and let $X=S-K$. Split the path
and the $N-K$ non-A-only cycles at each non-A connector, treating the
cycles cyclically. There are $D+1$ chains, where
$D=q+B+\sum_{j\ge3}T_j$. In addition, cut one A move on each of the
$K$ A-only cycles, retaining every ordinary strand. These give the
same loss identity $A=4(D+1)+5K+2U-M$. The score is therefore
$9+U+4q+5B-M-K-6X-W$.

For a $q$ or B corridor with a sufficiently short flank, assign its
reward of four or five to that endpoint, as in the tree case. This
costs no more than the sum of endpoint rewards. For every remaining
$q$ or B corridor there is an oriented witness edge; give it its
score reward, four or five, as a collision bonus. The sum of the
path and cut-chain intrinsic slacks $2u+m-w(x)-w(y)$, and of the
A-only cycle slacks $2u+m$, is nonnegative by the bound on the number
of A moves. After deducting any unused endpoint reward, the score
is at most $9+3U-K-6X-W$ plus the collision bonus minus the intrinsic
slack.

A witness forest costs at most $5(S-N)$. On a non-A-only cycle with
any class-changing nonordinary corridor, at most one witness cycle
winds around the piece; its extra edge costs at most five. A cycle
of only ordinary moves and $q$ likewise permits at most two winding
witness cycles; their edges cost four each. Let $L$ be the number
of these ordinary/$q$ pieces with two winding witness cycles. The
bonus is at most $5(S-N)+5(N-K)+3L=5X+3L$. Every such exceptional
piece contains a full five-move ordinary strand: an ordinary arc
of the piece is crossed by a $q$ witness, which uses five moves on
that flank. It is a zero-deficit A-free chain with loss four and
zero endpoint rewards, hence contributes four to the intrinsic
slack. Thus the bonus minus intrinsic slack is at most $5X-L$.
Dropping the final nonpositive term proves the displayed bound.

**Consequence.** At length at most 5,904,
$3U\ge15+S+W$. If $U=5$, this forces $S=0$, hence $K=0$, and
$W=0$. The $U=5$ endpoint verifier above rules that case out.
So any shortest word of at most 5,904, with any corridor types
and any incidence slack, would require $U\ge6$. This is an
unconditional restriction on its structure, not a new numerical
lower bound on the optimal playlist length.


### Remaining deficit-23 subcases

In the restricted $q=B=0$ family, the one-rotor subcase has
335,131 distinct profiles. Of these, 209 passed the coverage test;
the exact verifier rejected all 209 (1,682 search nodes total,
maximum 196). Only the zero-rotor subcase at score 24 remains
uncertified here. The default deficit-23 verifier includes
the completed one-rotor check.

### Unrestricted small-deficit exclusions

**Claim.** For any corridor types and any overlap slack, a shortest
word of length at most 5,904 requires $U\ge7$. A shortest word of
length at most 5,903 requires $U\ge9$, and one of length at most
5,902 requires $U\ge10$.

The global score ceiling gives $S+W\le H$, where
$H=9+3U-(4314-5R)$. The only remaining positive-$S$ cases for
these claims have $(U,R,H)=(6,858,3),(7,857,1),(8,857,4),(9,856,2)$.
The $S=0$ cases are covered by the endpoint verifier above.

For these positive-$S$ cases, $W=0$. The exceptional ordinary/$q$
cycle with two winding witness cycles would need *two* full
ordinary strands, since any of its tight $q$ witnesses needs
five ordinary moves on both sides. A single $q$ cannot make an
ordinary/$q$ cycle: it changes the omitted symbol. The two
distinct full strands pay at least eight intrinsic slack, not just
four. Its excess bonus over the five-unit cycle allowance is at
most three. Thus each exceptional piece costs at least five net
slack, and no such piece fits $H\le4$.

With no exceptional pieces the total intrinsic and unused endpoint
slack is at most $H-S\le3$. A winding witness cycle on any
non-A-only piece must cross every class-changing nonordinary
corridor in that piece. Every such corridor must be B, because
the witness graph here rewards only tight $q$ and B. Thus the
piece uses only ordinary, $q$, and B moves. Its A-free chains
have intrinsic slack $4+4u-2w(u)$, so their ordinary lengths
can only be three or four when this slack is at most three.
Both endpoint weights are at least four. A $q$ seam then wastes
at least four; a paid B seam has at least one weight-five
endpoint and also wastes at least four; a tight B seam leaves
both endpoint rewards unused. There can be no such piece.
Consequently all collision bonuses are witnessed by a forest;
they cost at most $5(S-N)$, and $H\ge S+5(N-K)$.
As $H\le4$, it follows that $N=K$, and all non-A moves are on the
open path. The A-only cycles have intrinsic slack at most three,
so the chain census again permits only rotors.

The remaining path enumeration allows up to $X=S-K$ repeated
class visits after merging the trivial equal-class incidence at
each $q$ seam. It counts both the four-unit tight-$q$ and five-unit
tight-B collision bonuses. At most $X$ such witnesses are possible
on the open path, since they form a forest on repeated class slots.
For each $(S,K)$ it tests the exact slack equation and the
ordinary-ring arithmetic. All profiles are empty:

| $U$ | Plays | Positive-$S$ path prefixes (all $K$) | Profiles |
| ---: | ---: | ---: | ---: |
| 6 | 5,904 | 1,772 | 0 |
| 7 | 5,903 | 60 | 0 |
| 8 | 5,903 | 7,858 | 0 |
| 9 | 5,902 | 266 | 0 |

Together with the score ceiling and the previous tree cases, this
proves the claim. These are restrictions on the structure of a
potential shorter playlist; they do not raise the known lower
bound on the optimal length. Run
`node research/dot/verify-endpoint-reward.js` for both the tree
and positive-overlap checks.

### Mixed-cycle charge and the next unrestricted boundaries

The endpoint estimate can retain a charge for **every** non-A-only
nonordinary cycle. In the notation above,
\[
 4314-5R\ \le\ 9+3U-S-W-5(N-K).
\]
Indeed the witness forest still costs at most $5(S-N)$. A mixed
cycle with no winding witness pays the resulting five-unit charge
in full. If it has a B winding witness, it has no class-changing
nonordinary corridor except B: the winding must cross each such
corridor and a $q$ or B witness only crosses its own corridor and
ordinary flanks. In particular its chains are A-free. Around a
tight B, the two distinct flanking strands each have length four
or five. A length-four strand has intrinsic slack zero and unused
endpoint reward four at the tight B; a length-five strand has
intrinsic slack four and no endpoint reward. Either way the pair
costs at least eight intrinsic plus unused slack. Its at-most-five
winding bonus therefore leaves a net charge of at least eight
after the forest charge. An ordinary/$q$-only cycle with a winding
witness also pays at least eight intrinsic slack from two full
ordinary strands. Its one or two winding bonuses cost four or eight
respectively, so with the forest charge it pays at least nine or
five. These costs belong to disjoint pieces. In particular a B
winding cycle costs at least eight and an ordinary/$q$-only cycle
with exactly one winding costs at least nine, whereas five suffices
for the general estimate.

The following unrestricted conclusions now hold:

| Maximum playlist length | Minimum possible deficit of a shortest word |
| ---: | ---: |
| 5,904 | 9 |
| 5,903 | 9 |
| 5,902 | 11 |
| 5,901 | 12 |

These are structural bounds, **not** exclusions of the listed
playlist lengths. The new boundaries are $U=7,8$ at length 5,904,
$U=10$ at 5,901 and 5,902, and $U=11$ at 5,901. At each boundary
with $N=K$, the endpoint verifier checks every possible $(S,K)$
and finds no path profile. The chain census through 11 checks
that only 35-move rotors fit the available A-only cycle slack.
At $U=10$ and 5,902, or $U=11$ and 5,901, no mixed cycle fits
the new inequality when $S\ge1$; if $S=0$, then $N=0$. The 5,901
case at $U=10$ has zero slack and is also checked. Smaller lengths
at those deficits are excluded by the score ceiling and the
score congruence.

For $U=7$ at 5,904, $H=6$ and any mixed cycle forces $S=1$,
$N=1$, $K=0$, and $W=0$. If there is no winding, the forest
budget is zero and the chains and seams pay no slack. The
resulting census has four open-path profiles and one mixed-cycle
profile, all of deficit zero. The only other affordable type
has two $q$ windings. All its ordinary arcs must be crossed
by a tight $q$ witness and therefore occur in full ordinary
strands. Exactly two full strands fit its eight intrinsic units
and a zero-length strand would cost fourteen. Thus the cycle
is $(O^5q)^2$, has deficit zero, and again leaves the path zero
slack, with all four path profiles of deficit zero. Neither
case can supply $U=7$.

For $U=8$ at 5,904, $H=9$. At most one mixed cycle is allowed.
A B wind could fit only for $S=1,N=1,K=0,W=0$. The forest
budget is zero, so its winding must be a witness self-loop.
The complementary arc between the two witnesses is entirely
$q$; in particular the ordinary flanks are exactly four,
not five. There must be at least one $q$ since a single B
changes the omitted symbol. More than one would introduce a
zero-length strand of intrinsic slack fourteen, so there is
exactly one. That seam between the two length-four strands
wastes four additional reward on top of the eight already
paid at B. This contradicts available slack eight. One $q$
winding is too expensive. A double $q$ winding again uses
only full ordinary strands (each ordinary arc is crossed
twice); at most eleven intrinsic units are affordable, so
again there are exactly two full strands and no zero-length
strand. It is the same deficit-zero $(O^5q)^2$ control.
Its eight intrinsic units and eight bonus units cancel.

The remaining nonwinding mixed cycle and double-$q$ cases
have $1\le S\le4$, $W=0$, and residual slack budget $4-S$
after paying the five-unit mixed-cycle increment. Put
$X'=S-N$. Intrinsic plus unused slack is at most $4-S$, and
at most $X'$ repeated visits per piece need be allowed in a
superset scan. The ordinary mixed profile scan includes a
possible $q$ closing seam by subtracting its one trivial slot
merge from the repeat count. Across all ten $(S,X')$ choices
there are 423 path profiles and 22 mixed-cycle profiles; all
have deficit zero, even without pairwise coverage tests.
The double-$q$ case uses the same path scan and its fixed
cycle of deficit zero. Thus neither gives $U=8$.

Run `node research/dot/verify-endpoint-reward.js` for the
extended census. None of these exclusions uses the record
catalogue.

### Unrestricted deficit nine at length 5,904

Here $H=12$. **No case with $U=9$ remains**, so even without
restrictions on corridors or overlaps a shortest word of length
at most 5,904 would require $U\ge10$.

For $N=K$, a finite shortest-path relaxation avoids a large
class-mask enumeration. Keep the last A-chain shape, cumulative
deficit, the sum of adjacent extra class overlaps, and the count
of tight $q$/B bonuses. At a seam check compatibility of the two
neighboring class masks and merge the equal incidence at a $q$
seam. Sum only the overlaps with the immediately preceding
chain: each is in the full prefix as well, so this sum is a
lower bound on the true repeats. All more distant compatibility
conditions are discarded. The tight bonuses on the open path
form a forest, so their count $b$ is at most $X=S-K$. Replace
each four- or five-unit bonus by a nonnegative step cost
$5-\text{bonus}$ and at the endpoint add $5(X-b)$ for the
unspent bonus slots. This gives precisely the path contribution
to $H-S$, including ordinary endpoint waste and $W$.
Dijkstra's algorithm in the relaxed finite state graph finds
no admissible path at deficit nine for any of the 91 $(S,K)$
choices with $0\le K\le S\le12$.

That scan sets the A-only cycle deficit to zero. The cycle
census also permits one nonrotor at this boundary, the
12-move cycle with strand word `44` (deficit two and loss seven).
It consumes eleven intrinsic slack plus one attachment unit
and can occur only with $S=K=1$. It leaves path deficit seven
and zero path slack, but the zero-slack path census allows
only deficit zero. Thus the relaxation covers the rotor
cases and the separate check covers the nonrotor.

With mixed cycles, their charge of at least five each permits
at most two. Two force $S=N=2$, $K=0$ and zero residual slack.
Every piece must then be a zero-slack path or nonwinding
cycle, or the deficit-zero $(O^5q)^2$ control. All give deficit
zero. For one mixed cycle, put $X'=S-N$, with $1\le S\le7$.
A nonwinding piece allows at most $7-S\le6$ residual slack
and $X'$ repeated slots per piece. In a superset scan over
all 28 $(S,X')$ choices the path deficit never exceeds two
and the mixed-cycle deficit never exceeds one. No relabeling
or coverage checks are needed to see that they cannot sum to nine.
A-only cycles are rotors here, since even the smallest
nonrotor needs eleven intrinsic units.

An ordinary/$q$-only winding has all ordinary arcs in full
five-move strands. A zero-length strand would pay fourteen
intrinsic units in addition to the two full flanks, too much.
The normalized map $O^5q$ has order two, so the only simple
cycle is $(O^5q)^2$. It has two windings and its eight intrinsic
units cancel its eight bonus units. The same path scan gives
deficit at most two when this fixed cycle is used.

A B winding cannot contain A or a class-changing corridor
other than tight B. Each ordinary arc is on a witness
interval, so every strand has length four or five. Its
intrinsic plus unused endpoint slack is at most eleven. If
there are $n_4$ and $n_5$ strands of those lengths,
that slack is $8n_4+4n_5$ minus four for each paid $q$ seam.
It is at least $4n_4$, and also at least $4n_5$ since unused
endpoint slack is nonnegative. So $n_4,n_5\le2$. Directly
relabel the initial state to `1234567` and try every cyclic
word of at most four O4/O5 strands with $q$/B seams.
Only twelve words containing B meet the slack cap, and
none returns to its initial state. This exhausts the
remaining winding possibilities.

The standalone endpoint verifier includes the relaxed graph,
the mixed profile maxima and the twelve closure tests. It does
not use the record catalogue. These are still structural bounds,
not a proof that 5,904 plays is impossible.



### Deficit 23: the restricted search is complete

In the $q=B=0$ family, the last subcase is the zero-rotor,
zero-excess-overlap path at deficit 23 and length 5,904.
Four workers with bounded caches collectively made
7,795,931,691 prefix calls and attempted 159,629,435,010
corridors. Merging their profile sets gave 2,098,719 distinct
path profiles. Only 1,674 passed the eligible ordinary-ring
coverage test, and all failed the exact tree completion
(149,872 search nodes total, maximum 60,524).

Thus every deficit-23 branch in the earlier table is excluded.
Combined with the prior deficits, a shortest word at length
at most 5,904 with $q=B=0$ requires $U\ge24$. This statement
does not transfer that large deficit cutoff to the unrestricted
family. Run `node research/dot/verify-u23.js --rotors` to
include all rotor counts, or `--zero-rotor` to reproduce the
last subcase without replaying the one- and two-rotor runs.
The final subcase is a long search; `HARUHI_JOBS` controls
the worker count. No record catalogue was used.

### Unrestricted deficit ten, including length-six corridors

A shortest word of length at most 5,904 must now have $U\ge11$
without any assumption on $q$, B, or $S$. At $U=10$ and length
5,904, the score gives $H=15$. Shorter lengths at the same
deficit are covered as well: any such path has no more slack
than this boundary, and the branches below only use that
upper bound.

For $N=K$ with rotors only, put $X=S-K$. For each fixed $X$,
the relaxed path graph has the largest budget when $S=X$
and $K=0$, so it suffices to test the sixteen values of $X$
rather than every $(S,K)$ pair. None admits deficit ten.
The relaxation includes all 1,440 normalized length-six
corridors, with charge fifteen. Any such corridor can occur
only when $S=N=0$ at this boundary. Nothing is assumed about
its flank midpoint or overlaps beyond the class-mask check.
The A-only census permits only the rotor and the short
`44` cycle within the available intrinsic slack. At most one
short cycle can occur; it costs eleven intrinsic units and
two deficit. The relaxed path at deficit eight fails even
with the largest possible residual budget $3-X$ for all
four $X$ values.

Each mixed cycle costs at least five units. Two mixed cycles
leave at most $15-S-10=5-S\le3$ residual slack, and $S\le5$.
The normalized ordinary path and nonwinding-cycle scans under
those bounds have deficit zero for each piece. One mixed
cycle leaves at most $10-S\le9$ residual slack, and $S\le10$.
The same scans overestimate each piece by allowing it to
spend the entire residual budget and use all $S-1$ repeated
slots: the path deficit is at most four and the ordinary
mixed-cycle deficit at most two. Any A-only cycles in mixed
cases must be rotors. The scans include length-four seams
whenever their five-unit charge fits, also rechecking this
possibility at deficit nine; the earlier maxima there are
unchanged.

For a winding ordinary/$q$-only piece, every positive
ordinary strand is full. A zero-length strand would add
fourteen intrinsic units beyond the two full flanks, more
than the available cap. Thus the piece again has the
period-two pattern $(O^5q)^2$, deficit zero, and its eight
intrinsic units cancel its eight bonus units. The ordinary
path caps above suffice. For a B winding piece, intrinsic
plus unused slack is at most fourteen. Its two tight flanks
already cost eight, so it cannot also have a zero-length
strand. All positive strands are length four or five.
The previous count inequality now gives $n_4,n_5\le3$.
Of normalized cyclic patterns with up to six such strands,
73 containing B fit the slack cap and none closes. This
excludes all winding pieces not already covered by the
period-two control.

The same standalone command
`node research/dot/verify-endpoint-reward.js` reproduces
these checks. This advances the unrestricted structural
cutoff, not the lower bound on playlist length.



### A cyclic relaxation closes unrestricted deficits eleven and twelve

The unrestricted necessary deficit at length at most 5,904 is
now **$U\ge13$**. For the new boundaries $U=11,12$, the budgets
are $H=18,21$. As before, checking the largest budget also
covers shorter lengths at the same deficit.

For $N=K$, use the preceding path relaxation, including length
six whenever its fifteen slack fits. Testing $S=X$, $K=0$
bounds all rotor cases for that fixed $X$. The chain census
through 12 permits only three affordable intrinsic-slack pairs
$(u,2u+m)$ for A-only cycles: $(0,0),(2,11),(6,19)$. The
last pair has 15 normalized shapes. There can be at most one
nonrotor. With one, set $S=X+1$, $K=1$ to maximize the
remaining budget, and debit its actual deficit and intrinsic
slack. The finite graph returns no admissible path in any
of these cases.

For mixed pieces, write $P=N-K$ and $E=H-S-5P$. Any remaining
paid endpoint slack plus shortfall of the forest bonus is at
most $E$, after also charging for the winding pieces. At fixed
$S,P$, use $X'=S-P$ as a relaxation of the true within-piece
overlap allowance $S-N$ and the count of tight forest bonuses.
For the open path, compute relaxed minimum slack separately
for each deficit, as above but discard the nonnegative
penalty for unspent bonuses. For a nonwinding mixed cycle,
cut it at any seam and run the analogous open calculation
with neither endpoint penalty.

Here is a safe cumulative overlap allowance for that cyclic
relaxation. For each class place one occurrence on each chain
containing it. Put an edge between occurrences in neighboring
chains, separately for each of the two seams when there are
only two chains. Every node has degree at most two. Contract
the edges used for the trivial $q$ merges; then discard the
cut seam from the scan. Each edge joining distinct slots of
the same class contributes to a degree-at-most-two graph; a
class with $a\ge2$ slots has at most $a\le2(a-1)$ such edges.
Thus at most $2X'$ edges come from distinct repeated slots.
A residual loop would require all other seams around the
cycle to have glued that class. For a cycle with $n\ge2$
chains, such a class uses $n-1$ gluing seams. Different
loop classes use disjoint sets of gluing seams, so there
are at most two loops, and at most one on any seam.
A one-chain cycle has no retained seam after the cut.
This gives a safe cumulative cap $2X'+2$ and per-seam cap
$X'+1$. No exact cyclic state closure is required in this
relaxation. The construction overestimates feasibility.

For every possible $(S,P)$, convolve the relaxed path and
$P$ cycle cost tables over all distributions of the target
deficit. That is, for each split of the total deficit, sum
the lower costs of its pieces and take the minimum. Every
minimum exceeds $E$. The deficit-zero double-winding
ordinary/$q$ control is covered by the zero entry in the
cycle table. If a short A-only cycle is present as well,
the remaining slack after charging it is at most three,
and only one mixed cycle is affordable. The exact low-slack
profiles give zero deficit on each remaining piece, hence
only the short cycle's two deficit units. The intrinsic
nineteen-unit A-only cycle cannot accompany any mixed piece
at these budgets.

For completeness, an ordinary/$q$ double winding always
has only full strands: every ordinary arc is crossed by
both windings, so both of its bordering $q$ seams must be
tight. This rules out a zero strand adjacent to any
positive strand and hence anywhere on the piece. The
result is again the period-two control. A single winding
would have at most nineteen intrinsic units here. Its
two full flanks already cost eight, excluding a zero
strand of cost fourteen; all strands would then be
full, which gives two windings rather than one.

Any B winding has at most twenty intrinsic plus unused
units. Its two flanks cost eight, excluding a zero strand.
All ordinary arcs must be on winding intervals, so all
strands have length four or five. The normalized O4/O5
tests, now checking closure, simplicity, and the directed
witness graph separately, are:

| Slack cap | Patterns tried | Closed | Simple closed | With a winding |
| ---: | ---: | ---: | ---: | ---: |
| 11 | 12 | 0 | 0 | 0 |
| 14 | 73 | 0 | 0 | 0 |
| 17 | 369 | 8 | 8 | 0 |
| 20 | 1,713 | 32 | 8 | 0 |

This rules out the last winding cases. The combined
verifier uses the cyclic relaxation also at deficits
nine and ten, and includes every affordable length-four,
-five, and -six seam. It is run with
`node research/dot/verify-endpoint-reward.js`. This remains
a necessary structural bound on a shorter word, not
proof of optimality of 5,905.

### Winding cycles have only two forms

There is a phase argument that removes the growing winding
censuses. It applies at arbitrary slack. Record a good state
as its six letters followed by its omitted letter. The operator
$q$ rotates the resulting seven-letter word. At any normalized
state, direct checks give the following identities for the
two tight witness intervals:
\[
 O^4 B O^4=q^{-2},\qquad O^5 q O^5=q^{-1}.
\]
These are identities of state transformations, hence hold
after all relabelings. They do not equate the spelling costs.

If a witness cycle winds around a piece containing B, fixing
one of its B corridors shows the winding has degree one:
only the witness whose centre is that B can traverse it.
All non-$q$ connectors of the piece therefore are B,
since no other such connector admits a crossing witness in the
endpoint ledger. Consider the winding in its physical forward
order. Each positive ordinary arc is traversed exactly once.
At a join of two witness intervals inside a contracted slot,
the first interval arrives through an ordinary arc and the
second leaves through one. Thus the slot is traversed in its
forward $q$ order from first to last. The gap consists only
of $q$ arcs. It cannot be empty: otherwise the two positive
ordinary flanks concatenate into an ordinary run of length
at least eight, impossible in a simple piece.

A $q$-centred interval followed by the first $q$ of its gap
returns to the same raw phase, so it cannot appear in a
simple winding piece with B. Each remaining interval subtracts
two phases. Two $q$ moves after it recover the raw starting
phase; hence a gap of length at least two is possible only
when it closes the entire piece at exactly two. If all gaps
have length one, two adjacent intervals already repeat a
phase: from starting phase $i$ their successive boundary
phases are $i-2,i-1,i-3,i-2$ modulo seven. A single interval
with a one-move gap does not close. The only possible
B-winding piece is therefore $O^4 B O^4 q^2$.

In a piece of ordinary and $q$ moves only, a winding covers
every positive ordinary strand, so each such strand is full
(length five). If there is a zero-length strand, take a
positive strand next to one. One adjacent $q$ cannot then
be tight. An ordinary arc of the positive strand is covered
at most once, so the winding has degree one. The same
one-interval/one-gap argument forces $(O^5q)^2$, contradicting
the zero strand. With all strands full, $O^5q$ has order
two; simplicity again forces $(O^5q)^2$. Both $q$ witnesses
wind in this piece.

The two controls close with 11 and 12 distinct good states,
respectively, and have 9 and 10 distinct classes. Contracting
the two $q$ arcs leaves no within-piece repeated slots.
The B control has deficit seven: its strands have deficits
$(1,1,5)$. Intrinsic slack is fourteen, B's unused endpoints
cost eight, and each paid $q$ wastes five, so intrinsic plus
unused slack is 32. After the at-most-five winding bonus
and the base mixed charge of five, its effective charge
is 32. The $q$-only control has deficit zero, and eight
intrinsic units cancel eight winding bonus units.

There is also a length-preserving replacement for each
control, using two ordinary six-rings. In the seven-letter
state notation above, start the two rings at:

| Winding piece (start `1234567`) | Ring starts |
| --- | --- |
| $O^4 B O^4 q^2$ | `6123457`, `7123465` |
| $(O^5q)^2$ | `6123457`, `7123456` |

The two rings intersect in a rotation class and together
contain all of the old piece's classes. In the supplementary
graph, delete the old closed walk and add the two closed
rings. This preserves degree balance and the length twelve.
It preserves connectivity after contracting the mandatory
seven-cycles, because every old attachment is still connected
through the two new rings. The unchanged mandatory arcs and
the new optional good-state edges therefore admit an Euler
trail, which can be expanded along the normalized corridors.

This replacement deletes both repeated permutation arcs.
With the old decomposition kept except for this change,
it preserves $U$ for the $q$-only piece and lowers $U$ by
seven for the B piece. Thus one may eliminate every winding
piece without increasing length or deficit. This is not a
claim that every shortest word already lacks winding; it
gives a representative for a shortest-word search. The
frontier verifier below also accounts for both original
winding pieces explicitly.



### A numeric frontier verifier

The unrestricted cutoff at length at most 5,904 is now
**$U\ge15$**. The new cases $U=13,14$ have maximum budgets
$H=24,27$. The verifier uses the preceding path and cyclic
relaxations with a finite arithmetic ledger for complete
cycle multisets; it does not enumerate long playlists.

The simple A-chain census records each affordable A-only
cycle by the pair $(u,2u+m)$ of its deficit and intrinsic
slack. Select every multiset of nonrotor pairs, with total
deficit $d$, slack $e$, and count $k$. Any remaining A-only
cycles are rotors with both entries zero. For no mixed pieces,
test each possible $X=S-K$ at the minimal $K=k$, which
maximizes the budget $H-X-k-e$ for the path deficit $U-d$.

In the mixed cases, enumerate $P=N-K\ge1$ and the number $b$
of its B-winding controls, as well as each $S\ge P+k$. The
remaining budget and deficit are
\[
 E=H-S-5P-27b-e,\qquad u_{\rm rem}=U-7b-d.
\]
The repeat and tight-forest-bonus allowance is relaxed to
$S-P-k$. Convolve the path table with $P-b$ cyclic tables
at the remaining deficit; the $q$-only winding contributes
zero to both and is represented by the zero cycle entry.
Each resulting lower bound exceeds its budget. The formula
charges the exact winding controls even though the replacement
lemma would let us eliminate them from a search.

| Target deficit | Normalized chain rows | A-only multisets | No-mixed checks | Mixed checks |
| ---: | ---: | ---: | ---: | ---: |
| 13 | 16,285 | 6 | 48 | 48 |
| 14 | 39,818 | 7 | 68 | 68 |

The two transfer programs use fixed-size caches for normalized
masks and omit dominated transitions for a minimum-cost test.
At a fixed pair of shapes and bonus count, an option with no
lower slack and no smaller overlap cannot improve the relaxed
minimum. The full condition still holds without any assumption
about repeat permutations, B corridors, or overlap slack.

Run `node research/dot/verify-endpoint-frontier.js` for these
boundaries. The earlier endpoint verifier covers $U\le12$.
There is no new numerical lower bound on playlist length.

### Deficit fifteen

The unrestricted cutoff is now **$U\ge16$** for a shortest
word of length at most 5,904. At $U=15$, $H=30$. The chain
census has 96,264 rows and the same seven A-only multisets
as at $U=14$. All 89 no-mixed checks fail. No B winding can
fit, since its charge 32 plus one incidence would require
at least 33 units.

Of the 96 mixed checks, the fast transfer settles 88. In the
other eight, discarding distant overlaps leaves a spurious
route through the relaxed graph. They have no nonrotor A-only
cycle and at most five remaining slack:

| $P$ | $S$ | Remaining slack |
| ---: | ---: | ---: |
| 2 | 17 | 3 |
| 2 | 18 | 2 |
| 3 | 10 | 5 |
| 3 | 11 | 4 |
| 3 | 12 | 3 |
| 3 | 13 | 2 |
| 3 | 14 | 1 |
| 3 | 15 | 0 |

For these cases enumerate each piece with its complete
rotation-class mask rather than counting only adjacent
overlaps. The relaxed repeat budget per piece is still
$S-P-k$. A $q$ entry merges its endpoint class during the
scan; a cyclic closing $q$ merges one additional slot.
Record each piece's deficit and intrinsic plus unused
slack, adding the nonnegative $5-\mathrm{bonus}$ charge
for its tight forest witnesses. The deficit-zero $q$
winding control is again included with cost zero. After
convolving the resulting minimum tables, none of the
eight cases admits deficit fifteen within its budget.

The frontier verifier now runs deficits 13, 14 and 15 by
default. To replay only the last boundary, run
`node research/dot/verify-endpoint-frontier.js 15`.
The result is a restriction on any shortest sub-5,905
solution. The optimum itself remains open.

### A shared repeat ledger closes deficit sixteen

The unrestricted cutoff for any shortest word of length
at most 5,904 is now **$U\ge17$**. At $U=16$ the maximum
budget is $H=33$. The filtered chain census has 231,891
rows and ten A-only multisets. There are 116 no-mixed
checks and 137 mixed checks.

**Path without mixed cycles.** The unmarked path relaxation
at $S=K=0$ can attain slack 32 against a budget of 33.
This apparent witness ignores a necessary condition: if
$q=B=0$, the preceding restricted certificate has already
excluded every $U\le23$. In the no-mixed case all $q$ and B
moves must be on the open path. Add a single flag to the
finite graph recording whether either appears; minimize
over marked arrivals only. The bound rises from 32 to 38.
This excludes the open case, without assuming $q=B=0$ for
the general proof. The verifier tests both graph versions
where appropriate.

**Mixed cycles.** The earlier independent convolution lets
each piece use the whole repeat allowance, even though the
actual pieces share it. Let $r_{\rm true}$ be a piece's
within-piece repeated-class slots after the trivial $q$
merges, $b_{\rm true}$ its tight forest-witness count, $v$
its bonus value, and $e$ its intrinsic plus unused slack
(including long-seam charges). If $X=S-N$, at fixed actual
cycle counts the budget identity contains
\[
 \sum(e+5r_{\rm true}-v)+5\bigl(X-\sum r_{\rm true}\bigr).
\]
The last term is nonnegative. Drop it rather than assuming
the entire available budget is used. It is safe to impose
a common cap on the sum using $X'\ge X$, as in the
nonrotor-multiset relaxation, but **not** to add the
discarded penalty with $X'$ in place of $X$.

To make this cheaper than complete-mask enumeration, retain
the local Dijkstra ledger. For a reachable state let $a$
be the adjacent overlap count, and $b$ the observed tight
witness count. For an open path use a lower repeat count
$r=\max(a,b)$. In a cyclic cut use
$r=\max(0,\lceil(a-2)/2\rceil,b+\eta)$, where
$\eta\in\{0,1\}$ allows the cut seam to hide one tight
witness. The cut ignored all seam costs; granting that
possible additional witness as if it had full reward five
is a relaxation. For the open path take $\eta=0$.
The Dijkstra cost already includes $5b-v$ on the observed
part. Add $5(r-b-\eta)$ and the appropriate endpoint
costs. For the actual piece and the choice of $\eta$
equal to the hidden witness count, the result is no
greater than its true charge $e+5r_{\rm true}-v$
and $r\le r_{\rm true}$.

Keep the minimum by $(u,r)$ and convolve over both deficit
and repeat count, enforcing the one cap on the **sum** of
the repeats. The fixed winding pieces use the existing
charges and deficit debits; the ordinary/$q$ double winding
is represented by the zero entry. The shared table rejects
all 137 mixed checks at $U=16$ without requiring a
full-mask fallback. The older eight deficit-15 fallback
cases were also replayed with the shared ledger locally
and remain empty.

Run `node research/dot/verify-endpoint-frontier.js 16`.
This is still a necessary restriction on a shorter
playlist; 5,905 has not been proved optimal.

### Deficit seventeen

The unrestricted necessary deficit rises to **$U\ge18$**
for shortest length at most 5,904. At $U=17$, the
maximum slack budget is $H=36$. The filtered chain
census has 554,653 rows; the affordable A-only pairs
$(u,2u+m)$ and their multiplicities are:

| Pair | Normalized shapes |
| --- | ---: |
| $(0,0)$ | 1 |
| $(2,11)$ | 1 |
| $(6,19)$ | 15 |
| $(6,23)$ | 2 |
| $(8,21)$ | 4 |
| $(8,25)$ | 3 |
| $(8,30)$ | 28 |
| $(10,32)$ | 13 |
| $(10,35)$ | 10 |

There are fourteen nonrotor multisets including the
empty multiset. The 152 no-mixed cases are excluded by
the path transfer, with the prior $q$/B marker when
needed. For example the all-rotor $X=0$ and $X=1$ cases
have marked lower costs 38 and 40 versus budgets 36
and 35. All 189 mixed cases are excluded by the shared
repeat transfer (374 table evaluations), with no full-mask
fallback. Both classified winding pieces are accounted for
by the exact deficit and slack debits.

The local graph preparation now groups prospective following
shapes by their two remaining numeric budgets. For fixed
chain shapes, a long seam's length fixes its cost, bonus,
and special-marker effect. Only the minimum adjacent
overlap at that length can improve the relaxation.
When a cheaper length already has no overlap, later
lengths cannot help. The $q$ and B choices remain
separate. This saves work without dropping any feasible
state from the lower-bound test. The same argument works
with the common repeat cap because relaxing a repeat count
also weakens its nonnegative charge.

Run `node research/dot/verify-endpoint-frontier.js 17` to
check the new boundary. All jumps, repeats and overlap
slack are allowed. This still does not prove a numerical
lower bound of 5,905.


### Deficit eighteen: one remaining branch at exactly 5,904

The necessary cutoff is still $U\ge18$ at length at most 5,904.
At length at most **5,903**, it is now **$U\ge19$**. More
precisely, if a shortest word of deficit eighteen beats 5,905,
it has length exactly 5,904 and has a winding-free
representative with the following properties:

* No mixed cycles and no nonrotor A-only cycles.
* $X=S-K=0$ and $K=S\in\{0,1\}$.
* All $q$ and B moves are on the open path, with at least one
  such move. After the trivial $q$ merges there are no repeated
  class slots within that path.

At $U=18$, $H\le39$. The chain census has 1,317,928 rows and
seventeen nonrotor multisets. Of the 199 no-mixed checks, only
the all-rotor $X=0$ case passes the marked adjacent-overlap
relaxation. Its lower charge is 38; there is therefore at most
one unit left for $K$, and lowering $R$ from 858 to 857 would
leave a budget of at most 34. The finite relaxation does not
certify that any of its surviving paths is physically realizable.

Of the 260 mixed checks, the original shared repeat tables
(509 evaluations) leave two apparent survivors, both with
$P=1$, no nonrotor A-only cycles, and $(S,E)=(1,33)$ or $(2,32)$.
A B winding would lower the deficit by seven under the
replacement above, contrary to the earlier unrestricted cutoff.
A $q$-only winding can be replaced without changing length or
deficit; in these two cases doing so leaves no mixed cycles.
It suffices to test the remaining winding-free mixed pieces.

The cyclic transfer used above drops all slack on the cut seam.
We can instead remember the first endpoint's deficit category
($0$, $1$, or at least $2$). At every arrival, the last endpoint's
category is also known. Compute the cheapest closing charge
over three seam categories: long, $q$, and B. Long can be
charged at the length-three rate (the smallest rate); a $q$/B
closure gets the corresponding endpoint waste and, if tight,
the exact forest charge $5-v_{\rm close}$. Its tight indicator
replaces the old arbitrary hidden indicator. The repeat lower
bound is unchanged, except that it uses this specific hidden
indicator when appropriate. The true closing seam is among
these choices, or has a larger long charge, so no physically
consistent closing route is excluded by this relaxation. We
still do not require the endpoint permutation to match on
closure. Charging the minimum possible closing seam nevertheless
excludes both remaining mixed cases.

Run `node research/dot/verify-endpoint-frontier.js 18` for this
classification. The 5,905 construction remains the best
witness in this repository; these restrictions are not an
optimality proof.

### Deficit eighteen: the path needs at least five joins

In the remaining 5,904 case, cut the open path at every $q$,
B or long corridor. The pieces are the same normalized A-chains
as before. The exact check now excludes **one through four
joins**. Zero joins was already excluded by the $q$/B marker.
The check relabels each chain into the actual path and carries
the whole 720-class mask. It discards only the class merge
inherent in a $q$ join, not other overlaps. All possible
maximum-overlap corridors are enumerated, including long
ones; the small suffix table uses endpoint categories merely
as a lower bound for pruning.

| Joins | Exact prefixes visited | Complete paths |
| ---: | ---: | ---: |
| 1 | 975 | 0 |
| 2 | 32,442 | 0 |
| 3 | 572,560 | 0 |
| 4 | 6,848,194 | 0 |

There is also an upper bound on the number of joins in this
branch. Let $C$ and $K$ count the ordinary rings and rotors,
$A_p$ count A joins inside the open path, and $T_j$ count its
long corridors of length $j$. The full open-path charge is
$39-K$, and there are no tight $q$/B joins at $X=0$. The
charge formula gives
\[
 A_p=37+K-B+4\sum_{j=3}^6 T_j+\sum_{j=3}^6 5(j-3)T_j.
\]
Combining this with $O_p=5(A_p+B+q+\sum T_j+1)-18$
and the optional spelling length gives
\[
 C+7K+q+6T_3+12T_4+18T_5+24T_6=102.
\]
A non-tight $q$ requires at least one missing ordinary step
on some endpoint strand, and a non-tight B requires at
least two. Each strand has at most two incident joins.
Consequently $q+2B\le36$, and the preceding identity gives
$q+6\sum T_j\le102$. Together these give at most 47 joins.
The exact count range still open here is **5 through 47**.

The special packed chain `55555` has deficit and intrinsic
slack zero and visits 30 classes. Between two such chains
the only cheap non-tight joins are length-three corridors.
Exactly two of their eight normalized choices keep the two
masks disjoint. There are 2, 4, 8, and 0 disjoint extensions
of one, two, three, and four consecutive length-three joins
between these packed chains. Thus five such packed pieces
in succession require a repeat or a more expensive join.
At each of the three surviving lengths, every spelling
covers the same class set and there are only two exit states.
Thus a maximal cheap packed run can be represented by two
exact transitions per surviving length rather than one per
spelling. The bounded checks above did not rely on this
compression.

#### Completing a path with rings

Contract all classes of a candidate path to one root. At
$X=0$, selected rings and the optional rotor must form a
tree in the class/piece incidence graph. In particular a ring
touching a current component twice creates a cycle. Filter
such rings, build the remaining incidence graph, and check
connectivity. An incidence bridge separating two required
class components forces its ring. Contract all forced rings
and repeat. Two forced rings creating a cycle prove that
the candidate cannot be completed. If propagation neither
finishes nor contradicts it, branch on the rings incident to
one unresolved component or report undecided.

For $K=1$ there is a cheap screen before choosing a rotor.
With the root already contracted, partition the classes by
connectivity in the relaxed graph of eligible ordinary
rings. A viable rotor must meet each part. For a part with
$n_i$ class vertices and $a_i$ rotor ports, its selected
ordinary rings form a forest with $a_i$ roots, so
$n_i-a_i$ is a nonnegative multiple of five. After fixing a
rotor, the same forced-ring propagation applies.

The controls reconstruct a 5,905 word from the record's
supplementary path and its 66 rings and check all 5,040
permutations. They also replay valid contracted subforests and
synthetic positive one-rotor controls. Among 400 one-class
perturbations of the record root mask, the old ring-union
check rejects 253. The new forced-ring test rejects another
102 without branching. The perturbations are only test
masks, not candidate playlists.

Run `node research/dot/verify-u18-rooted.js` for the bounded
path checks and ring controls. Pass a single integer to try
a different number of joins. A surviving path profile need
not have a completion. The verifier never equates a
computational cutoff with an impossibility proof.

### Deficit eighteen: five joins excluded, and a 35-join ceiling

A disjoint run of consecutive zero-deficit, zero-slack
`55555` chains linked by length-three seams has the same
footprint for each fixed surviving length. For each of
the lengths one, two and three, the two possible actual
exit states are represented by using corridor index 0
throughout, or index 6 only on the last join. The replay
checks that both representatives really occur among the
disjoint paths. Replacing a maximal run by the matching
representative preserves its entire class footprint, entry,
exit, joins, deficit, charge, and spelling length. The
verifier now applies this rule, and memoizes the exact
single-join suffix choices subject to the adjacent masks,
while still testing the complete path mask at each step.

The revised scan replays depths one through four and
excludes **five joins** as well. At depth five six disjoint
shards of the normalized first-block list visited
62,021,946 feasible prefixes and found no complete path
(473,849 starting shapes; no cutoff). A path must now
have at least six joins.

There is also a tighter upper bound. Divide the special
joins into runs along ordinary strands, so two joins share
a strand only when they both touch that very strand. An
ordinary strand of length $\ell$ contributes $5-\ell$
units of deficit. Every contiguous subrun with $m$ special
joins must have total deficit at least $m$ on its $m+1$
incident strands:

1. Otherwise choose a violating interval minimal under
   inclusion. Each end strand has deficit zero, since
   removal of its incident join leaves a non-violating
   proper subinterval. No internal deficit can be zero:
   splitting at a zero would leave a shorter violation
   on at least one side. Thus all internal deficits are
   exactly one.
2. A single join between deficit-zero strands is tight
   and cannot occur at $X=0$. In a longer minimal violation
   all joins must be $q$, since a B would need an endpoint
   deficit at least two to avoid being tight.
3. The resulting word is $O^5 q (O^4 q)^k O^5$ for $k\ge1$.
   Ignoring only the trivial $q$-endpoint merges, the
   normalized controls for $k=1,\ldots,5$ first revisit a
   class at physical move 16, 21, 26, 31, and 35,
   respectively. For $k>5$, move 35 lies in the next
   internal $O^4$ rather than the final $O^5$; the prefix
   through that move is identical. Thus all such words
   contradict $X=0$.

Different runs have disjoint sets of incident ordinary
strands, so $q+B\le U=18$. Since
$C+7K+q+6T_3+12T_4+18T_5+24T_6=102$, there can be at
most 17 long joins if $K=0$, or at most 15 if $K=1$.
The open counts are now **6 through 35** (up to 33 in the
one-rotor case). The length optimum remains unresolved.

#### Repeated classes pay for extra special joins on any open path

The special-join estimate also works with repeats. For an
open path let $U_p$ be the sum of its ordinary-strand
deficits and $r_p$ the number of repeated class slots after
trivial $q$ merges. Then
\[
q_p+B_p\le U_p+r_p.
\]

Process each run of special joins along its consecutive
ordinary strands. Keep the current segment class-disjoint
after trivial $q$ merges. If the next whole strand would
create a repeat, cut the seam before it and reset the
segment to that strand. Each cut can be charged to one
repeated class slot in the new strand: that slot already
occurred in the preceding segment, and it is not the
trivial $q$-merged start. Charged slots for different cuts
are distinct. In particular a boundary slot shared through
$q$ is never charged as the new strand's start. Thus at
most $r_p$ seams have been cut across all runs.

No uncut join in any resulting segment is tight. The
two minimal tight controls $O^5qO^5$ and $O^4BO^4$
repeat a class even after the trivial $q$ merge (11
slots in 10 classes and 10 in 9, respectively). A longer
tight B strand contains one of these $O^4BO^4$ subwalks.
The preceding minimal-interval argument therefore bounds
the special joins in each segment by its strand deficit.
Every whole ordinary strand is counted at most once, so
the uncut special joins number at most $U_p$. Restoring
the cuts proves the inequality. This assertion is for
open paths, not cyclic windings.

### Deficit eighteen excluded at any join count

The unrestricted necessary cutoff for any shortest word of
length at most 5,904 is now **$U\ge19$**. This closes the
whole previous deficit-eighteen frontier, not just a fixed
number of joins.

The earlier classification reduces $U=18$ to $R=858$,
$X=0$, no mixed or nonrotor A-only cycles, and $K\in\{0,1\}$
rotors. In this branch the open-path charge is exactly
$39-K$. Cut the open path at every long seam, retaining
maximal components whose joins are all $q$ or B. An isolated
A-chain is also a component. The whole charge is the sum
of component charges plus the long penalty
$W=\sum_{j=3}^6 5(j-3)T_j$. This splitting accounts for the
endpoint weights exactly: each endpoint incident to a long
seam is charged by its component instead of by that seam.

For an isolated A-chain with deficit $u$, its endpoint-inclusive
charge is $2u+m$. The complete affordable census
($u\le18$ and intrinsic charge at most 39) has $m\ge0$.
For any component that contains a special join, a marked
adjacent-mask transfer, using **only** $q$ and B, gives these
lower charges at deficits $0$ through $18$:
\[
 \infty,\ 8,\ 7,\ 10,\ 10,\ 14,\ 14,\ 18,\ 18,\ 22,\
 23,\ 27,\ 27,\ 31,\ 31,\ 35,\ 36,\ 39,\ 43.
\]
Every affordable component appears in the transfer: intrinsic,
seam and endpoint charges are nonnegative, and the only
geometric relaxation is to check neighboring masks instead
of the whole component mask. The cap of 39 on partial
charge cannot discard a component of total charge at most 39.

Every special component therefore costs at least $2u+2$.
Since the whole budget above $2U=36$ is at most three and
the prior marker requires a special join, there is exactly
one special component and $W=0$. All other joins are
length three. The special component can have only
\[
 u\in\{2,4,6,8,10,12,14\}.
\]
The special-run bound $q+B\le u$ applies to this
class-disjoint open component. The exact mask verifier
checks each join count from one through $u$ for each of
the seven permitted deficits. The 56 checks give only
29 central spellings with charge at most $2u+3$; none has
more than two joins.

If a core spelling has excess $\delta$ over $2u$, the
A-chains in the two remaining wings have total deficit
$18-u$ and total $m$ at most $3-\delta\le1$. There are just
three $m=0$ shapes and fifteen $m=1$ shapes in this
range. Enumerate the right wing forwards from the core's
last raw state and the left wing backwards from its reversed
first raw state. Spelling reversal preserves ordinary
and special move types and maps any maximal corridor
to another of equal length. It reverses the class circles.
This lets both wing enumerations use the same exact physical
length-three catalogue. Reject class overlaps with the
core and inside a wing. At each wing layer equal resource
totals, full mask and actual exit state give identical
future options, so retain one representative. Include
empty wings and require the two wings to be disjoint and
their deficits to sum to $18-u$. The number of rotors is
$K=3-\delta-m_{\rm left}-m_{\rm right}$. Check the
resulting join spelling and ring count against $R=858$.

After resource matching, 27,434 wing-pair tests give
168 class-disjoint combinations. Their join counts range
from six to eleven. They reduce to 118 distinct complete
path masks (all $K=0$). Each one fails the ordinary-ring
connectivity test: after the path is contracted and rings
meeting it twice are removed, required classes remain
in distinct components. No covering search or cutoff is
needed to reject any of the 118 masks. An independent full
six-join scan across eight root shards produced 52
spellings and the same count of 22 rejected root masks
at that join count.

Run `node research/dot/verify-u18-complete.js` to replay the
census, relaxed charge table, exact core enumeration,
physical assembly and connectivity tests. Together with
the earlier unrestricted cutoffs, this excludes every
deficit through eighteen. It does not yet establish the
optimal length.

### Deficit nineteen excluded by charging cuts to repeats

The unrestricted necessary cutoff for a shortest word of
length at most 5,904 is now **$U\ge20$**. The proof below uses
one full shape census, a small physical test for the repeated
cases, and a core/wing search for the repeat-free case.

Take a winding-free representative using the earlier ring
replacement. A B winding would lower the deficit to a case
already excluded. Write $P=N-K$, $X=S-N$, and let $d_A,e_A$
be the total deficit and intrinsic slack of the A-only
cycles. For the open path and the $P$ mixed cycles define
the discounted charge
\[
 g=2u+\sum m+W_i-4q_i-5B_i,
\]
with the sum over the piece's A-chains. In this notation the
exact score identity is
\[
 H=K+6P+6X+e_A+\sum g.
\]
At $U=19$ the slack budget is $H\le42$. The complete
A-chain maxima give $m\ge 2(u\bmod2)$ for $u\le19$.
Every affordable A-only cycle has even deficit, and each
nonrotor has $e_A-2d_A\ge5$ when counted by itself.

**Turning repeats into cuts.** Split at each long seam,
retaining the long penalty. Within a resulting open segment,
scan whole A-chains in order. Each individual A-chain has
distinct classes, since its omitted letter stays fixed.
Keep a class-disjoint segment after the trivial $q$ merges.
If the next A-chain introduces one or more nontrivial
repeated slots, cut its incoming special seam and start a
new segment with that chain. Charge a cut to one of those
slots. Different cuts use distinct slots, and the total
across pieces is at most $X$. Cutting a $q$ adds four to
the summed discounted charge; cutting a B adds five.
These statements follow directly from the charge formula:
all chain losses remain the same, and the cut rebate is
no longer present.

For a mixed cycle with long seams, start by cutting those
seams, which does not break a trivial $q$ merge. Its charge
is the sum of the resulting open segment charges plus
the long penalty. For a mixed cycle without long seams,
if it contains A, cut at an A. This divides an A-chain
in two, removing one A and increasing the total chain loss
by five. Otherwise, if it contains B, cut at a B, removing
that seam's rebate of five. Neither cut is a $q$ merge or
changes the ordinary-strand deficits. The resulting open
piece's charge is five more than the original cycle charge.
The only remaining form is an ordinary/$q$ cycle, whose
charge is $4u$: it has one A-free strand per $q$.
For this form use $4u\ge 2u+2(u\bmod2)$ directly.

In a disjoint open segment with special joins, the marked
adjacent-mask lower table gives excess over $2u$ at least
two for even deficit and at least four for odd deficit.
The table here extends the preceding proof to $u=19$;
at $u=18,19$ the lower charges are 40 and 44. For
$u=19$, a reported minimum above 42 simply shows no
affordable marked path; all partial terms in the transfer
are nonnegative. A segment with no special joins is one
A-chain and uses its ordinary loss bound instead.
An affordable piece is included: each original intrinsic
charge is at most $H$ by the nonnegative endpoint ledger.
For a derived segment of putatively smaller charge, each
of its intrinsic charges is at most that segment charge,
so the same census suffices after the initial cycle cut.

The remaining total deficit $19-d_A$ is odd. At least two
units of excess therefore survive in the sum of the
class-disjoint segment bounds. With at most $X$ repeat
cuts (each worth at most five), and at most five lost
per mixed cycle at its initial cut, the score satisfies
\[
 H\ \ge\ 40+P+X+K+e_A-2d_A.
\]
Hence there is no nonrotor, $R=858$, and $P+X+K\le2$.

**The remaining mixed cases.**
If $X=0$ and $P>0$, every mixed cycle must take the
initial charge-five cut or the score is already too high.
At least one special join remains in each such cut cycle:
cutting an A removes no special join, and a cycle with no
A and only one B cannot restore its omitted letter using
ordinary moves. Thus a disjoint special segment survives.
Across all the pieces, a surviving special segment costs
at least four excess units: an odd one costs four itself,
and an even one costs two in addition to the odd deficit
elsewhere. After the best cycle discounts, the budget in
these cases leaves at most three excess units.

If $X>0$ and $P>0$, the bound leaves only $P=X=1$, $K=0$.
Equality forces the initial charge-five cut, exactly one
repeat cut at a B, no long penalties, and only two total
excess units. There can be no surviving special segment.
If the initial cycle cut was an A, the cycle would have only
one B and no other special join, which is impossible.
Otherwise the original cycle had exactly two B joins and no
$q$. After cutting at the first B, the remaining B separates
two A-chains with total $m\le2$, with exactly one repeated
class across the seam. The small physical-pair test below
rules this out.

**The remaining open-path repeat cases.**
For $P=0$ and $X=1,2$, exactly $X$ repeat cuts are needed:
one missing cut would cost five additional units, more
than the available overhead. Even with all cut savings,
the disjoint segments have at most three excess units,
so no special join survives in them. There is no long
penalty. For $X=1$ the original path thus had either one
$q$ with total $m\le2$, or one B with total $m\le3$.
For $X=2$, parity and the budget force two B joins and
total $m=2$. In all these patterns each cut seam has
exactly one nontrivial repeat between its immediate
A-chains: the preceding cut reset the scan, so only a
single chain precedes it in the current segment. Each
cut creates at least one repeated slot and their sum
is at most $X$. The normalized physical test covers 602
$q$ pairs with total $m\le2$ and 2,630 B pairs with total
$m\le3$, in both cases with total deficit at most 19.
Their smallest nontrivial overlaps are ten and nine
respectively, excluding every singleton-overlap pair.

**The repeat-free open path.**
Here $P=X=0$, and the earlier restricted proof requires a
special join. There can be at most one special component:
two cheap even components would already cost four excess
units and leave odd deficit to another component; an odd
special component costs four by itself. The marked
adjacency table leaves only deficits 4, 6 and 8 for a
disjoint special component of excess two, and direct
whole-mask enumeration gives none. Thus an even core
costs at least three and must leave at least two more
units for an odd wing chain, which is unaffordable.
An odd core uses the whole excess of four, forcing
$K=0$, all outside chains with $m=0$, and length-three
joins to and inside both wings. Eligible core deficits are
3, 5, 7 and 9. The exact core replay gives 56 spellings.
At 49,626 resource-compatible wing-pair tests, 128
class-disjoint paths reduce to 80 distinct masks. Every
one disconnects the eligible ordinary-ring incidence
graph; no search cutoff is used to reject them.

Run `node research/dot/verify-u19-complete.js` for the shape
maxima, the marked charge transfer, the exact core
enumerations, the small seam-pair test, and the physical
ring-closure checks. This is a further structural cutoff,
not a new numerical lower bound on playlist length.

### Deficit twenty excluded, including the two-rotor case

The unrestricted necessary cutoff at length at most 5,904 is
now **$U\ge21$**. The same repeat-cut calculation works for
this even total, but the disjoint components, repeated seam
tests and rotor completions require a larger census.

At $U=20$, $H\le45$. The complete A-chain maxima again give
$m\ge2(u\bmod2)$. The affordable A-only cycle census still has
$e_A-2d_A\ge5$ for a nonrotor. Use the winding-free representative
and the same $P,X,K$ and discounted charge $g$ as in the preceding
proof. Let $J\le P$ count mixed cycles that take the initial
charge-five cut at A or B. Long-containing cycles can instead
be split at long seams; ordinary/$q$ cycles have charge $4u$
directly. Let $c\le X$ count the repeat cuts and $c_q\le c$
their $q$ cuts. Keep $W$ for long charges, and let $\Delta$ sum
the excess over $2u$ of all the resulting class-disjoint
segments, including the excess of any ordinary/$q$ cycle.
Then the exact charge bookkeeping gives
\[
 H=40+P+X+K+(e_A-2d_A)+W+\Delta
      +5(P-J)+5(X-c)+c_q.
\]
All terms after 40 are nonnegative. A nonrotor contributes at
least five and also uses one unit of $K$, so none fits.
Since $H$ changes by five with $R$, the only length below 5,904
that could satisfy the lower bound is 5,903 at $H=40$. In that
equality case $P=X=K=0$ and $\Delta=W=0$; the earlier restricted
proof requires a special join but any special component
has positive excess. Thus here too $R=858$ and $H=45$.

A missed initial cycle cut or an unspent repeat cut would each
cost five units plus its positive $P$ or $X$ term. Consequently
$J=P$ and $c=X$. In particular all true repeated slots are spent
on repeat cuts, and every surviving mixed cycle is a special
cycle opened at A or B, with no long seam.

The special-only adjacent-mask charge table at $u=20$ gives
44, or excess four. The earlier possible even excess-two
deficits (4, 6 and 8) remain excluded by the exact core tests.
Hence a true disjoint special component has excess at least
three, and an odd one has excess at least four. At most one can
fit. In fact one must survive. If no special component survives
and there is a repeat cut, its two adjacent A-chains have total
$m\le4$ and meet in exactly one nontrivial slot. This is excluded
by the physical pair check (35,719 ordered pairs at each type,
checked up through total $m=5$; the minimum overlaps are two
for $q$ and three for B). With no repeats, a mixed cycle must
retain a special join after its initial cut: cutting an A
leaves all special joins, and with no A, a single B alone could
not restore the omitted letter. The other possibility, an open
path alone with no special join, is excluded by the earlier
$q=B=0$ proof.

The unique surviving special component has even deficit.
An odd one would require excess four plus at least two in
the rest of the (odd-deficit) components. Since its excess
is at least three, $P+X+K\le2$, and all long seams are length
three. Any repeat cut must immediately touch the special
component: otherwise its neighboring A-only segments again
force a singleton-overlap pair with low $m$. There can be at
most one mixed cycle, since every mixed cycle must contain
the surviving special component or else include a forbidden
repeat cut between two singleton A-chains.

The exact special-component census at deficits 2 through 16
gives 958 even core spellings of excess at most five. At
deficits 18 and 20, use the reversed adjacency lower table
as a suffix bound for the full-mask scan. Reversal preserves
the move types and the charge, and the table is computed for
every normalized ending A-chain and residual deficit. Removing
the already paid current-chain intrinsic term gives a lower
bound on the remaining charge. It is only a bound: the scan
still tests actual raw phases and the complete physical mask.
There are 18 more spellings at deficit 18 and six at deficit
20, all of excess five.

For the open-path cases attach one A-chain at each required
repeat cut, allowing exactly one nontrivial repeated slot
per cut. If $X=2$, both cuts are B and must be on opposite
sides of the core. Then attach the two physical length-three
wings as before. The total budget fixes $K$ after the wing
losses, and the code checks the ordinary-ring count and
optional spelling length. In the mixed case the core is
on the cycle; optionally attach its one repeat-cut A-chain
and test whether a real A or B closes the raw state.
No mixed profile closes, and the open assembly leaves
no physical profile with $X>0$.

Of 8,656,449 resource-compatible wing pairs, 11,766 are
class-disjoint. They give 7,491 distinct completion profiles.
Ordinary-ring connectivity rejects 6,809, forced incidence
forest checks reject another 668, and the two-rotor check
rejects the remaining 14. In each of those 14 cases some
outside class is on no eligible ordinary ring and on no
eligible rotor. The verifier also includes positive trees
with two rotors, to check that the extension does not reject
rotor pairs merely because they need two distinct attachments.

Run `node research/dot/verify-u20-complete.js` for the census,
core, pair, assembly, and ring tests. This proves the
structural cutoff, not that 5,905 plays are optimal.

### Deficit twenty-one excluded by the odd excess budget

The unrestricted necessary cutoff at length at most 5,904 is
now **$U\ge22$**. The proof keeps all repeats, overlaps and
corridor lengths within their exact score budget.

At deficit 21, the exact repeat-cut bookkeeping gives
\[
 H=42+P+X+K+(e_A-2d_A)+W+\Delta
      +5(P-J)+5(X-c)+c_q,\qquad H\le48.
\]
The complete chain census through 21 again gives
$m\ge2(u\bmod2)$. Every affordable A-only cycle has even
deficit and every nonrotor has $e_A-2d_A\ge5$. Since the
residual deficit is odd, $\Delta\ge2$. Thus there is no
nonrotor, $H=48$, $J=P$, $c=X$ and $W=0$: neither a missed
cycle cut, an unspent repeat cut nor a positive long penalty
fits. This also excludes the same deficit at any shorter
length.

A surviving special component has excess at least three
if even, by the preceding exact excess-two exclusions
and the new charge table. If odd it has excess at least
four. There cannot be two: two even components would
still leave odd deficit elsewhere; an odd and an even
already cost at least seven; and two odd cost at least
eight. In the absence of a surviving special component,
any repeat cut would join two adjacent A-only chains
of total $m$ at most five and would carry exactly one
nontrivial repeat. The updated finite pair test, with
36,443 ordered pairs per seam type, shows the minimum
overlaps are still two for $q$ and three for B. If no
repeat cut is present, a mixed cycle necessarily retains
a special join after its initial A/B cut, and the open-only
case with no special join was excluded by the restricted
proof. Thus exactly one special component survives.

Every repeat cut has to touch that component: otherwise
it gives the same forbidden pair. As in the preceding
argument, this gives $X\le2$, with one cut on each side
if $X=2$, and $P\le1$. Each mixed cycle would otherwise
either retain its own surviving special component or
contain a cut not touching the unique component. If there
is a mixed cycle, the special component lies on it.
If $X=2$ with no mixed cycle, parity requires an odd core
of excess four and both discarded joins to be B.
If $P=X=1$, parity likewise requires an odd core of
excess four and the discarded join to be B. The other
possibilities are covered by attaching one A-chain at
each actual discarded join and charging the correct
four- or five-unit rebate.

An even core leaves an odd amount of deficit outside it
and therefore needs at least two more units of loss.
Consequently we enumerate even cores only through excess
four and odd cores through excess six. The exact core
calculation gives 254 even cores through deficit 16
(and none at 18 and 20 at the smaller cap, by the
previous replay). It gives 2,748 odd cores through
deficit 15. The reversed adjacency table and physical
mask scan add 36 at deficit 17 and eight at deficit
19, all of excess six, and none at 21. There are
3,046 core spellings in total. The lower table at
deficit 21 is 48; the whole-mask check of that boundary
returns no core.

All two-wing completions use the actual length-three
corridors, their full masks, and, where necessary,
actual singleton-overlap extensions at the repeat cuts.
As in the preceding proof, obtaining a physical path is
only a necessary step. The remaining ordinary rings and
rotors still have to connect its class mask. The allowances
force $K\le2$. For any mixed candidate, close the constructed
core at a literal A or B before attempting completion.

No constructed mixed core closes at A or B, and there is
no physical open path with a repeat cut. The open proof
matches 21,414,286 resource-compatible wing pairs.
Of these, 24,420 are physical, giving 15,138 distinct
mask-and-rotor profiles (all with at most one rotor).
Ordinary-ring connectivity rejects 14,512; the incidence
forest test rejects the other 626 without a search cutoff.
No profile requires the two-rotor fallback at this boundary.

Run `node research/dot/verify-u21-complete.js` to replay
the census, seam-pair check, exact cores, physical joins
and completions. The finite replay at the two largest
even core deficits calls on the preceding deficit-twenty
check, which excluded all cores there through excess four.
This is a structural cutoff; the optimum is still open.

### Deficit twenty-two: the two-component branch is empty

Deficit 22 is **not** yet excluded by this result. Any such
shortest word of length at most 5,904 must have exactly one
surviving special component in the winding-free, repeat-cut
decomposition.

The budget identity now reads
\[
 H=44+P+X+K+(e_A-2d_A)+W+\Delta
      +5(P-J)+5(X-c)+c_q,\qquad H\le51.
\]
The A-chain maxima through 22 still give $m\ge2(u\bmod2)$.
A nonrotor uses at least five in $e_A-2d_A$ and one in $K$.
The disjoint special-component excess is at least three when
even and at least four when odd: through 21 use the preceding
exact checks and charge tables. At 22, the new capped
special-only transfer finds no path of charge at most 46;
a hypothetically cheaper path would have every intrinsic
term at most 46, so the thin census suffices for this bound.

If an initial cycle cut or a repeat cut is missed, the
five-unit penalty and its positive $P$ or $X$ leave at most
one unit of excess. There is no surviving special component.
Any repeat cut is then between two A-only chains. In the
only possibility with $X=2$ and a cut to test, exactly one
cut is made, it is B, and the two chains have total $m=0$.
They would need overlap at most two, whereas the physical
minimum at that loss is 27. With $X=1$ a cut requires
overlap at most one, also impossible at the available loss.
A cycle cut at A or B leaves at least one special join.
A pure ordinary/$q$ cycle with zero excess is a winding
case already removed. Thus the missed-cut alternatives
reduce to the already excluded $q=B=0$ case.

With $J=P$ and $c=X$, any positive long penalty leaves at
most two excess units and likewise rules out a surviving
special component. The remaining cuts would have to be
between A-only chains with singleton nontrivial overlap
and very small $m$, again impossible. Hence $W=0$.
For the same reason a special component must survive even
at $W=0$: a $q$ cut has budget for at most total $m=5$,
and a B cut at most total $m=6$. The pair verifier checks
123,092 normalized ordered pairs per seam type through
$m=6$. The only singleton overlaps are $q$ pairs at
$m=6$, which are over budget for a $q$ cut. With no
special component and no cuts, the earlier restricted
proof applies. These observations also eliminate a
nonrotor (its six units leave no room for the component)
and make the length exactly 5,904.

At most two special components fit. In the two-component
branch both must be even: an odd/even pair needs at least
seven excess units and leaves odd deficit to a third
segment, and two odd need at least eight. Thus their
excesses are 3+3 or 3+4. There are 254 exact even spellings
through excess four on the relevant deficits; these are
the previous core census filtered at this smaller cap.
A component of deficit 22 cannot be part of a two-component
solution because the other component has positive deficit.

For a mixed cycle with two components in total, necessarily
$P=1$, $X=K=0$, and both have excess three. No excess-three
component closes at the required literal A or B seam. In the
open case without repeats, take one component, a possible
transit of unmarked A-chains, one length-three join into the
second component, and both outer wings. Check the physical
states and whole masks. Reversal allows ordering the two
bodies by (core excess, body deficit). If $X=1$, both cores
have excess three, $K=0$, the discarded seam is B, and all
A-only chains have $m=0$. Check B directly between the cores
or attach its singleton-overlap A-chain to either end of a
core, before the T3 transit and wings. Neither variant gives
a physical body.

The exact two-core scan has 50,669 disjoint bodies and
14,402 resource-compatible pairs of wings. Of these,
1,438 are class-disjoint, giving 983 distinct masks.
Ordinary connectivity excludes 968, and forced-forest
propagation excludes the other 15. No completion is left
undecided. Run `node research/dot/verify-u22-two-replay.js`
for this finite branch. The single-core case remains open.

#### A single component of excess three or four is also excluded

The cheap single-core frontier is now closed at both
excesses three and four. The one surviving component at
deficit 22 must therefore have **excess at least five**.

The old physical core census contains every eligible
component through excess four below deficit 22. At
deficit 22, split the census by intrinsic charge per
A-chain. On the thin side with all terms at most 46,
the full-budget adjacent-mask transfer gives lower charge
49, so it excludes excess three and four. On the heavy
side there is exactly one term of charge at least 47.
That term has deficit at least 11, since the intrinsic
charge of an A-chain is at most $4+4u$. All remaining
terms, their seam waste, and the outside endpoint weights
have total charge at most four. The exact tail catalogue
exhausts both sides at deficits up to 11 and charges up
to four, using the 31 affordable small shapes. This gives
29 tails including eligible empty tails. For each expensive
central chain and resource-compatible tail pair, check the
left mask in reversed orientation, the right mask in
forward orientation, and all intersections with the central
mask. There are 249,584 eligible expensive central shapes
and 673,654 compatible tests; none gives a physical core
in the checked even deficits (20 or 22) through excess
seven. There is no expensive term at the smaller even
deficits, and all required odd thresholds were checked
in the preceding deficit-21 proof.

The 29 excess-three and 281 excess-four spellings can
now be assembled with their actual repeat-cut extensions
and length-three wings. To reduce redundant work, reverse
the whole physical word when necessary so the left wing
has no greater total loss than the right. Its loss is
then at most half the remaining budget. This orientation
does not limit either wing's individual deficit; the sum
must be the exact remaining deficit. A prospective right
wing must be extendable to some resource-compatible
left wing, and the final pair is checked for full
mask disjointness. All cyclic attempts fail the literal
A/B closure, and no repeat-cut open profile survives.

At excess three, 18,832 physical combinations give
14,231 distinct mask-and-rotor profiles. At excess
four, 42,034 combinations give 29,708 distinct profiles.
Every profile fails completion. Some require three rotors;
the generalized check can reject when an outside class
has neither an eligible ring nor any individually eligible
rotor. Exact rotor tuple and rooted-forest checks are
available if this necessary test does not settle a mask.
Positive three- and four-rotor controls verify the
extension. No profile was rejected by a time or node cutoff.

Replay these branches with
`node research/dot/verify-u22-two-replay.js --cheap`.
The remaining single-core cases of excess five through seven
are not excluded here. The unrestricted cutoff is still
$U\ge22$.

#### Deficit twenty-two is now fully excluded

The unrestricted necessary cutoff at length at most 5,904
is **$U\ge23$**. With the two-core branch and excesses
three and four already closed, the remaining check is a
single component through excess seven.

An even core can spend all seven units. An odd core
leaves odd deficit outside and therefore at least two
more units of A-chain loss, so it spends at most five.
The preceding odd-core replay already includes all such
cores (562). For even deficits through 16 an exact
special-only scan gives 11,592 spellings. The thin
special-only census gives another 365, 164, and 50
at deficits 18, 20 and 22 respectively. Its terminal
charge bound at deficit 22 is 49. The expensive-chain
test described above excludes every even core using an
intrinsic term over 46 through this range. Thus the
complete bank contains 12,733 viable core spellings.

For the higher-deficit thin cases, tabulate the actual
normalized next-chain shapes by resource and reversed
adjacent-mask suffix bound. This table is only a
pruning bound. At each physical prefix, map its class
mask back to the next chain's normalization separately
for $q$ and B. Test it against each candidate before
relabelling the full accepted mask. The final test uses
every class the path visits, and preserves its actual
exit state. An encoded strand word includes a radix-six
leading sentinel; this is injective at the observed chain
lengths, and gives exact word lookup for reversal. The
smaller streamed catalogue agrees byte for byte, after
sorting, with the independent fixed-join enumerations
through deficit 14.

The repeat-cut bookkeeping still allows at most two cuts
touching the surviving core, one at each side if there
are two. Test both $q$ and B when their exact rebates
fit, requiring one nontrivial repeated slot at each
extension. For a mixed cycle, there is at most one such
cycle and the core belongs to it. Test its actual raw
closure at A or B before considering the other pieces.
None of the 3,830 prospective mixed bodies closes.
No open path with a repeat cut is physically feasible.

For the open cases, couple the core and exact T3 wings
and then test the ordinary-ring and rotor completion.
Across the full single-core scan there are 101,460
distinct mask-and-rotor profiles: 89,452 with no rotor,
11,122 with one, 798 with two, and 88 with three. The
connectivity, coverage and forced-forest tests settle all
but 18 immediately. For those, exact rooted-forest
branching finds impossibility, including the eligible
rotor alternatives. Its largest visited node count for
any of the 18 profiles is 9,387. No search crosses the
10,000-node limit or returns undecided. In particular
none is rejected merely for reaching the limit.

Run `node research/dot/verify-u22-complete.js` for the
complete single-core check, and the two-core replay
above for the other branch. This excludes every deficit
through 22, not every playlist shorter than 5,905.

### Deficit twenty-three excluded

The unrestricted necessary cutoff for a shortest word of
length at most 5,904 is now **$U\ge24$**. This extends the
previously restricted cutoff through the cases with extra
permutation arcs and B corridors.

At $U=23$, the winding-free repeat-cut ledger has base 46
and at most eight additional units. The complete A-chain
maxima still give $m\ge2(u\bmod2)$. Affordable A-only cycles
have even deficit and nonrotors have loss at least five.
The odd residual deficit thus requires $\Delta\ge2$.
A disjoint special component needs excess at least three
when even and four when odd. These bounds through 22 are
from the preceding replays. At 23 the thin special transfer
gives charge 52, and the heavy case below is empty.

A missed initial cycle cut or unspent repeat cut costs
five plus its positive $P$ or $X$ term. The odd margin
permits only $P+X=1$ and $\Delta=2$, with all other extra
terms zero. A special component cannot survive: if even,
its excess plus the remaining odd loss is at least five;
if odd, its own excess is at least four. There is no
repeat cut to test. With $X=1$ it would be the missed cut,
and with $P=1$ there is no $X$. In the mixed case the
pure ordinary/$q$ cycle has excess $2u$ and can only have
deficit zero or one. The zero case is a removed winding.
At deficit one its only short strand has length four;
every $q$ must be non-tight, so it can have at most two
strands. Neither $O^4q$ nor $O^4qO^5q$ closes. If the
mixed cycle is instead split at long joins, no special
can remain there or in the open piece. The remaining
$q=B=0$ case is already excluded. This proves $J=P,c=X$.

A positive long penalty would leave at most three excess
units, again too little for a surviving special component.
Any actual repeat cut would then join two low-loss
A-only chains with singleton overlap, which the pair
test below excludes. With no repeat cut, an initial A/B
cycle cut cannot remove every special join; so the rest
is the previously excluded unmarked case. Thus $W=0$.
The five-unit nonrotor loss and one unit of $K$ similarly
leave just two units and neither a special component nor
an affordable cut, excluding nonrotors. Reducing $R$
below 858 also leaves insufficient margin for a special
component or an affordable cut. We use $R=858$ below.

**No surviving special component.** The normalized pair
census checks 394,932 ordered pairs per seam type through
total A-chain loss seven. The first singleton overlap is
at loss six for $q$ and loss seven for B. If $P>0$ or
$X>1$, a cut between unmarked components would have less
loss available. If $P=X=0$, the restricted proof applies.
The only remaining case is $P=K=0$, $X=1$, with one
discarded $q$ of total loss six or one discarded B of
total loss seven. The two chains must have odd combined
deficit because all other chains are neutral. This gives
12 distinct bodies, four numeric wing matches, and no
class-disjoint match.

**Two surviving special components.** Three cannot fit.
Two even components both have excess three and leave two
units of odd neutral loss. With one even and one odd,
the possibilities up to reversal are (3,4), (3,5), (4,4).
Two odd cores need additional odd loss elsewhere and
do not fit. Only (3,4) leaves room for a mixed cycle,
a rotor or a repeat cut. No permitted mixed core closes
at its actual A/B seam. The only repeat-cut possibility
is one B, directly between the cores or at an adjacent
zero-loss chain, and neither gives a physical body.
For the other cases the scan checks the two cores,
an unmarked transit, and both outside wings using literal
states and full masks. Of 127,321 disjoint bodies,
20,708 wing pairs match numerically and 2,034 match
physically. There are 1,563 distinct completion profiles;
connectivity rejects 1,484 and forced-forest propagation
rejects 79.

**One surviving special component.** Its excess is at
most six when even, since the exterior odd deficit costs
at least two, and at most eight when odd. The low exact
bank gives 39,883 spellings through deficit 16. The
thin catalogue (all intrinsic charges at most 46) gives
3,186, 84, 1,440, 48, 488, 12 and 88 spellings at the
seven higher deficits. An expensive A-chain has charge
at least 47, is unique, and has deficit at least 11 by
$e\le4+4u$. The other chains and endpoint charges have
deficit at most 12 and charge at most seven. The exact
outward catalogue has 106 tails from the 86 affordable
small shapes. Of 838,750 expensive central chains and
5,468,604 compatible pairs of tails, none makes a core.

Every repeat cut has to touch the one surviving core:
a cut between two unmarked chains would now have at
least three units less than its required loss. Thus
there are at most two cuts (one per side if two) and
at most one mixed cycle, whose core is on that cycle.
Check the literal A/B closure with all budget-compatible
repeat extensions. None of 14,432 prospective mixed
bodies closes. The 45,229 prospective open bodies are
all repeat-free.

The C++ wing scan keeps actual states and full masks. At
each extension, it compares the normalized A-chain mask
with the inverse-relabeled occupied mask before copying
a successful extension back to physical coordinates.
Reversal allows the left wing to have no more loss than
the right. Right-prefix pruning uses only the resources
needed for a match, including the two-unit minimum for
odd residual deficit. A 40-core control agrees with the
independent JavaScript scanner on matches, physical
paths, distinct profiles and coverage. Over the full
scan, 1,079,669,931 numerical wing matches give 333,411
physical combinations. There are 227,084 distinct
completion checks summed across the five shards. The
eligible-ring and eligible-rotor union misses a required
class except for 793 distinct profiles. Exact rooted
forest search rejects all 793, visiting at most 3,429
nodes per check. No profile is rejected at a search
cutoff.

Replay with `node research/dot/verify-u23-complete.js`.
The census and temporary files require several gigabytes.
This excludes every deficit through 23, not every
playlist shorter than 5,905.

### Deficit 24: three special components excluded

For a shortest word of length at most 5,904 with $U=24$,
the repeat-cut ledger has base 48 and at most nine further
units. Take a winding-free representative as above: replacing
a B winding would put the deficit below 24. Allowing for length
below 5,904 can only lower the available margin. The A-chain
census extends the maxima by 45 at deficit 24, so the loss
remains nonnegative. An A-only cycle has even deficit also
directly by parity: both O and A are odd position permutations,
and a cyclic sequence of $k$ strands has $5k-u$ moves O and
$k$ moves A. The nonnegative cycle-loss estimate from the
preceding census still applies at all lower deficits, and
the new A-chain maximum implies it at deficit 24.

Each disjoint special component consumes positive deficit
by the flank count $q+B\le u$. In a case with at least three
such components no individual deficit can reach 23. The
previous exact lower bounds therefore apply to each piece:
excess at least three for an even component, at least four
for an odd one. Four components cannot fit. Three exhaust
all nine units: each is even with excess exactly three, and
$P=X=K=W=0$. This leaves one open piece made up of the three
components and neutral (zero-loss) A-chains between or outside
them, with length-three joins. Every neutral chain also has
even deficit.

The even deficit of each component is at most 20, since the
other two need at least two each. The preceding charge table
excludes excess three at deficits 16, 18 and 20: the thin
lower charges exceed $2u+3$, and an omitted heavy A-chain
would itself cost at least 47. The remaining exact census at
deficits 2, 4, 6, 8, 10, 12 and 14 gives respectively
4, 10, 12, 3, 0, 0 and 0 distinct normalized
(mask, literal exit state) components at excess three.

Normalize the middle component. Independently enumerate each
outward side as zero or more neutral chains, one other
component, then zero or more neutral chains. Every join is
one of the eight length-three transitions at the actual raw
state. The left side is constructed in reversed orientation
and its class mask is then reversed back. Each side is
checked against the middle and against itself, before matching
left and right at total deficit 24. All 327,393 paired side
masks intersect. Consequently no ring completion is needed
to exclude three components. Replay with
`node research/dot/verify-u24-three.js`.

### Deficit 24: unmarked low-loss branches

If $q=B=0$, no repeat cut can recover a discount. Every
mixed cycle contains a length-three-or-longer join; there
is no discount from opening it at such a join. At $R\le857$
the nine-unit margin is reduced to at most four. Hence
$P=X=W=0$, and all A-only cycles are rotors: the exact
$U\le24$, $m\le4$ census has only the closing word
`55555` (which has $u=m=0$). Nonnegative loss and the
score force $R=857$ and total path loss $4-K$. Its A-chains
are linked by length-three joins. For $d$ joins, their class
count is $30(d+1)+11U-6(4-K)$, so the incidence tree
requires $90-6d-7K$ ordinary rings. The exact path census
yields 614, 60, 5, 0 and 0 profiles for $K=0,1,2,3,4$;
none has support from the eligible rings and rotors.

At $R=858$, the same open-path/ordinary-ring/rotor family
with $K\ge5$ has loss $9-K\le4$, and ordinary ring count
$96-6d-7K$. Its paths are already included in the preceding
low-loss census at $K-5$ with a weaker nonnegative ring
count test. With the corrected count, the five profile totals
are 603, 60, 5, 0 and 0. Again none passes eligible union
coverage. This additional exclusion assumes only this family,
not that all unmarked paths at 5,904 have this form.

Replay with `node research/dot/verify-u24-unmarked-low.js`.
These reductions do not rule out deficit 24 or prove the
optimality of 5,905.

### Deficit 24: one length-four join, no rotors, at most twelve long joins

Consider only the unmarked 5,904-play open-path plus
ordinary-ring family with exactly one length-four join
and all other joins of length three. There are no rotors
($K=0$). The length-four penalty uses five of the nine
excess units, so the A-chain losses sum to four. For
$D$ total joins the open path contains $270+30D$
classes and requires $90-6D$ ordinary rings.

The normalized A-chain bank has 541 spellings with
deficit at most 24 and loss at most four. Direct
enumeration through deficit 16 supplies all of them.
To check higher deficits, split at the strand boundary
nearest half of the total deficit. A strand contributes
between zero and five deficit units, so both halves
have deficit at most 14. Removing the split A move
makes the half losses sum to the original loss plus
five. Since losses are nonnegative, each half has loss
at most nine. The half census has 36,299 spellings;
all 1,505,148 ordered pairs with total deficit 17–24
and total loss 5–9 intersect when joined at the
literal A seam.

The native census fixes $D$ and starts at phase `1234567`.
At every extension it uses the eight length-three or 44
length-four joins at the actual state and checks class
disjointness. Its new arithmetic table records whether
a specified number of A-chains can fill given deficit
and loss, ignoring overlaps. The recurrence starts with
zero chains attaining only $(0,0)$; with $n>0$ chains,
subtract the next bank entry and consult the $n-1$ row.
A negative table entry is an exact rejection in this
relaxation. The physical walk still checks the seam,
the number of T4 joins and the class mask.

| Total long joins $D$ | Class-simple traces | Distinct masks |
| ---: | ---: | ---: |
| 1 | 23 | 23 |
| 2 | 42 | 40 |
| 3 | 354 | 256 |
| 4 | 1,076 | 621 |
| 5 | 2,371 | 1,035 |
| 6 | 5,102 | 1,425 |
| 7 | 6,834 | 1,437 |
| 8 | 7,256 | 1,071 |
| 9 | 2,252 | 191 |
| 10 | 432 | 49 |
| 11 | 96 | 9 |
| 12 | 0 | 0 |

Every trace independently replays to its reported class
mask. For each of the 6,157 distinct masks, the union
of the open path and all rings meeting it in at most
one class omits a required class. The existing profile
verifier also rejects all masks with no undecided
results and no forest search budget.

Replay with `node research/dot/verify-u24-t4-bounded.js`.
Use two integers to replay just a slice, for example
`node research/dot/verify-u24-t4-bounded.js 11 12`.
`HARUHI_JOBS` selects the number of native workers
(default four). The extension below settles the remaining length-four cases.

### Deficit 24: all positive long penalties excluded when unmarked

For $q=B=0$ the exact global score at $U=24$ reads
\[
 4314-5R=33-M-K-6(S-K)-W.
\]
Here $M$ is the sum of the losses of the cut A-chains
(including those from A-only cycles) and $W$ is the
long penalty. Each loss is nonnegative through deficit
24, and $S\ge N\ge K$. Thus $W>0$ forces $R=858$,
$W=5$, $S=K$, and $M=4-K$. The only possible positive
penalty is exactly one length-four join; all other long
joins have length three. Since every nonordinary cycle
consumes an attachment slot and $S=K$, the only such
cycles are the $K$ A-only cycles, and the open path
is class-simple. The exact loss-at-most-four chain
bank above has only one spelling that returns to its
literal start via A: `55555`, the zero-loss,
zero-deficit rotor. Thus all 24 deficit units and
$4-K$ loss units are on the open path.

There are $270+30D+6K$ classes on the open path. An
incidence tree would require $90-6D-7K$ six-class
ordinary rings, which caps $D$ in each row below.
The depth-interval verifier uses bits indexed by number
of remaining chains in the same arithmetic recurrence
as above; accepting a bit is only a relaxation and
every actual continuation uses literal phase and full
class-disjointness checks. As a control, its $K=0$ run
for $D=3$ through 5 matches all 3,801 sorted traces
from the previous independent exact-depth checks.

| Rotors $K$ | Newly checked joins $D$ | Class-simple traces | Distinct masks |
| ---: | :--- | ---: | ---: |
| 0 | 13–15 | 0 | 0 |
| 1 | 1–13 | 2,120 | 507 |
| 2 | 1–12 | 135 | 29 |
| 3 | 1–11 | 8 | 2 |
| 4 | 1–10 | 0 | 0 |

Every surviving trace replays to its reported class
mask. For all 538 new masks, a class is missing from the
union of the open path and all eligible rings and rotors.
An eligible cycle can intersect the path in at most
one class, by the incidence tree condition when $S=K$.
The union test is deliberately relaxed: it permits all
rotors that pass this test when $K>0$, not just $K$ of
them. Failure of this enlarged union excludes every
exact completion.

Replay the additional cases with
`node research/dot/verify-u24-t4-bounded.js --finish`.
This rules out every positive long penalty at $U=24$
and $q=B=0$ for a shortest word of length at most 5,904.
The $W=0$ unmarked remainder and the marked remainder
are not settled, and 5,905 is not proved optimal.

### Deficit 24: no mixed cycle and one extra incidence slot

Continue with $q=B=W=0$, $R=858$, $S=K+1$ and no
mixed cycle ($N=K$). The exact score leaves $M+K=3$.
From the low-loss literal closure census, all $K$
A-only cycles are zero-deficit rotors. The longer
joins are all length three and lie on the open path.
The path has deficit 24, loss $3-K$, and at most one
repeated class slot: the cycle rank of the full
incidence multigraph is $S-N=1$. Each repeated visit
on the path already consumes rank via a parallel
incidence edge.

For $D$ path joins the ordinary-ring count is
$C=89-6D-7K$ from the exact score/arc identities, and
the path has $276+30D+6K$ visit slots. The case $D=0$
is absent from the complete low-loss chain bank. Use
the same depth-interval arithmetic relaxation as
above and test all eight length-three joins in literal
phase. At an extension the number of previously seen
classes in the new A-chain is the increase in repeated
slots. Track that sum exactly and cap it at one.

| Rotors $K$ | No-repeat traces | One-repeat traces | No-repeat masks | One-repeat masks |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 232 | 8 | 60 | 2 |
| 1 | 6 | 0 | 5 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |

For a repeated path, the remaining cycles may meet
the connected path mask at most once each. For a
repeat-free path, at most one cycle may touch the
path twice and none may touch it three times:
contracting the path star, a cycle touching it in
$t$ classes contributes at least $t-1$ to the rank,
and these parallel-edge contributions add. Take the
union of the path and every individually available ring
or rotor that touches it at most once. If a class is
missing, a repeat-free path must admit a single
twice-touching cycle that covers **all** missing
classes, while a repeated path has no such option.
This is a necessary relaxation, not an assertion of
exact completion. It rejects all 67 distinct profiles.

Replay with `node research/dot/verify-u24-repeat.js`.
The verifier also compares all 22 $K=0$, $D\le6$ masks
against the older independent mode-one native census.
The one-mixed-cycle incidence-tree case and the rest
of deficit 24 are still open.

### Deficit 24: the unmarked one-mixed-cycle case

In the remaining $S=K+1$ case with $q=B=W=0$, there
is one mixed cycle ($N=K+1$), and the incidence graph
is a tree. Thus the open path and the mixed cycle
are both class-simple, with at most one common class.
As above $R=858$, $M+K=3$, the A-only cycles are rotors,
and $C=89-6D-7K$ for total length-three joins $D$ across
both pieces. Each odd-deficit chain would cost at
least two loss. Since the total deficit is even and
the budget is at most three, every chain has even
deficit.

Normalize the path at its start and the cycle just
after any of its length-three joins. Enumerate with
the complete low-loss chain bank. The final join of
the cycle must return to the exact starting phase,
not merely its class. This gives 491,342 partial
path profiles and 1,256 normalized cycle profiles,
each retaining ($D$, deficit, loss, mask). Relabel
the cycles in all 5,040 ways and deduplicate inside
each parameter bucket. For each budget-compatible
pair, check that their masks intersect in at most
one class.

An ordinary ring or rotor meets each disjoint fixed
piece at most once; if the two pieces already touch,
it meets their connected union at most once. The
verifier first tests a weaker condition: a class not
in the path or any ring or rotor eligible against the
path alone must be present in the mixed cycle. It
then applies the full test against both pieces.
The unrestricted pair census checks 1,180,814,670
budget-compatible pairs, of which 457 pass the overlap
test. Of those, only 112 pass the weaker coverage
condition, and none pass the full coverage condition.
The optimized verifier computes the same result
without forming each physical pair after the weaker
condition has failed. It also checks the deficit-22
control against the original mixed-cycle scanner.

Replay with `node research/dot/verify-u24-mixed.js`.
This and the preceding extra-repeat result exclude
all of $S-K=1$ in the unmarked deficit-24 case.
The same commit guards the starting chain loss in the
earlier low-loss scans and filters the older control
bank to its requested loss cap. Replays give the same
earlier results. The unmarked $S=K$, $W=0$ case and
marked cases remain open, and 5,905 is still an upper
bound.

### Deficit 24: no unmarked nonrotor A-only cycle

The remaining unmarked case has $q=B=W=0$, $R=858$,
$S=K$, and $M+K=9$. The incidence network is a tree,
so a literal cut of an A-only cycle at its closing A
gives a class-simple A-chain. Its deficit is even by
parity: if the cycle has $b$ strands, its $6b-u$
moves are all odd position permutations. An existing
cycle can have loss at most eight, because it uses
one unit of $K$.

Direct enumeration through deficit 18 gives the
following literal A closures, with multiplicities of
normalized spellings:

| Deficit | Loss | Closures |
| ---: | ---: | ---: |
| 0 | 0 | 1 |
| 2 | 7 | 1 |
| 6 | 7 | 15 |
| 8 | 5 | 4 |
| 18 | 8 | 11 |

For deficits 20, 22 and 24, split at a strand boundary
nearest half the full deficit. Each half has deficit
between 6 and 14. Their losses sum to the original
loss plus five and are each nonnegative, so each is
at most 13. Record each half's normalized permutation
after its own closing A. The two permutations must
be inverses for the juxtaposition to close literally.
Among the 351,298 half spellings in the retained
deficit range, 72,035 ordered pairs pass the arithmetic
and inverse-phase filters. Every concatenation repeats
a class. This completes the closure table.

Every nonrotor has loss at least five, so there can
be at most one. Write $k=K-1$ for the remaining
rotors. The nonrotor and the open path together
have deficit 24 and loss $8-k$; the path loss is at
most three. With even total path deficit, this again
allows only even-deficit path chains. The ring count
is $C=89-6D-7k$, where all $D$ length-three joins are
on the open path. Use the fixed-piece test above,
with one literal nonrotor replacing the mixed cycle.
Of 36,809,640 budget-compatible pairs, 329 pass the
first coverage and overlap tests and 12 pass full
union coverage. All 12 have $k=0$. Contract each
fixed piece, retain every ordinary ring eligible
against the contracted fixed pieces, and test
connectivity in that relaxed graph. It is disconnected
in every case (six profiles at $D=0$, four at $D=1$,
two at $D=4$). Thus none completes.

Replay with `node research/dot/verify-u24-nonrotor.js`.
The open unmarked branch now has only ordinary
rings and zero-deficit rotors, with $0\le K\le4$.
The marked deficit-24 cases and the overall minimum
remain open.

### Deficit 24: four rotors excluded in the remaining unmarked branch

With no nonrotor or mixed cycle, and $q=B=W=0$,
$R=858$ and $S=K$, the path is class-simple. It spends
all 24 deficit units and loss $9-K$. The ring count
is $C=96-6D-7K$. For four rotors, the path therefore
has loss five, with $C=68-6D$ and $0\le D\le11$.

The complete normalized path-chain bank through
deficit 24 and loss nine can be generated without a
full deficit-24 DFS. A direct census through deficit
18 gives 62,304 spellings. At each higher deficit,
split at a boundary nearest half the total deficit.
A strand contributes at most five, so both halves
have deficit in the range 5–14. Their losses sum to
the joined chain's loss plus five and are nonnegative.
Each half thus has loss at most fourteen. Among the
530,866 half spellings, 138,596,743 ordered pairs
satisfy the split budgets for total deficits 19–24
and joined loss at most nine. Relabel the left class
mask into the phase following its seam A move and
compare with the normalized right mask. There are
164,867 disjoint pairs, giving 12,601 distinct higher
spellings after deduplication. The deficit-19 portion
agrees with a direct census. The completed bank has
74,905 spellings.

At $K=4$, restrict to loss at most five. Odd-deficit
chains require loss at least two and occur in pairs,
so an odd-deficit chain may use at most three loss.
This leaves 889 chain spellings. The exact path census
finds 3,777 distinct masks. In every instance even
the enlarged union of all eligible ordinary rings
and rotors misses a required class.

Replay with `node research/dot/verify-u24-pure-four.js`.
The $K=0$ through $3$ unmarked cases and the marked
cases are not settled here. The best known length
is still 5,905.

### Deficit 24: three rotors excluded in the remaining unmarked branch

At $K=3$ in the same class-simple branch the open
path spends loss six and the ordinary-ring count is
$C=75-6D$, with $0\le D\le12$. The complete bank
contributes 2,454 spellings after imposing loss at
most six and loss at most four for odd deficit. A
second odd-deficit chain is required and spends at
least two loss.

The exact path census finds 24,268 distinct masks,
of which four pass enlarged coverage. Two of those
have $D=1$ and two have $D=2$. The uncapped native
incidence-tree completion search rejects all four
in 15 nodes total, at most five per mask. An independent
JavaScript solver also rejects all four without an
undecided result.

Replay with `node research/dot/verify-u24-pure-four.js 3`.
The unmarked cases with zero, one or two rotors and
the marked cases remain open.

### Deficit 24: two rotors excluded in the remaining unmarked branch

At $K=2$, path loss is seven and $C=82-6D$.
The full bank contributes 6,547 spellings: each odd
deficit requires a second odd deficit elsewhere,
so any one odd chain uses at most five loss.

| Length-three joins $D$ | Distinct paths by class mask | Pass union coverage |
| ---: | ---: | ---: |
| 0 | 14 | 8 |
| 1 | 254 | 8 |
| 2 | 2,547 | 24 |
| 3 | 9,075 | 12 |
| 4 | 19,926 | 0 |
| 5 | 31,932 | 2 |
| 6 | 36,674 | 0 |
| 7 | 30,267 | 0 |
| 8 | 18,037 | 0 |
| 9 | 6,972 | 0 |
| 10 | 2,347 | 0 |
| 11 | 1,096 | 0 |
| 12 | 76 | 0 |
| 13 | 0 | 0 |

The compiled path enumeration gives 159,217 masks.
All 54 supported masks fail the uncapped native
incidence-tree search in 1,153 nodes total, at most
313 on any mask. The independent JavaScript profile
solver rejects them as well. For $D=0$ through $3$,
the path census also agrees with a separately
implemented literal-phase mask scan.

Replay with `node research/dot/verify-u24-pure-four.js 2`.
Zero or one rotor remain in the unmarked class-simple
family. The marked cases and the minimum length
are still open.

### Deficit 24: one rotor excluded in the remaining unmarked branch

At $K=1$, the class-simple open path has loss eight
and $C=89-6D$, with $0\le D\le14$. The verified bank
contributes 17,031 spellings after limiting each
odd-deficit chain to loss six: another odd-deficit
chain must use at least two loss.

The native enumerator assigns each depth-three prefix
a deterministic ticket and explores its extensions in
exactly one of 32 logical shards, according to the
ticket modulo 32. Profiles at lower depths are handled
by shard zero. Since the ticket ordering is decided
before the shard filter, batches of workers need not
run at the same time. Each writes its result atomically.
As a control, reassembling separate worker batches
for $K=2$ through $D=3$ reproduces all 11,890 masks
in the earlier census.

The complete $K=1$ merge gives 1,005,684 distinct
class masks, including three at the depth limit of
14. The union coverage filter leaves 606 masks.
The uncapped incidence-tree verifier rejects all
606 in 15,912 nodes total, with at most 4,101 visits
on any one mask.

Run `bash research/dot/verify-u24-pure-one.sh prepare WORKDIR`.
Then run `bash research/dot/verify-u24-pure-one.sh scan WORKDIR START COUNT`
for disjoint consecutive ranges covering indices 0
through 31; use at most 12 workers per invocation.
Finally run `bash research/dot/verify-u24-pure-one.sh finish WORKDIR`,
which checks that every shard exists before merging
and running the coverage and exact completion tests.
Only the zero-rotor case remains in the unmarked
family. The marked deficit-24 cases and the minimum
length remain open.

### Deficit 24: all zero-rotor join counts excluded

The [complete replay](../../certificates/U24-all-joins/STATEMENT.md) now covers the full class-disjoint unmarked loss-nine branch. It checks 23,148,654 directed paths, reducing to 3,663,951 distinct masks after endpoint orientation. The 2,367 masks with ordinary-ring support all fail uncapped exact completion. No path has more than 14 joins. The historical partial scans below provide controls for the new enumeration.

### Deficit 24: initial slices of the zero-rotor branch

The remaining unmarked branch has $K=0$, path loss
nine and $C=96-6D$, so $0\le D\le16$. The
verified chain bank has 43,779 spellings after
requiring each odd-deficit chain to leave at least
two loss units for another odd-deficit chain. At
$D=0,1,2$, respectively 474, 9,641 and 77,052
distinct masks occur without any orientation filter.
Ordinary-ring union leaves 98, 582 and 1,445
masks respectively. Every one fails exact completion.

For $D=3$, there is a useful reversal symmetry.
In a good state reverse the first six symbols and
keep the omitted symbol. This conjugates reversal
of O and A moves to forward O and A moves, and
takes each irreducible length-three corridor to
another such corridor in the opposite direction.
On classes it reverses the cyclic order, permuting
all ordinary rings. Thus a putative completion can
always be oriented with the first A-chain deficit
at most the last, hence with first deficit at most
12. Both orientations are permitted when tied.

| First chain deficit, $D=3$ | Distinct masks within slice | Pass union coverage |
| :--- | ---: | ---: |
| 0–3 | 101,311 | 371 |
| 4–5 | 40,318 | 185 |
| 6–7 | 19,556 | 94 |
| 8–12 | 15,230 | 74 |

All 724 supported masks fail the exact test. For
each selected ring, orient its unique pivot toward
the fixed path in the incidence tree. The five
other classes must be covered exactly once. The
verifier enumerates every such pivot assignment
with exact cover, rejecting a selection whenever
its ring connects a class component to itself.
The 250,000-node budget was never reached in these
replays; a budget hit would fail the verifier, not
count as an exclusion.

To regenerate the filtered bank, use the
`prepare WORKDIR` command above, then run:
```sh
{ awk '$1<=18 {print $1,$2,$3}' WORKDIR/direct.tsv; cat WORKDIR/high.tsv; } |
  awk '$2<=9 && ($1%2==0 || $2<=7)' | LC_ALL=C sort -u > K0.bank
```
Run `node research/dot/verify-u24-pure-zero-short.js K0.bank INDEX`.
Indices 0–3 replay the four canonical $D=3$ slices;
4 is a canonical $D=1$ control, 5 is the full $D=2$
slice, and 6 checks $D=0$. The exhaustive $D=1$
count above used the same walk without its reversal
filter. This excludes only $D=0$ through $3$ here.
The $D=4$ through $16$ cases and the marked
deficit-24 branches remain open.

### Deficit 24: four zero-rotor joins excluded

A native enumerator uses the same first/last deficit
reversal criterion. Once the remaining deficit is
less than the first chain's, no further extension
can end in the chosen orientation. The existing
prefix may still be accepted if it already spends
the full budget and its last chain qualifies.

The pair-bridge table now allocates entries only for
arithmetically compatible chain pairs. For each source
budget, groups are indexed by the target deficit and
loss plus a local rank inside that group. There are
3,177,363 allocated pair entries instead of a dense
1,916,600,841. This changes storage, not eligibility:
each allocated entry still tests all eight T3 joins
in the actual phase. An independent numerical table
also gives the minimum number of remaining chains
needed to spend any residual budget ignoring physical
overlap. A prefix is pruned only when even that
minimum exceeds the number of slots left.

| $D$ | Canonical masks | Pass union coverage |
| ---: | ---: | ---: |
| 0 | 474 | 98 |
| 1 | 5,328 | 307 |
| 2 | 42,695 | 814 |
| 3 | 176,406 | 724 |
| 4 | 437,692 | 278 |

The 724 supported depth-three masks agree with the
separate JavaScript phase scan. The uncapped exact
native fill rejects all 2,221 supported masks in the
table, in 244,376 total nodes with maximum 145,572.

Use the prepared `K0.bank` and cycle catalogue above.
With the compiled `verify-u24-pure-zero-tight.cpp`
as `zero`, replay the eight-worker census and
completion check as follows (compile the existing
`verify-u22-cover.cpp` and `verify-u22-fill.cpp`
as `cover` and `fill`):
```sh
./zero K0.bank 24 9 24 0 0 0 0 8 zero4 3 0 8 1
LC_ALL=C sort -u zero4.[0-7] > zero4.paths
./cover WORKDIR/pure-cycles zero4.paths 96 0 > zero4.support
./fill WORKDIR/pure-cycles zero4.support 96 0
```
The last two commands report `0 0 662595 2221`
and `0 2221 244376 145572`, respectively.
Only $D\le4$ is excluded here. The full zero-rotor
case includes $D$ as high as 16 and is not closed.

### Deficit 24 at 5,903 or fewer plays: the surviving special component

For $U=24$ and $R\le857$, the repeat-cut ledger
has at most four units beyond base 48. With no
surviving special component, every open component
is an A-chain and contributes nonnegative loss.
A missed cycle or repeat cut costs at least six;
a positive long penalty costs at least five.
Consequently $J=P$, $c=X$, and $W=0$ in this branch.
Any mixed cycle requiring a cut at A would retain
its special join. A cut at B could remove the only
special join only if the cycle consisted of O, A
and one B. This does not close: O and A preserve
the omitted symbol, while B changes it. Thus
there is no such mixed cycle.

If any repeat cut remains, it joins two A-chains
with total loss at most three, since $X\ge1$ spends
a unit. With $c=X$ it must account for exactly one
nontrivial repeat. The complete pair test checks
2,772 normalized pairs for each seam type. At total
loss zero through three, the minima after ignoring
the trivial $q$ merge are $27,21,10,8$ for $q$ and
$27,22,11,9$ for B. No such cut exists. Without a
surviving special component or a cut that removed
one, the word is unmarked, already excluded at this
length.

Two surviving components would each have positive
deficit below 24 and excess at least three by the
previous proof. One odd component would leave odd
deficit among the remaining A-chains (A-only cycles
have even deficit), requiring at least two more
units in addition to its own four. Thus any marked
word at this bound must have exactly one even
surviving special component. These conclusions do
not assume the excess-three bound for a component
that uses the entire deficit.

If that component spends all 24 deficit units and
has a single special seam, its charge is $48+m_L+
m_R$ minus the seam rebate, four for $q$ or five
for B. Charge at most 52 permits total chain loss
at most eight or nine respectively. The complete
loss-nine bank gives 52,211 ordered $q$ pairs and
203,329 B pairs at these budgets. The physical
mask test rejects all, ignoring only the shared
endpoint class for $q$. Therefore any whole-deficit
component has at least two special seams.

Replay both pair checks with
`node research/dot/verify-u24-marked-short-pairs.js BANK9`.
Construct `BANK9` from the full low/high chain
tables above, before applying any odd-deficit path
filter (62,304 low and 12,601 high spellings).
Components with two or more seams consuming all
24 deficit units and smaller even-core cases still
need completion checks. This is not a proof that
5,903 is impossible, nor a new optimality bound.

### Deficit 24 at 5,903 or fewer plays: no whole-deficit special component

The unique even special component cannot spend the
entire deficit. It would have total charge at most
52. First consider the thin branch, in which all
A-chain intrinsic charges are at most 46. At
chain deficit 24, this would require loss at most
eight, since endpoint discounts sum to at most ten.
The complete loss-nine bank has 109 such low-loss
deficit-24 chains, none of intrinsic charge at most
46. The remaining thin bank through deficit 23 has
9,689,485 spellings, regenerated by six disjoint
first-strand ranges.

Run the adjacent-mask transfer with the total budget
52. Its lowest recorded terminal charge at deficit
24 is 56, so no thin component completes at charge
52 or less. The value 56 is from a capped transfer;
we use only exclusion at the cap, not a claim about
the true minimum above the cap. The transfer ignores
non-neighbor overlap, which can only admit extra
components.

A component of charge at most 52 can have at most
one A-chain of intrinsic charge 47 or more. Its
deficit is at least 11 since intrinsic charge is at
most $4+4u$. The two outward tails together cost at
most five and have total deficit at most 13. The
exact tail catalogue uses 43 tiny A-chain spellings
and gives 45 tails counting both empty and nonempty
forms by flank type. Filter centers only by the
necessary two-tail budget and total deficit 24, then
match the actual left and right masks at their literal
seams. The resulting 4,654 center spellings and
12,380 compatible tail pairs never give a disjoint
component.

Reproduce both tests with
`bash research/dot/verify-u24-marked-whole.sh BANK9 WORKDIR`
using the full loss-nine bank from the preceding
pair test. We regenerated the thin and heavy inputs
and ran both checks. Deficit 22 for the surviving
component is also impossible at this budget by the
previous thin lower charge 49 (above 48) and the
earlier empty heavy scan. The short marked branch
therefore only needs the smaller even core deficits
2 through 20 and their literal assemblies. The overall
minimum remains open.

### Deficit 24 excluded at 5,903 or fewer plays

Combining the unmarked exclusion at this length
with the following marked check gives a necessary
condition **$U\ge25$** for a shortest word of at most
5,903 plays.

The remaining unique special component has even
deficit at most 20 and excess at least three.
Thus $R=857$ (a lower $R$ leaves fewer than three
units), every cut is accounted for, and $W=0$.
There is no nonrotor cycle, and at most one unit of
excess budget remains after the core. In particular
$P+X+K\le1$.

Run the complete thin core census with excess cap
four. A chain of intrinsic charge 47 cannot enter
any core of deficit at most 20 under this cap.
The physical census gives respectively
10, 33, 62, 63, 50, 24, 12, 0, 0 and 0 cores
at deficits 2 through 20 in steps of two.
The cuts use the same literal $q$/B conventions
and reject every nontrivial internal overlap.

If $P=1$, that unit and excess three use the
whole margin. The opened mixed cycle must be the
one core and must close at the literal A or B seam.
None of the excess-three cores closes that way.
If $X=1$, the repeat cut must touch the core:
between two unmarked chains the low-loss overlap
test already excludes it. The repeat is a single
B cut since a $q$ cut costs an extra unit. The
adjacent unmarked chain has zero loss. Testing
both orientations finds no singleton-overlap
extension.

With $P=X=0$, attach T3 wings to the open core.
The two wings use the remaining deficit and have
combined loss at most one, drawn from 18 possible
A-chain spellings. In the exact match, the core
excess, both wing losses, and rotor count sum to
four beyond base 48. The native wing census tests
129,544 budget-compatible meets. Only six are
globally class-disjoint, all without rotors. Even
the enlarged union of all eligible ordinary rings
misses a class in each of the six masks.

Reproduce with
`bash research/dot/verify-u24-marked-short.sh THIN46 BANK9 WORKDIR`,
using the thin and loss-nine banks regenerated
above. The complete short marked wrapper was
replayed with the retained checksummed thin bank.

This cutoff does not exclude every word of 5,903
plays: deficits 25 and higher have not been ruled
out. At 5,904 plays, parts of deficit 24 also remain
open. The verified 5,905 construction is not yet
proved optimal.
