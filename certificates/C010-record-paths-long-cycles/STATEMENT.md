# C010. Record open paths do not accept a fresh period-35 or score-8 period-104 cycle

## Claim

The 98 open paths in `paths.txt` are the supplementary paths of the catalogue words. Deduplicated, there are 34. Re-running the attachment scan against these paths alone:

- one cycle from period 35 with score at least 5 produces 0 candidates (0 density hits);
- one cycle from period 104 with score at least 8 produces 0 candidates (0 density hits);
- two cycles from period 35 with score at least 5 produce 0 candidates. That run does record 2,944 density hits, and every one of them fails the connectivity budget before a candidate is written.

## Scope

The scans are re-executed. A density hit is a pair that meets the score and arc-count test; a candidate is a pair that also meets the connectivity and ordinary-cycle tests. Zero candidates means the exact-cover stage has nothing to solve. Paths outside this list, and exceptional cycles of other periods, are outside the claim. No fill lemma is required, because no completion is attempted: the filters already reject every pair.

## Kind

Proof inside those three scans. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
