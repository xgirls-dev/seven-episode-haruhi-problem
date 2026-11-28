# C006. The 98 record words have no short deletion and no de Bruijn bridge

## Claim

Take each of the 98 catalogue words. Delete one copy of every permutation arc and decompose the remaining directed graph into an open path and simple cycles by the procedure in `continuation/shortcut-records.py`. Reassembling that path and those cycles with one copy of every permutation produces a word of length 5,905 that still contains all 5,040 permutations.

In that decomposition, no contiguous deletion of 1, 2, or 3 symbols preserves every permutation, and no deletion between two occurrences of the same six-symbol state does either. Replacing the subpath between any two of its states by a de Bruijn walk of length 1 through 6, shorter than the subpath, never preserves both the classes that the cycles do not cover and the connectivity of the cycles, while also avoiding permutation arcs and vertices of the cycles. There is no such walk.

## Scope

The bridge check is exhaustive for walks of length at most 6 in the six-symbol de Bruijn graph, on this one decomposition of each catalogue word. It is not a claim about longer replacement walks, about a different partition of the supplementary arcs into a path and cycles, or about words outside the catalogue. No fill lemma is used.

## Kind

Proof inside that neighborhood. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
