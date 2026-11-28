# C012. Simple cycles of score at least 7 in periods 151 through 180

## Claim

`cycles.jsonl` has one row for every period from 151 through 180. Across those rows there are 326 cycles. Each spelling is a simple cycle on the alphabet {1,...,7}, and the score stored beside it equals `6c - 5ℓ`, where `ℓ` is the length and `c` is the number of distinct rotation classes of its six-distinct states. Every stored score is at least 7. One cycle has period 173 and score 11 (146 classes). Two cycles have score 9, at periods 171 and 177, and period 177 has two shapes of score 9. Periods 152, 158, 164, 170, and 176 include shapes of score 8.

## Scope

The verifier recomputes simplicity and the score of every spelling in the file. It does not re-execute `continuation/check-cycles.js`. The file is the stdout of one run of `node continuation/check-cycles.js 151 180 7`, which took about 38 minutes on this machine. This certificate does not repeat that run, so it does not by itself prove that a shape absent from the file does not exist. It does prove that the listed cycles exist and have the listed scores.

## Kind

Proof of existence and of the scores of the listed cycles. Not a completeness proof and not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
