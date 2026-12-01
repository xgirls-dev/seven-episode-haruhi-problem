# The e3+e1+e1+e1 quota at W96 and W90

This closes one more all-even quota in the fixed [W96 ten-link lane](residual17-w96-even-three-equal.md): a nonborrowed, open sequence of retained value 35, 36 holes, eleven chains and 121 rows. The positive shortfalls are 3, 1, 1, 1, and every other chain is saturated.

The [marked-hole reversal](residual17-w96-even-three-equal.md) compares the positive chain types and their hole counts to their reversal, leaving saturated chains out of the comparison. The arithmetic has 7,356 compatible marked resource words in this quota and 3,678 canonical words. The type multiplicities prohibit a palindrome, so each word pairs with its distinct reverse. This is an arithmetic count, not a count of possible geometries.

The two exact replays regenerate the same 99 normalized chains and visit **4,457,636** oriented prefixes apiece. One uses bit-set occupancy and relative compatible links; the other tries all 24 exact links and verifies passing footprints against literal block spellings. The depth vectors and counts after all marks agree. Sixteen prefixes reach nine chains after all four marks; none reaches ten chains. No full sequence or cap occurs.

Therefore the quota is also impossible at ten real chains with 32, 34 or 36 holes: first orient the real marked word, then arithmetically pad the hole total with one saturated chain. This excludes the same quota at retained weight 90, nine links and value 35 when holes equal 36. No new eight-link conclusion is implied by the prefix counts.

Thirteen of sixteen typed quotas are now closed in each of the fixed W90 and W96 lanes. The three still outside these checks are `e2+e2+e1+e1`, `e2+e1+e1+e1+e1`, and `e1+e1+e1+e1+e1+e1`. The unrestricted range stays 5,901–5,905.

```sh
node research/dot/verify-residual17-w96-even-four-mixed.js capD.txt
```

The wrapper validates the pinned capD blob and calls the existing exact engine in both modes.
