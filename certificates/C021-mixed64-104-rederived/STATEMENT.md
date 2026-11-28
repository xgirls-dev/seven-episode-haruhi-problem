# C021. Pairs from periods 64 and 104, list re-derived

## Claim

Re-run the two-cycle attachment scan for periods 64 and 104 at minimum cycle score 4 on the archived paths. The summary is 17,589 paths, 8,820 relabelings, 15,174,512 comparisons, 47,647 density hits, and 4,226 candidates. Of those candidates, 4,074 use periods 64 and 104, and 152 use two period-64 cycles. Every cycle is simple and has score at least 4. Re-solving the 4,226 candidates with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word.

## Scope

This is the same family as C009, with the candidate list re-derived rather than taken as an input. The ordinary-cycle geometry is checked by C017. The ordering argument is still the reason an empty cover means no ordinary-cycle completion. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
