# C023. The period 151–180 census at score 7 is complete

## Claim

Re-execute `node continuation/check-cycles.js 151 180 7`. Its stdout, parsed as one JSON object per line, is exactly the census in `cycles.jsonl`: one row for every period from 151 through 180, minimum score 7, and the same map from normalized spelling to score. That file contains 326 cycles. Each spelling is a simple cycle whose score equals `6c - 5ℓ`, including one period-173 cycle of score 11.

## Scope

Completeness is relative to `check-cycles.js` at the hashed revision: simple cycles up to rotation and relabeling, anchored on a cheap run of length 0 through 5. This certificate re-executes that program. It does not contain a second implementation. Periods outside 151 through 180, and scores below 7, are outside the claim.

## Kind

Proof inside that program's search. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```

The re-execution takes about 40 minutes.
