# C019. Score-6 cycles on the archived paths, list re-derived

## Claim

Re-run the attachment scan for periods 138, 144, and 150 at minimum cycle score 6 on the archived paths. The summary is 17,589 paths, 313,320 relabelings, 5,348,909,840 comparisons, 7,349 density hits, and 1,162 candidates. Each candidate cycle has one of those periods and score 6. Re-solving the candidates with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word.

## Scope

This is the same family as C005, with the candidate list re-derived rather than taken as an input. The ordinary-cycle geometry is checked by C017. The ordering argument is still the reason an empty cover means no ordinary-cycle completion. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
