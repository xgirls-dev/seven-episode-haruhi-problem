# The e2+e2+e1+e1 quota at W96 and W90

This rules out the even quota with two shortfall-two and two shortfall-one chains among eleven in the fixed [W96 value-35 ten-link lane](residual17-w96-even-four-mixed.md). The lane has 36 holes and 121 rows. It is a sequence exclusion; no hypothesis about missing-class attachments is needed.

## Canonical marked suffixes

As in the [marked-resource reversal proof](residual17-w96-even-three-equal.md), a complete mark word is the ordered list of positive typed shortfalls and their hole counts, with all saturated chains omitted. Keep the lexicographically smaller of each word and its reverse, keeping both geometric orientations when the words tie. There are 12,858 arithmetic-compatible words in this quota, 78 palindromic, and 6,468 canonical words.

For each prefix of a canonical word, collect the exact set of hole sums for its remaining marked chains. Add all attainable hole sums of the remaining saturated chains (even integers from zero through four per chain). That makes an exact arithmetic test for a future mark-order completion. It neither assumes a seam exists nor prunes any eventual geometric candidate. The replay independently reconstructs each prefix's residual set from its full canonical words on the earlier e2+e2+e2 control. There the count after all marks agrees at every depth with the earlier verifier; the new test saves only 17 visited states, not a measured runtime gain.

## Checked scope

The two exact modes generate the same 56 normalized chains. One uses relative-seam bit-set occupancy; the other tries all 24 literal seams and verifies passing footprints from the actual block entries. Both exhaust **6,557,248** visited states and match the full depth vectors. No solution or cap is reached. Although there are 390 depth-ten prefixes, none has used all four marks.

In particular the same quota fails at ten real chains with 32, 34 or 36 holes. Orient the real sequence's complete marked word, then virtually append one saturated chain only in the arithmetic. At 36 holes that gives the W90 nine-link, value-35 case. No extra terminal-row rule was used, so the transfer does not depend on the stronger W96 endpoint condition.

Fourteen of sixteen typed quotas are now closed in each of the fixed W90 and W96 lanes. The two remaining are e2+e1+e1+e1+e1 and e1+e1+e1+e1+e1+e1. The unrestricted numerical range is unchanged.

```sh
node research/dot/verify-residual17-w96-even-four-balanced.js capD.txt
```
