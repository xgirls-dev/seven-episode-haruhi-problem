# C013. The period-173 score-11 cycle does not complete an archived path

## Claim

Re-run the attachment scan for period 173 at minimum cycle score 11 on the 17,589 archived paths. The summary is 5,040 relabelings, 86,412,242 comparisons, 47 density hits, and 1 candidate. Re-solving that candidate with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word.

The cycle has score 11, as checked from its spelling by the same score formula used in C012.

## Scope

The scan and the cover are both re-executed. The family is archived paths plus one relabeling of this score-11 shape, filled by ordinary six-cycles at the recorded slot count. The fill note is not machine-checked. Paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
