# Exact anchored splice search on record playlists

This is an upper-bound search. The inputs are all 85 stored 5,905-play
words in [Halfar's pinned collection][ties], checked against the
[existing seed manifest](directed-cuts-seeds.tsv). They include all
eight groups. This test does not claim anything about other starts or
about the global lower bound.

## Result

No shortening was possible for any single anchored replacement at
distance at most 57. All 24,294,939 anchor pairs were decided, with no
capped cases in the final runs. This includes prefixes and suffixes.
The [replay TSV](local-splices-results.tsv) shows the per-input counts.
The result does not rule out a single longer replacement, multiple
coordinated replacements, or unrelated constructions.

## Method

List every permutation-window occurrence, including repetitions.
Choose two anchors in that order and keep the prefix through the
left anchor and the suffix starting at the right anchor. For an
endpoint splice use a virtual anchor: before any letters, or after
the last letters. Use each permutation that occurs only strictly
between the anchors as a required visit (once, even if the original
segment repeats it). Every other permutation is already covered
outside or at an anchor.

This search is not limited to reusing the input segments. An arbitrary
shorter replacement that keeps the anchors would have some order of
first visits to its required permutations between the anchors. The
distance between consecutive required visits in that replacement is
at least their shortest suffix/prefix append cost. Re-spelling those
visits using those overlaps produces a replacement no longer than the
original proposed replacement, preserving both anchor windows and all
required visits. Optional permutation windows need not be enumerated:
they may appear during re-spelling, but they cannot serve as a cheaper
bridge than the direct overlap. This also holds for virtual ends
(first real visit costs 7; last real visit pays zero to finish).
Consequently the prescribed-order shortest-path search covers all
possible literal replacements within the anchored scope.

The local combinatorial problem is the shortest path through a fixed
set of distinct required visits. We find exact integer assignment
potentials on predecessor rows and successor columns. Each path
uses each row and column once, so subtracting the potentials
lowers the path cost and its budget by the same constant. All
remaining eligible arc costs are nonnegative. A budgeted DFS then
tries every remaining affordable next visit, independently bounding
the unfinished cost by its minimum incoming and outgoing sums. It
memoizes only exhausted budgets and marks interrupted/capped calls
as unresolved. The cache normalizes symbols by an anchor; it
includes the whole normalized ordered visit list and exact budget,
so reuse is exact. A reported shorter word is respelled and checked
for all 5,040 permutations.

Two separate budget tests (one below optimum and one at optimum)
are compared with brute-force visit ordering on 320 deterministic
directed matrix controls.

## Replay

The input manifest is shared with the earlier directed-cut test.
Run with a compiler supporting unsigned 128-bit integers:

```sh
g++ -O3 -std=c++17 verify-local-splices.cc -o splice
./splice 1 36 3000 seeds/*.txt
./splice 37 45 150000 seeds/*.txt
./splice 46 52 150000 seeds/*.txt
./splice 53 57 300000 seeds/*.txt
```

Distance here is the difference in indices in the occurrence list,
with virtual ends included, not the number of play positions.
Columns in the result TSV: band, file, raw anchor pairs, elementary
rejections, cache hits proving failure, fresh exact failures, and
unresolved anchor pairs. The millions of anchor pairs are not
millions of independent problems.

[ties]: https://github.com/jhalfar/superpermutations/tree/be136d24541c5e317b04ebe11cfb0b27111df626/ties
