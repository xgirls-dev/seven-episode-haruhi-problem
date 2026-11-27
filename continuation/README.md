# Seven-episode Haruhi problem

The verified construction has 5,905 plays. Halfar's published computer-assisted lower bound is 5,901. The exact unrestricted minimum remains open. [Teodorescu's construction](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) Â· [Halfar's lower bound](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md)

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

```powershell
$ring76 = '1234516234156234165234162534126534125634125364123564123654123645123465123456'
node continuation/check-cycles.js 7 109 | Set-Content -Encoding utf8 continuation/cycles-7-109.jsonl
node continuation/check-cycles.js 7 95 -8 --relay $ring76 | Set-Content -Encoding utf8 continuation/relay-76-score-negative8.jsonl
python continuation/verify-geometry.py continuation/cycles-7-109.jsonl --relay-log continuation/relay-76-score-negative8.jsonl
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24 --require-contact
node continuation/check-routes.js research/sol/delivery/catalogue.txt 7 24 --require-contact76 $ring76
node continuation/check-routes.js research/sol/delivery/catalogue.txt 6 24 --all-rotations
node continuation/check-routes.js research/sol/delivery/catalogue.txt 6 24 --all-rotations --require-contact
```

The three original-support route runs report zero qualifying paths for every outside-arc count from zero through seven. Both enlarged-support runs report zero through six. The runs including contacts report zero hits even with the optimistic repeated-run credit. The proof leaves paths farther from the catalogue and certain long-cycle decompositions open.

## Construction search with longer cycles

The saved path bank contains 17,589 distinct profiles after requiring simple paths with distinct-letter end states, normalizing the first state, and deduplicating by length, classes, and repeated states. The construction search joins one archived path to one positive-score cycle, then fills the remaining classes with period-six cycles on six different letters. It enumerates every relabeling of the chosen cycle shapes. The first pass covers the positive-score shapes of periods 64, 76, and 81. The second covers the single normalized shape of period 104 with score 8. The fixed exceptional cycle can attach either at a repeated-letter state or through ordinary classes.

For each pair, the first check uses the class score and remaining arc budget. It then rejects pairs with an uncovered class that appears in no ordinary cycle able to fit the slack. The 940 surviving pairs from the first pass and seven from the second were all exhausted by exact cover without hitting the node cap. No 5,904-play word resulted. The archived control path and 62 period-six cycles were independently completed to a valid 5,905-play word with the same exact-cover method. A scan using two copies of the period-104 score-8 shape also finished. All 48 pairs passing the density check failed the connectivity budget. The separate scan using two cycles from periods 64 and 104 left 4,226 distinct candidates after the initial filters. Their exact-cover search is open.

An exact cover assigns at most five previously uncovered classes to each selected ordinary cycle. Every feasible completion admits such an assignment by ordering its pieces from the path, so that each ordinary cycle meets an earlier piece. The assignments all have disjoint sets of new classes and leave enough room for an attachment class. The checker also verifies the connectivity of a completed selection. A connected selection is expanded as a directed Euler trail and checked for all 5,040 permutations.

```powershell
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 64 76 81 --output continuation/attachment-pairs.jsonl
python -B continuation/finish-attachments.py continuation/attachment-pairs.jsonl --limit 20000 --witness continuation/witness-5904.txt
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 104 --minimum-cycle-score 8 --output continuation/attachment-104-pairs.jsonl
python -B continuation/finish-attachments.py continuation/attachment-104-pairs.jsonl --limit 1000000 --witness continuation/witness-5904.txt
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 104 --minimum-cycle-score 8 --copies 2 --output continuation/attachment-double104-pairs.jsonl
python -B continuation/scan_long_attachments.py continuation/cycles-7-109.jsonl 64 104 --minimum-cycle-score 4 --copies 2 --output continuation/attachment-mixed64-104-pairs.jsonl
```
