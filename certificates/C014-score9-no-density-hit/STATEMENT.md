# C014. Score-9 cycles at periods 171 and 177 miss the archived paths

## Claim

Re-run the attachment scan for periods 171 and 177 at minimum cycle score 9 on the archived paths. The summary is 17,589 paths, 11,760 relabelings, 201,702,172 comparisons, 0 density hits, and 0 candidates.

A density hit is a path-and-cycle pair that meets the score and arc-count test used by the scanner. Zero density hits means no pair is close enough, on that test, to be worth an exact cover.

## Scope

The scan is re-executed. The family is archived paths plus one relabeling of a score-9 shape of period 171 or 177. No exact cover is run, and the fill note is not used. Paths outside the bank and cycles of other scores are outside the claim.

## Kind

Proof inside that scan. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
