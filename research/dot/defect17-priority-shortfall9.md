# Five more four-link row caps fall at shortfall nine

The [shortfall-eight proof](defect17-priority-shortfall8-and-repairs.md) lowered seven four-link caps. At the new caps, each of the seven targets requires five ordinary consecutive chains whose shortfalls sum to nine. The 34- and 35-hole targets attain their new caps; the 36-, 37-, 38-, 39-, and 41-hole targets do not. For the latter five, the caps fall from 88, 90, 92, 94 and 98 rows to 87, 89, 91, 93 and 97 rows, respectively. The two positive witnesses from each replay are independently checked.

## Exhaustiveness

A constituent's hole count is at most 41 because holes are nonnegative. Its positive row count and the one-chain row cap restrict its shortfall. For each of these loose types, use the additive hole/shortfall DP to check whether four other types could reach one of the seven targets. Four actual constituents would provide a valid DP completion. Both normalized catalogues therefore include every necessary type, and agree on all 90,206 templates.

For a contiguous run of shortfall eight or nine, split between positive marks if possible. Each side then has smaller positive shortfall. Otherwise, the unique positive constituent must be between two zero-shortfall runs. When extending the prior support table to debt eight for this proof, rebuild it using candidate types for **this** budget-nine scope. The table from the shortfall-eight target run could omit a type that occurs only in a budget-nine completion. The exact excluded budget-seven and budget-eight cap cells are still absent in either case.

The support tables only prune necessarily impossible prefixes and contiguous runs. Exact search checks every compatible relabeling, rejects any repeated circular class, and checks each contiguous cap. The bit-mask and literal replays agree on all seven decisions.

With all prior filters in the priority shortfall series retained, the full mixed arithmetic replay lowers the count from 992,956 to 992,777. This is 179 relaxed arithmetic profiles, 136 with retained weight at least 91, not 179 candidate playlists.

## Replay

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid7.txt
c++ -O3 -std=c++20 "$p/verify-defect17-priority-shortfall9.cpp" -o check-priority9
node "$p/verify-defect17-priority-shortfall9.js" capD.txt capD_r.txt grid7.txt ./check-priority9 replay9
```

Append `geometry-only` to skip the mixed arithmetic census. This proof applies only to the stated row caps; the unrestricted interval remains 5,901–5,905.
