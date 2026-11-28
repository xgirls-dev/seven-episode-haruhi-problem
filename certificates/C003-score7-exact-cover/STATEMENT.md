# C003. Eighteen score-7 attachments have no ordinary six-cycle completion

## Claim

Each line of `pairs.jsonl` gives an open path, one simple cycle of period 133, 139, or 145 and score 7, and a number of ordinary six-cycle slots. For every line the exact-cover search in `continuation/finish-attachments.py`, with node cap 250,000, finishes without a cap and without a word of length at most 5,904.

On each line the path is a simple walk in the six-symbol graph, the cycle is a simple cycle whose score `6c - 5ℓ` equals 7, the two share the classes recorded by the overlap in the score sum, and the slot count leaves slack `5 * slots - (missing classes)` in {0, 1, 2, 3, 4}. The path score plus the cycle's actual contribution minus 6 points per unit of slack is at least 24, and the implied supplementary-arc count is at most 858.

## Scope

The claim is about these 18 instances only. It does not re-derive the list from the path bank. Producing the list was a separate filter over archived paths and relabelings of the score-7 shapes; that filter is not re-run here. A negative result rules out an ordinary six-cycle completion inside the slack range above. It does not rule out a different filler. That limitation is the six-cycle fill note in `certificates/lemmas/six-cycle-fill.md`, which this certificate does not machine-check.

## Kind

Proof inside the stated instances and the slack range, assuming the fill note for the interpretation "no ordinary-cycle completion of these instances". The unsatisfiability itself is recomputed.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
