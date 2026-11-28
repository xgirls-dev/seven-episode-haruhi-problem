# C018. Score-7 cycles on the archived paths, list re-derived

## Claim

Re-run the attachment scan for periods 133, 139, and 145 at minimum cycle score 7 on the archived paths. The summary is 17,589 paths, 100,800 relabelings, 1,723,966,918 comparisons, 159 density hits, and 18 candidates. Each candidate cycle has period 133, 139, or 145 and score 7. Re-solving the 18 candidates with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word.

## Scope

This is the same family as C003, with the candidate list re-derived rather than taken as an input. The fill note's geometry is checked by C017. The ordering argument is still the reason an empty cover means no ordinary-cycle completion. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
