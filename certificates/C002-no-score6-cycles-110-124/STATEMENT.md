# C002. No simple cycle of score 6 or more in periods 110 through 124

## Claim

In the directed graph whose vertices are the 7^6 words of length 6 on the alphabet {1,...,7}, with an arc for each appended symbol, `continuation/check-cycles.js` finds no simple cycle of period 110, 111, ..., or 124 whose score `6c - 5ℓ` is at least 6. Here `ℓ` is the period and `c` is the number of distinct rotation classes among the states with six distinct letters. Cycles are reported up to rotation and relabeling.

## Scope

The enumeration is whatever `check-cycles.js` at the hashed revision performs: one normalized representative for each shape, anchored on a longest cheap run of length 0 through 5. This certificate re-executes that program. It does not contain a second implementation, and it says nothing about periods outside 110 through 124 or about scores below 6.

## Kind

Proof inside the search performed by the hashed program. No fill lemma.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
