# Regroup one insertion-line segment with exact interior routing

This is a finite construction neighborhood, not a global lower bound on superpermutations. Its starting words are the 98 entries in [the pinned 5,905 catalogue](../sol/delivery/catalogue.txt), with SHA-256 `05e524cc01ded9f33ea127ea4b9fd98afc117da0b1d9cae42bf7b35089f81718`.

For each source word, take the first occurrence of each permutation and split that list into maximal runs of ordinary seven-letter rotations. Each run lies in a circular class. A whole circular class can be started at any of its seven phases and visited with six single-letter transitions. A proper fragment keeps the original phase and order.

Choose two to six consecutive circular classes along an [insertion line](ordinary-row-hole-lattice.md). Remove every run of each selected class, and reinsert one new contiguous group containing those entire circular classes. The outside runs stay in their original order; all outside whole classes can change phase independently. In **fragment** mode, at least one selected class must have been split among multiple runs. In **complete** mode, every selected class must already have been a whole-class run. For widths two through five that latter mode excludes the special case where the selected runs were already consecutive; width six includes it. Each allowed orientation of a partial segment and each insertion position is included. All segments of a given width are carried to the same representative by alphabet relabeling.

Unlike keeping a tight insertion row, the new group may visit its circular classes in **any order and any phase**, with arbitrary ordinary overlap cost between them. On the representative segment a subset dynamic program computes the exact cheapest route for every pair of first and last phases by tracking the visited classes and final phase. As an independent control, literal enumeration over all class orders and every phase choice verifies the entire endpoint-cost table; for width six that is 84,707,280 sequences. Only one minimizing route per endpoint pair is needed for the claim that none makes a shorter word. This is not a complete enumeration of every equal-length output.

For a placement, prefix and suffix dynamic programs minimize the outside costs conditional on their boundary phases. Distinct circular classes cannot have a one-letter transition. Thus the minimum external seam costs of two (when a boundary exists), plus the cheapest internal route, give a safe preliminary rejection. After exact left and right connection arrays are computed, a route can be discarded only if even the separate minima of its two connection arrays plus its internal cost exceed the target. Each surviving route's total is computed exactly, with every materialized full word rechecked for all 5,040 permutations.

## Outcome

All ten combinations of width and mode were replayed against the pinned corpus. The searchable placements and exact endpoint comparisons are recorded in [the census](flexible-insertion-line-census.json). None yields a word of length 5,904 or less. The program saved representative output words at 5,905 and checked them against the known catalogue up to label relabeling and reversal. This search does not exclude interleaving the new group with outside runs, changing the phase of a proper outside fragment, or moving more than one group.

## Replay

From the repository root, with Python 3 and a C++20 compiler:

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/scan-flexible-insertion-line-regroup.cpp" -o /tmp/check-flexible-lines
python3 "$p/replay-flexible-insertion-lines.py" research/sol/delivery/catalogue.txt \
  /tmp/check-flexible-lines "$p/flexible-insertion-line-census.json"
```

Append `fragment 2` or, for example, `complete 6` to replay one scope. The verifier checks the entire input catalogue's bytes and permutation coverage, exhaustively checks the representative endpoint tables, and compares the resultant case counts with the census.
