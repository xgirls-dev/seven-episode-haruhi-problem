# C024. No record-path subpath or length-1-to-6 bridge meets the class budget

## Claim

The 98 words in `paths.txt` are the supplementary open paths of the catalogue. Deduplicated, there are 34. On each path, viewed as six-symbol states:

- Every contiguous subpath whose endpoints have six distinct letters fails `a + 5 * floor((858 - p) / 6) >= 720`, where `p` is the number of arcs and `a` is the number of distinct rotation classes on the subpath. The largest such value is 719.
- Every replacement of the states strictly between two path states by a de Bruijn walk of length 1 through 6 fails the same test on the resulting simple path. Walks that contain a permutation arc, repeat a state, or use a state that stays on the path outside the replaced segment are discarded. The largest value among the walks that remain is 718.

The test is the necessary count for covering 720 classes by the path plus ordinary six-cycles that each add at most five classes, with at most 858 supplementary arcs.

## Scope

Bridges longer than six arcs, several replacements on one path, and paths outside this list are outside the claim. No exact cover is run, because no candidate meets the count. The bound of five new classes per ordinary cycle is the geometry in C017 together with the ordering argument.

## Kind

Proof inside this family of single edits. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
