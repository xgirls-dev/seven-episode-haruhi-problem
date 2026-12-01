# Three equal shortfall-two marks at W96 and W90

This closes the even-only quota `e2+e2+e2` in the [retained weight 96, value 35, ten-link lane](residual17-w96-mixed-three-mark.md). The target has eleven chains, 36 holes and 121 rows, with total shortfall six. Each of the other eight chains is saturated.

## Refine reversal by marked hole counts

The [exact entry-reversal map](residual17-w96-mixed-three-mark.md) reverses the chain order without changing any chain's rows, holes or typed shortfall. Instead of comparing only the sequence of positive types, compare the sequence of pairs `(positive type, hole count)` to its reverse. Ignore saturated chains. A valid geometry or its reverse realizes the lexicographically smaller resource word. If those words tie, keep both orientations.

The admissible words are generated from the complete chain catalogue and typed multiplicities; their hole sum must allow the remaining saturated chain count to reach 36. This is an arithmetic condition, not an assumption that the required saturated chains can physically attach. The e2+e2+e2 case has 498 arithmetic-compatible words, of which 58 are palindromic, leaving 278 canonical words before geometry.

On the previously closed e3+e3 control, the unfiltered run independently counts how many complete-mark prefixes have a palindrome of marked resources. At every depth the oriented count is exactly half the sum of unfiltered and palindromic counts, as required. Total visits (including depths before both marks) fall from 686,465 to 487,103 on that control.

## Result

The exact e2+e2+e2 catalogue has 41 normalized chains: three saturated and 38 marked. Bit-mask relative-seam and all-24 literal-seam replays visit **1,329,687** oriented states each and agree on every depth count, including the count after all three marks. Neither reaches the target or a cap. The 104 visited depth-ten prefixes have not yet used all three marks.

There is no depth-ten prefix with all marks present. Therefore these exact replays also exclude ten real chains of this quota with 32, 34 or 36 holes by appending a virtual saturated chain in the arithmetic only. At 36 holes this closes the same quota in the W90 nine-link, value-35 lane. With earlier checks, four quotas remain in each of the fixed W96 and W90 lanes. The unrestricted numerical range is unchanged.

```sh
node research/dot/verify-residual17-w96-even-three-equal.js capD.txt
```

Checks include the pinned capD digest, the palindrome control, and the exact bit/literal geometry certificates.
