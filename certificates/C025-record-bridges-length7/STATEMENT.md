# C025. No length-7 bridge of a record path meets the class budget

## Claim

On each of the 34 distinct paths in `paths.txt`, replace the states strictly between two path states by every de Bruijn walk of length 7. A length-7 walk is one free symbol followed by the six symbols of the target state. Discard walks that use a permutation arc, repeat a state, or use a state that remains on the path outside the replaced segment. For every remaining simple path, `a + 5 * floor((858 - p) / 6)` is at most 718, never 720 or more. There are 19,642,632 such walks.

## Scope

Length 7 only. Lengths 1 through 6 are C024. Several edits on one path, and paths outside this list, are outside the claim. No exact cover is run. The five-class bound is C017 plus the ordering argument.

## Kind

Proof inside this family of single edits. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
