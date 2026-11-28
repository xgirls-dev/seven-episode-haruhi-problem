# Seven-episode Haruhi problem

The verified construction has 5,905 plays. Halfar's notes through 25 November 2026 prove 5,899 in Lean and 5,900 on paper with two programs per statement; 5,901 is a finished computation with 7 of 30 statements in Lean, and 5,902 is open. The exact unrestricted minimum remains open. [Teodorescu's construction](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) · [Halfar's notes](https://github.com/jhalfar/superpermutations/blob/main/attempts/n7.md) · [5,901 write-up](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md)

## A stronger necessary condition

Normalize the first permutation to `1234567` after trimming the word to its first and last permutation. View its six-letter windows as states and remove one copy of each of the 5,040 permutation arcs. For any decomposition of the remaining arcs into a simple open path and simple closed cycles, a word of at most 5,904 plays must have at least one of the following.

- The open path uses at least eight arcs outside the supplementary support of the 98 archived 5,905-play words.
- A supplementary cycle has length at least 81 and positive score, as defined below.
- A supplementary cycle has length at least 96 and supplies a repeated-state contact to a positive-score cycle of period 76 with fresh classes.
- A supplementary cycle has length at least 116 and supplies a repeated-state contact to a positive-score cycle of period 35 or 64 with fresh classes.

The condition includes all possible choices of the open path and all cycle decompositions. In particular, 5,905 is the exact minimum in the family admitting a decomposition with at most seven outside arcs on the path and period at most 80 on every cycle. The record attains it with a 463-arc path and 66 period-six cycles.

There is also an exclusion with a broader reference. Add every arc of the form `abcdef → bcdefa` on six distinct letters to the catalogue support. With at most six outside arcs measured against this enlarged support, the exact minimum is 5,905 in the family admitting a decomposition with period at most 75 on every cycle.

## Accounting on the six-letter graph

The permutation arcs form 720 disjoint directed seven-cycles, one per cyclic order of all seven letters. A state of six distinct letters belongs to exactly one of these classes. A state with a repeated letter belongs to none. Removing the permutation arcs preserves the degree imbalance at the endpoints and leaves a simple path between them plus simple cycles, counted with multiplicity. The path can be the single endpoint if the endpoints coincide.

Contract the 720 mandatory cycles. The supplementary pieces, including the path, together cover all 720 classes and form a connected union. Order the closed pieces so that each meets an earlier piece, starting with the path. Intersections can be at a contracted class or at a repeated-letter state. Let the path use $p$ arcs and cover $a$ distinct classes. Its score is $6(a-1)-5p$. A supplementary cycle of length $\ell$ covering $c$ distinct classes has score $6c-5\ell$. In the chosen order its actual contribution is the analogous score with the number of **new** classes in place of $c$. With $R$ supplementary arcs, the path score and the actual contributions sum to $4314-5R$. At 5,904 plays $R\le858$, so the sum must be at least 24.

A cycle of length below six has no distinct-letter states. A period-six cycle with a distinct-letter state has all six states distinct-letter and in different classes. It must attach at a class and incurs at least one overlap, so its actual contribution is at most zero.

## What a short positive-score cycle can add

The cycle audit classifies all simple positive-score cycles of periods 7 through 75 up to rotation and relabeling. It finds one shape of period 35 with score 5 and two shapes of period 64 with score 4. Each of their repeated-letter states has form `abcdea` with five different letters $a,b,c,d,e$. For any such state in one of these three cycles, the cycle covers all 30 mandatory classes whose restriction to those five letters is the cyclic order of `abcde`. Call that set the fibre of this cyclic order.

The first or second predecessor or successor of `abcdea`, if it has six distinct letters, belongs to its fibre. This follows by completing the six letters with the missing letter and projecting the resulting cyclic order to the five core letters. It is also checked by enumerating all possible predecessors and successors in the geometry verifier. Thus a piece whose classes miss the fibre can touch the state only in a run of at least five repeated-letter states. Consecutive states of form `abcdea` within such a run have the same five-letter cyclic order, since the sixth letter of the successor is forced. A run of $b$ repeated states has $b-4$ possible contact positions, and supports at most $\lceil(b-4)/2\rceil$ distinct fresh fibres.

Any one of the three positive-score shapes that repeats a class from an earlier piece contributes at most $5-6<0$. A shape with all classes fresh must meet some earlier piece at a repeated state. Choose one earlier piece and charge it at most five points for this contact. Two charged shapes cannot use the same fibre, because the later one would repeat a class of the earlier one. A positive-score shape from the short list cannot receive any such charge, since every repeated state in it comes with its full fibre. A period-six cycle with distinct-letter states has no repeated state and cannot receive a charge either. A cycle consisting entirely of repeated states can receive at most one charge per state and has native score $-5\ell$, enough to pay all the charges.

Consider another cycle with both types of states and $t\ge1$ assigned contacts. Write $b$ for its number of repeated states, $j$ for their number of runs, $g$ for its number of distinct-letter states, and $m$ for its internal permutation arcs between distinct-letter states. Every other arc between distinct-letter states rotates the first letter to the end. A simple cycle with repeated states cannot make six successive such moves, so cutting at the permutation arcs splits the good runs into blocks of length at most six. Therefore $g\le6(j+m)$. Permutation arcs preserve the class while the repeated-letter states have no class. With $d=\ell-c$ it follows that $d\ge b+m$ and

$$
\ell=g+b\le7d-6(b-j).
$$

Each run supporting $t_i>0$ charged contacts has length at least $2t_i+3$. Consequently $b-j\ge 2t+2$. The native score plus the assigned charges is at most

$$
\ell-6d+5t\le(\ell-37t-72)/7.
$$

This is at most zero for $\ell\le109$ and for $\ell\le115$ with $t\ge2$. For $t=1$ and $110\le\ell\le115$, the integer bound $\ell-6\lceil(\ell+24)/7\rceil+5$ is also at most zero. If there is no long positive-score cycle and no longer cycle receiving a charge, the only positive credit left comes from fresh short positive-score cycles touching the path. It is bounded by five points for each fresh fibre contact, or more generously by $5\max(0,\lfloor(b-3)/2\rfloor)$ per repeated-letter run of length $b$ on the path. Adding even this generous credit, the path enumeration finds zero qualifying paths.

## Extending the condition through period 80

For paths with at most seven outside arcs, the check also excludes every decomposition with cycle periods at most 80. The only change to the list of positive-score short cycles is one additional shape at period 76, with score 4. The geometry verifier checks that each repeated state of this shape has form `abcdea` and that the cycle contains 20 of the 30 classes in the associated fibre. Since any two 20-element subsets of this fibre intersect, fresh charged cycles still use distinct fibres, even when period 76 is included. A short positive-score cycle cannot receive a charge from any other one at a shared repeated state.

For a fresh contact with the period-76 cycle, the distance from the contact to the nearest distinct-letter state outside that cycle's classes, forward and backward, sums to at least four. The verifier checks both directions at every repeated state. Thus the supporting piece must have a run of at least three repeated-letter states. The earlier three shapes still require five. Moreover, if two states of form `abcdea` two steps apart have different fibres, the intermediate six-letter state must have distinct letters. The two core states spell `abcdeafc`. Choosing $f=b$ gives the same fibre. Otherwise the intermediate state `bcdeaf` has six distinct letters. Hence distinct contacts in the same run are at least three steps apart.

For a run of length $b$ supporting $t_i$ contacts, with $s_i$ of them attached to the earlier period-35 or period-64 shapes, its charges total at most $4t_i+s_i$. We have $t_i\le\lceil b/3\rceil$, $s_i=0$ if $b<5$, and otherwise $s_i\le\lceil(b-4)/3\rceil$. In the mixed-state-cycle bound above, the sum of each run's $36(b-1)-28t_i-7s_i$ is the quantity subtracted from the period before division by seven. A charged run of length three costs at least 44, a length-four run at least 52, and a run of length at least five costs at least 81. For the last statement, use the bounds on $t_i$ and $s_i$ for $b=5,6,7$. Increasing $b$ by three increases the resulting lower bound by 73.

A mixed-state cycle of period at most 95 can therefore profit from at most two charged contacts. Three in one run require $b\ge7$ and cost at least 125, two in one run and one in another cost at least $52+44=96$, and three separate runs cost at least $3\cdot44$. Two contacts of the earlier shapes would cost at least 81 in each of two runs or require $b\ge8$ within a single run, also exceeding 95. So if at least one period-76 contact contributes and total charges make the support cycle profitable, the charges are at most nine and the support cycle's native score is at least -8.

The relay audit normalizes the period-76 child cycle, starts the supporting cycle at each of its repeated states, and forbids all 64 of the child's classes. It finds no simple cycle of period 7 through 95 with score at least -8. The remaining possibilities are a direct contact with the path, a charged cycle of period at least 96, or a different positive-score shape of period at least 81. The path check allows the bound $4\lceil b/3\rceil+\max(0,\lceil(b-4)/3\rceil)$ for a repeated-letter run $b\ge3$, with zero for shorter runs. Together with the unaided path check, it excludes the direct-contact case with seven or fewer outside arcs.

## Verification

The commands run from the workspace root with Node.js and Python 3. The cycle program starts a longest run of source-first rotations at the normalized state `123456`. Its preceding arc cannot be another such rotation, and a simple cycle of period above six has at most five such arcs in succession. The return dynamic program requires the exact closing state and the chosen run limit. Its charged arrivals are repeated states, visits to an anchor class, and visits to the same class as the previous state. Each charge names a position that cannot contribute a fresh class. The forward search also tracks all visited states and classes and counts the score precisely. The explicit spellings through period 109 are independently checked by Python. For example, the first positive-score shapes after period 64 occur at period 76.

The route program counts every distinct class along a simple path and calculates the generous contact credit directly by maintaining the length of its last repeated-letter run. Its upper bounds enumerate contiguous stretches of catalogue arcs. Between stretches they may forget earlier vertex and class visits, which can only increase the potential score. The repeated-letter run phase is retained across those breaks. The first path run covers all paths with score at least 24 before adding contact credit. The second covers every path that attains 24 with the generous contact credit and has a repeated-letter run of length at least five. It uses an additional upper-bound table for continuations that still require such a run.

```sh
ring76=1234516234156234165234162534126534125634125364123564123654123645123465123456
node continuation/check-cycles.js 7 109 > continuation/cycles-7-109.jsonl
node continuation/check-cycles.js 7 95 -8 --relay "$ring76" > continuation/relay-76-score-negative8.jsonl
python continuation/verify-geometry.py continuation/cycles-7-109.jsonl --relay-log continuation/relay-76-score-negative8.jsonl
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24 --require-contact
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24 --require-contact76 "$ring76"
node continuation/check-routes.js research/sol/delivery/catalogue.txt 6 24 --all-rotations
node continuation/check-routes.js research/sol/delivery/catalogue.txt 6 24 --all-rotations --require-contact
```

The three original-support route runs report zero qualifying paths for every outside-arc count from zero through seven. Both enlarged-support runs report zero through six. The runs including contacts report zero hits even with the optimistic repeated-run credit. The proof leaves paths farther from the catalogue and certain long-cycle decompositions open.

## Construction search with longer cycles

The saved path bank contains 17,589 distinct profiles after requiring simple paths with distinct-letter end states, normalizing the first state, and deduplicating by length, classes, and repeated states. The construction search joins one archived path to one positive-score cycle, then fills the remaining classes with period-six cycles on six different letters. It enumerates every relabeling of the chosen cycle shapes. The first pass covers the positive-score shapes of periods 64, 76, and 81. The second covers the single normalized shape of period 104 with score 8. The fixed exceptional cycle can attach either at a repeated-letter state or through ordinary classes.

For each pair, the first check uses the class score and remaining arc budget. It then rejects pairs with an uncovered class that appears in no ordinary cycle able to fit the slack. The 940 surviving pairs from the first pass and seven from the second were all exhausted by exact cover without hitting the node cap. No 5,904-play word resulted. The archived control path and 62 period-six cycles were independently completed to a valid 5,905-play word with the same exact-cover method. A scan using two copies of the period-104 score-8 shape also finished. All 48 pairs passing the density check failed the connectivity budget. The separate scan using two cycles from periods 64 and 104 left 4,226 distinct candidates after the initial filters. Their exact-cover search is open.

An exact cover assigns at most five previously uncovered classes to each selected ordinary cycle. Every feasible completion admits such an assignment by ordering its pieces from the path, so that each ordinary cycle meets an earlier piece. The assignments all have disjoint sets of new classes and leave enough room for an attachment class. The checker also verifies the connectivity of a completed selection. A connected selection is expanded as a directed Euler trail and checked for all 5,040 permutations.

```sh
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 64 76 81 --output continuation/attachment-pairs.jsonl
python -B continuation/finish-attachments.py continuation/attachment-pairs.jsonl --limit 20000 --witness continuation/witness-5904.txt
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 104 --minimum-cycle-score 8 --output continuation/attachment-104-pairs.jsonl
python -B continuation/finish-attachments.py continuation/attachment-104-pairs.jsonl --limit 1000000 --witness continuation/witness-5904.txt
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 104 --minimum-cycle-score 8 --copies 2 --output continuation/attachment-double104-pairs.jsonl
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 64 104 --minimum-cycle-score 4 --copies 2 --output continuation/attachment-mixed64-104-pairs.jsonl
python -B continuation/finish-attachments.py continuation/attachment-mixed64-104-pairs.jsonl --limit 100000 --witness continuation/witness-5904.txt
```

## What the six-cycle exact cover decides

An ordinary cycle is one of the 840 directed six-cycles on six distinct letters. Its six states lie in six distinct classes, and it has no repeated-letter state, so it can meet an earlier piece only at a class. Order any completion by ordinary cycles so that the open path comes first and each later cycle meets an earlier piece. That cycle then has at least one class already covered, and the classes it covers for the first time number at most five. Those new-class sets are disjoint and exhaust every class outside the path and the exceptional cycles. `finish-attachments.py` searches exactly those assignments when the slack `5 * slots - missing` is an integer from 0 to 4. The same ordering argument is why a feasible ordinary-cycle completion is not missed by capping each cycle at five new classes.

The cap does not cover three other gaps. Slack above 4 is refused even if a longer word of ordinary cycles would still fit under 5,904 plays. A supplementary cycle that is neither the chosen exceptional cycle nor an ordinary six-cycle is never tried. The 17,589 profiles are the archived bank, not every simple open path.

## Searches on 28 November 2026

Every search in this section looked for a word of at most 5,904 plays. None found one. Counts below are from the logs in this directory. A row with `"capped": false` and `"length": null` is a finished exact cover with no solution, not a truncated one. The node cap is named in the command.

| Search | Scope | Result |
| --- | --- | --- |
| Mixed pairs from periods 64 and 104 | All 4,226 saved pairs. 4,074 are periods 64 and 104; 152 are two period-64 cycles. | No word. Maximum 204 nodes. No cap hit. [Output](attachment-mixed64-104-results.jsonl) |
| Archived paths, ordinary six-cycles only | 17,589 paths. 15,269 meet the length arithmetic with slack 0 to 4. 8,076 of those leave a missing class on no usable six-cycle. The other 7,193 were exact-covered, node cap 200,000. | No word. Median 7 nodes, maximum 134,503, none capped. About 70 seconds. [Output](path-only-results.jsonl) |
| One period-35 cycle (score 5) on the archived bank | 504 distinct relabelings after the shape's symmetry is removed. 7,150 pairs survived the filters. | No word. Maximum 16,848 nodes, none capped. [Pairs](attachment-35-pairs.jsonl) · [Output](attachment-35-results.jsonl) |
| Periods 87 and 99 (score 3) on the archived bank | 20,160 relabelings, 162,026,070 comparisons, 127 density hits. | 26 exact covers, all period 87, maximum 13 nodes, no word. Period 99 produced no candidate. [Output](attachment-87-99-results.jsonl) |
| Record words, delete 1 to 3 consecutive symbols, or delete a block between equal six-symbol states | All 98 catalogue words. A deletion is kept only when every permutation survives. | No deletion works. |
| Record words, de Bruijn bridges on one supplementary decomposition | Each word is split, after removing one copy of every permutation, into an open path and cycles, then rebuilt as a control. Every walk of length 1 to 6 between two path states replaces a longer subpath only when classes and connectivity survive and no new arc is a permutation arc. | All 98 controls rebuild to 5,905 plays, and every open path has score 19. 11,720,796 walks were tested. None preserved the classes. [Per-word log](shortcut-records.jsonl) |

The six-cycle-only run was checked against a positive control. The open path of the first catalogue word has score 19, 463 arcs and 390 classes. Asking the same solver for 66 ordinary cycles returns a word of length 5,905 (4,744 nodes). The solver that rebuilds the known word is the one that refuted the 7,193 shorter candidates.

The 98 catalogue words yield 34 distinct open paths under this decomposition, and every one of those paths has score 19. Attaching one fresh period-35 cycle, one score-8 period-104 cycle, or two period-35 cycles never produced a candidate that passed the filters: the period-35 and period-104 scans had no density hit, and the two-cycle scan had 2,944 density hits that all failed the connectivity budget. [Period-35 log](attachment-35-records-scan.log) · [Period-104 log](attachment-104-records-scan.log) · [Two-cycle log](attachment-35-35-records-scan.log) · [Open paths](record-open-paths.txt)

Periods 110 through 124 have no simple cycle of score 6 or more. Periods 125 through 150 do. An independent check of each spelling agrees with the search's score and confirms that the cycle is simple:

| Period | Score | Classes | Shapes |
| --- | --- | --- | --- |
| 133 | 7 | 112 | 10 |
| 138 | 6 | 116 | 7 |
| 139 | 7 | 117 | 2 |
| 144 | 6 | 121 | 8 |
| 145 | 7 | 122 | 8 |
| 150 | 6 | 126 | 54 |

[Periods 110–124](cycles-110-124-score6.jsonl) · [Periods 125–150](cycles-125-150-score6.jsonl)

Attaching those shapes to the archived paths, then filling with ordinary six-cycles, produced no 5,904-play word:

| Cycles | Scan | Exact cover |
| --- | --- | --- |
| Periods 133, 139, 145, score at least 7. 100,800 relabelings, 1,723,966,918 comparisons, 159 density hits. | 18 candidates: 12 of period 133, 4 of period 145, 2 of period 139. | All 18 finished. Maximum 10 nodes. No word. [Output](attachment-score7-results.jsonl) |
| Periods 138, 144, 150, score at least 6. 313,320 relabelings, 5,348,909,840 comparisons, 7,349 density hits. | 1,162 candidates: 270 of period 138, 93 of period 144, 799 of period 150. | All 1,162 finished. Maximum 24 nodes. No word. [Output](attachment-score6-results.jsonl) |
| Periods 93 and 105, score at least 3. 245,280 relabelings, 1,980,711,389 comparisons, 1,364 density hits. | 519 candidates: 467 of period 93, 52 of period 105. | All 519 finished. Maximum 315 nodes. No word. [Output](attachment-93-105-results.jsonl) |

A separate heuristic grew an open path from a repeated state of a period-133 cycle, refusing every state and class of that cycle. Beam width 200, at most 160 arcs, four shapes and two hubs each. The best score was 4, short of the 17 required for a zero-overlap attachment. This beam is not exhaustive. [Sample](beam-score7-sample.jsonl)
