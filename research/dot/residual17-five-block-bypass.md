# Five-block rows can be deleted without changing the link count

This is a structural reduction for open, nonborrowed retained sequences in the [cost-137 model](u25-global-5902-coverage.md). It extends the [outermost-row trimming rule](residual17-terminal-row-trim.md) to a particular row length even in the interior of a sequence.

## Exact bypass

Let the first block of a five-block row be `a b c d e f g`, with distinct symbols, and suppose the chain includes another row after it. Inside the row the weight-two step rotates the first six symbols and keeps the seventh fixed. After four such steps, the last entry is `e f a b c d g`, whose exit is `g e f a b c d`. Every exact weight-three continuation therefore begins `a b c d`, the same four-symbol prefix as the removed row. An incoming weight-three seam remains exact after the bypass, and an incoming weight-four seam also remains exact because the first three symbols agree. No shorter seam appears: the new first symbol a occurs in the preceding exit exactly at the old shift. A leftmost row can simply be removed without an incoming seam. By [exact reversal](residual17-w96-mixed-three-mark.md) the same removal works for the final row of a chain with an earlier row.

Thus **any** five-block row of a chain with at least two rows is removable. Each deletion removes exactly one row and one hole, preserves the number of chains and weight-four links, and preserves retained value. All retained classes are a subset of the original distinct classes. To remove several such rows, never remove the final surviving row of a chain. A chain with any row of a different length lets us delete all its five-block rows; an all-five chain lets us delete all but one. Let m be the sum of these deletion credits over the chains.

## Cap consequences at retained value 35

If the pinned value cap at (s,H−k) is below 35 after k deletions, the original sequence cannot have m≥k. A smaller-hole cap need not be monotone: when needed, delete exactly the first forbidden number, not all available rows.

| Weight-four links s | Original holes H | Original weight | First forbidden deletion count | Max credits |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 36 | 84 | 5 | 4 |
| 8 | 37 | 85 | 6 | 5 |
| 9 | 36 | 90 | 3 | 2 |
| 9 | 37 | 91 | 4 | 3 |
| 10 | 36 | 96 | 1 | 0 |
| 10 | 37 | 97 | 2 | 1 |

Thus the W96 target permits no removable five-block row and the W97 target permits at most one. A W97 sequence with one deletion would give a W96 sequence with the corresponding trimmed typed quota. The W90 target permits at most two.

For the two remaining W96/W90 quotas, this does not itself reduce the complete local catalogues. Every chain there has even holes and shortfall at most two. Deleting five blocks would turn its shortfall d into d−1 and its hole count odd, contradicting the single-chain cap requiring odd-hole shortfall at least two. No chain of this small shortfall is a single row. The same local cap already forces their two outermost rows full: deleting a row with x≥2 holes would make the local shortfall d+1−2x negative. The global deletion argument is useful when considering higher-shortfall quotas; it is not a new unrestricted numerical bound.

## Replay

```sh
node research/dot/verify-residual17-five-block-bypass.js capD.txt
```

The checker verifies both pinned blobs. It checks all 181,440 weight-three and 725,760 weight-four incoming/next-row combinations around a five-block row, then audits 4,377 deletions on literal normalized chains. It also verifies all cap thresholds in the table.
