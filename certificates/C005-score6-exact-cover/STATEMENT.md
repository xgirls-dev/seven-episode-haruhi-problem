# C005. Score-6 attachments at periods 138, 144, and 150 have no ordinary six-cycle completion

## Claim

Each line of `pairs.jsonl` gives an open path, one simple cycle of period 138, 144, or 150 and score 6, and a number of ordinary six-cycle slots. There are 1,162 lines. For every line the exact-cover search in `continuation/finish-attachments.py`, with node cap 250,000, finishes without a cap and without a word of length at most 5,904.

The geometric side conditions are the same as in C003, with score 6 and these three periods in place of score 7. Slack is in {0, 1, 2, 3, 4}, the supplementary-arc count is at most 858, and the score sum is at least 24.

## Scope

The claim is about these 1,162 instances only. The filter that extracted them from the archived paths is not re-run. The six-cycle fill note is the interpretation that an empty cover means no ordinary-cycle completion; that note is not machine-checked.

## Kind

Proof for these instances and this slack range. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
