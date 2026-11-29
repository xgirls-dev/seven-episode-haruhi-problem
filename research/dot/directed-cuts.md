# Directed reconnection of actual 5,905-play orders

This searches for a shorter upper-bound witness; it is not a lower-bound
argument. Inputs are the 85 length-5,905 words stored in
[Halfar's pinned collection][ties], spanning all eight groups, not
the 13 other records referenced there. The manifest records each
canonical SHA-256 without its trailing line ending. The checker tests
both the full permutation-window order (leaving repetitions in place)
and every order obtained by deleting **one occurrence** of a permutation
that also occurs elsewhere in that word.

All cuts may move, including the start/end. This matters because a
new arrangement may build a shorter word without keeping the same
first or last permutation. Segments are directed and are never reversed.
The search does not enumerate arbitrary replacements of their interiors.

## Result

All 85 source words and 244 single-occurrence deletions respelled at
length 5,905. None of the 329 orders has a shortening in the tested
neighborhood. The [result TSV](directed-cuts-results.tsv) records the
baseline and minimum improving cost change for each move size
(0 means no improving move). This rules out these local repairs,
not a shorter superpermutation built by other changes.

## Exact neighborhood

Include a dummy at the start of each order and close the path into a
cycle, with both dummy-incident costs zero. For two real windows the
cost is the length appended at maximum suffix/prefix overlap. Two
identical adjacent windows may coalesce at zero cost. Re-spelling a
tour starts with 7 letters, then pays the real arcs. It necessarily
includes all the input permutation windows. Any reported improvement
is independently checked for all 5,040 distinct permutations and its
recomputed length.

Number cut arcs in cyclic order, and let d(i,j) be the cost change for
using the original head of cut j as successor of the tail of cut i.
Reassigning these heads by a permutation p joins the retained segments.
On the compressed cut set, the new tour is one cycle exactly when
i -> p(i)+1 modulo the cut count is one cycle. Two cycles of the same
length have the same parity, so an admissible p is even. In particular
there is no genuine two-cut move.

For three changed arcs, of i < j < k only the assignment
i -> j -> k -> i reconnects the tour. A decreasing sum has at least one
negative term; for each negative term the replay tests all compatible
third cut positions. For four changed arcs p is an even derangement
and therefore two transpositions. Only the crossing pairing
(i,k), (j,l) for i < j < k < l reconnects all segments. Minimize the sum
of the corresponding symmetric exchange costs by suffix minima in l
and then running minima in j. This is quadratic in the number of
positions, rather than testing all quadruples.

The five-cut test is exact only for improving assignments with **at
most one edge whose cost increases**. The even derangement must be one
5-cycle. Rotate the assignment cycle so only its closure might cost
more; the other four arcs lie in the precomputed graph of nonincreasing
reassignments. Walk all four-arc simple paths in that graph, check the
full cost and test the one-cycle condition on their five cuts. Five-cut
moves with at least two increases are not covered.

The program compares the specialized routines against exhaustive
successor-assignment enumeration on 480 fixed-seed random directed
matrices of sizes 3 to 8, with both positive and negative deltas. Run:

```sh
g++ -O3 -std=c++17 verify-directed-cuts.cc -o cuts
./cuts --drop-one seeds/*.txt > replay.tsv
```

[ties]: https://github.com/jhalfar/superpermutations/tree/be136d24541c5e317b04ebe11cfb0b27111df626/ties
