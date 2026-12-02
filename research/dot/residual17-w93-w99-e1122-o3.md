# Exclude two even ones, two even twos, and one odd three at W93 and W99

At 39 holes and retained value 35, an open nonborrowed sequence cannot have two even-hole chains of shortfall one, two even-hole chains of shortfall two, and one odd-hole chain of shortfall three, with every other chain saturated. The W93 target has ten chains, nine links, and 119 rows. The W99 target has eleven chains, ten links, and 124 rows.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) generates 108 local templates; 78 survive eligibility and normalization. Its resource-word reversal condition admits fourteen possible first tokens. Twelve were exhausted directly in nine groups. The two remaining first tokens (0 and 2) each admit precisely nineteen two-mark prefixes. The split keeps a canonical marked-resource word only if its first two tokens are in the selected group, before accumulating its prefix and suffix masks. Thus every canonical word is searched in exactly one group, and there is no assumption about unmarked chains occurring between marks. Every target walk has a complete marked word, so filtering a whole word cannot eliminate a walk belonging to another group. Internal nodes can be shared between runs and are not added as unique nodes.

The direct groups and refinements cover 142,920 canonical marked-resource words in all. Both exact occupancy modes agreed on the entire counter ledger within every group; all groups exhausted before their visit limit with no target leaf. This is the fifth of 55 typed profiles ruled out at these fixed targets. It does not rule out other profiles, borrowed configurations, or a new playlist length. The unrestricted interval remains 5,901 to 5,905 plays.

## Reproduce

Use the `capD.txt` input pinned in the [paired verifier instructions](residual17-w93-w99-o2-seven-ones.md). The listed patch does not modify the existing solver. It produces a temporary copy in the same directory so the original relative module imports continue to work.

```sh
dir=research/dot
tmp=$(mktemp "$dir/.e1122-o3.XXXXXX.cjs")
trap 'rm -f "$tmp"' EXIT
patch -s -o "$tmp" "$dir/verify-residual17-w93-w99-o2-seven-ones.js" < "$dir/residual17-w93-w99-e1122-o3.diff"
node "$dir/verify-residual17-w93-w99-e1122-o3.js" capD.txt "$tmp" inventory
node "$dir/verify-residual17-w93-w99-e1122-o3.js" capD.txt "$tmp"
```

With no fourth argument, the verifier reproduces all 21 bounded jobs from the [ledger](residual17-w93-w99-e1122-o3.json) in both occupancy modes. Use a zero-based job number (0–20) as the fourth argument to replay one job. Use `inventory` for the coverage audit only.
