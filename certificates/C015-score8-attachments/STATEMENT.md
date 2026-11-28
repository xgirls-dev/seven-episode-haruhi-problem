# C015. Score-8 cycles at periods 152, 158, 164, 170, and 176

## Claim

Re-run the attachment scan for those periods at minimum cycle score 8 on the archived paths. The summary is 17,589 paths, 151,200 relabelings, 2,593,081,333 comparisons, 223 density hits, and 5 candidates. The five cycles have periods 152, 158, or 164 and score at least 8. Re-solving them with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word. Periods 170 and 176 contribute no candidate.

## Scope

The scan and the cover are both re-executed. The family is archived paths plus one such cycle, filled by ordinary six-cycles at the recorded slot count. The fill note is not machine-checked. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
