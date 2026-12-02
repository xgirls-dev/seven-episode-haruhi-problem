# Exclude odd two, even two, and five even ones at W93 and W99

The fixed H=39, V=35 open nonborrowed lanes exclude one odd-hole shortfall-two chain, one even-hole shortfall-two chain, and five even-hole shortfall-one chains, with all others saturated. W93 has nine links and 119 rows; W99 has ten links and 124 rows.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) regenerates 59 normalized local templates. The five group declarations cover all fourteen first-resource tokens exactly once. Bitset and literal occupancy runs agree with no leaf at either target and no visit cap hit.

| Retained weight | Flagged visits summed across groups per mode | Greatest depth reached | Target depth |
| --- | ---: | ---: | ---: |
| 93 | 1,976,605 | 9 | 10 |
| 99 | 5,769,217 | 10 | 11 |

There were 5,818,602 union prefix visits per mode, including unmarked prefixes that may occur in more than one group. The standalone check reproduces the counts, and missing and duplicate group declarations fail the inventory check. An all-contiguous-chain-window diagnostic on the nine largest tokens did not cut any visit and is not needed for this replay.

```sh
node research/dot/verify-residual17-w93-w99-o2-e2-five-ones.js capD.txt
node research/dot/verify-residual17-w93-w99-o2-e2-five-ones.js capD.txt 64,66
```

This is a third exact profile exclusion for these two fixed lanes. The unrestricted interval remains 5,901 to 5,905 plays.
