# The o2+e4+e1 quota at W91 and W97

This excludes open, nonborrowed retained kernels at H=37 and V=35 with one odd shortfall-two chain, one even shortfall-four chain and one even shortfall-one chain. The other chains are saturated. W91 has ten chains and 117 rows; W97 has eleven chains and 122 rows. This is the ninth of 21 quotas in each fixed lane.

## Contiguous row deletion

Within one chain, remove a nonempty contiguous segment of k rows, leaving at least one row in the chain. For an interior segment require that the preceding exit and succeeding entry have exact join weight 3. For a leading segment require that the first three symbols of the new entry match those of the old entry; for a trailing segment require the analogous equality of the last three symbols of the exit. The latter two conditions preserve any adjacent weight-4 seam: they preserve its three-symbol overlap, and a longer overlap would put the same symbol of a permutation at the heads of two distinct suffixes (or, at the trailing end, at the ends of two distinct prefixes). At a global endpoint there is no external seam to check. All other seams are unchanged; deleting classes cannot create a repeated class.

If x holes were deleted, there are H-x remaining holes at the same number of links, and value V+x-k. Whenever this exceeds the applicable cap, the original template is impossible in that target. The checker applies this test separately with s=9 and s=10, never transferring a stronger W97 cap to W91.

## Exact replay

Of 250 raw templates, 235 survive the five-block row prohibition. The new test discards zero of those templates for W91 and six for W97. In each of two exact occupancy modes, the joint search visits 351,659 states of which 155,574 have the W91 flag and 323,027 have the W97 flag. After all marked chains have appeared, the greatest depths are eight and nine respectively. Neither mode reaches a complete candidate or a visit cap, and both reproduce the entire recorded depth vectors. No runtime gain is claimed.

```sh
node research/dot/verify-residual17-w97-o241.js capD.txt
```

The unrestricted 5,901 to 5,905 interval is unchanged.
