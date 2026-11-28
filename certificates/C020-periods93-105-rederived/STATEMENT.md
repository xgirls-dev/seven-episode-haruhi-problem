# C020. Periods 93 and 105 on the archived paths, list re-derived

## Claim

Re-run the attachment scan for periods 93 and 105 at minimum cycle score 3 on the archived paths. The summary is 17,589 paths, 245,280 relabelings, 1,980,711,389 comparisons, 1,364 density hits, and 519 candidates. Each candidate cycle has one of those periods and score 3. Re-solving the candidates with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word.

## Scope

This is the same family as C008, with the candidate list re-derived rather than taken as an input. The ordinary-cycle geometry is checked by C017. The ordering argument is still the reason an empty cover means no ordinary-cycle completion. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
