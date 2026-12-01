# Ordinary-kernel row caps through shortfall six

This extends the [budget-five census](defect17-shortfall-budget5.md) across ordinary nonborrowed kernels of retained weight at most 102, without prescribing their link count, parity type or other components. A constituent chain with holes (h) and rows (r) has shortfall (d=5+2h-r). If (dle6), then (rge2h-1) and (6r-hle720) force (hle66). The pinned one-chain cap rules out (43le hle66) in that budget and (d<0) for smaller (h); the class-count bound rules out negative shortfall at larger (h). The two normalized catalogue generators agree on all 7,807 templates.

The bit search uses exact masks and relative placements, with a bounded cache for high-shortfall labels. The independent literal search enumerates the absolute allowed entries and uses individual class ownership marks. Different exact partitions make the two searches runnable in parallel: one partitions at the third placed chain and the other at the second. Each distinct legal prefix before the partition depth is counted in exactly one shard. Each prefix at that depth is assigned to exactly one shard along with its entire successor subtree. The merge sums exact integer cells and counts the empty root once. The original budget-three histogram is reproduced by both partition rules as a control.

Both modes agree on **1,276,168,158** visits including the empty root, with **1,794** occupied histogram bins. They reproduce all 1,380 earlier bins and add 414 exact-six bins. There are 302 tightened row-cap cells relative to the common pre-histogram table, versus 287 through budget five. No cells at three joins or fewer change. The separately excluded twelve-chain, 36-hole, shortfall-six cell is absent, in agreement with the [eleven-link proof](residual17-w102-eleven-link-closed.md).

The scalar relaxation removes **906** more profiles versus budget five, including 766 with retained weight at least 91. With the prior mixed-packing filters retained, the count likewise drops by 906, from 994,987 to 994,081, including 766 with retained weight at least 91. The scalar and mixed reductions are alternative comparisons, not additive. These counts are arithmetic profiles, not whole playlists. The unrestricted interval remains unchanged.

## Replay

From the repository root with the usual SHA-pinned D/RX tables:

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-shortfall-budget6.cpp" -o check-six
node "$p/verify-defect17-shortfall-budget6.js" capD.txt capD_r.txt ./check-six grid6.txt mixed
```

The wrapper regenerates the entire input and replays both occupancy modes. Omit `mixed` to check the scalar census alone. Use `geometry-only` to omit the profile census, or `reports-only bits.txt literal.txt` to validate previously recorded complete reports and then replay the scalar census.

To reproduce the four-shard searches, first generate the same grid and compile the additional literal source:

```sh
node "$p/verify-defect17-shortfall-budget6-input.js" capD.txt capD_r.txt grid6.txt
c++ -O3 -std=c++20 "$p/verify-defect17-shortfall-budget6-literal.cpp" -o check-six-literal
for s in 0 1 2 3; do
  HARUHI_SPLIT_THIRD=1 ./check-six grid6.txt 6 bits "$s" 4 > "bits-$s.txt" &
  HARUHI_SPLIT_SECOND=1 ./check-six-literal grid6.txt 6 literal "$s" 4 > "literal-$s.txt" &
done
wait
python "$p/merge-ordinary-kernel-histograms.py" bits.txt bits-0.txt bits-1.txt bits-2.txt bits-3.txt
python "$p/merge-ordinary-kernel-histograms.py" literal.txt literal-0.txt literal-1.txt literal-2.txt literal-3.txt
cmp bits.txt literal.txt
node "$p/verify-defect17-shortfall-budget6.js" capD.txt capD_r.txt ./check-six grid6.txt reports-only bits.txt literal.txt
```

Run fewer shards concurrently on a memory-constrained machine.
