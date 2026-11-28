# C011. Periods 87 and 99 on the archived paths

## Claim

Re-run the attachment scan for periods 87 and 99 at minimum cycle score 3 on the archived paths. The summary is 17,589 paths, 20,160 relabelings, 162,026,070 comparisons, 127 density hits, and 26 candidates. Every candidate cycle has period 87. Re-solving those 26 candidates with the ordinary six-cycle exact cover, node cap 250,000, finishes with no cap and no word. Period 99 contributes no candidate.

## Scope

The scan and the cover are both re-executed. The family is archived paths plus one score-3 cycle of period 87 or 99, filled by ordinary six-cycles at the recorded slot count. The fill note is not machine-checked. Other periods and paths outside the bank are outside the claim.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
