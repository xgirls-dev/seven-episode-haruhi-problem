# Targeted shortfall-seven caps and two-loss repairs

This refines the [shortfall-six](defect17-shortfall-budget6.md) ordinary-kernel bounds in two ways. It does not assume that a kernel is the only component. It does not close a complete playlist length.

## Fifteen cap targets

We selected 15 cap cells at one to four internal weight-four links for exact testing. In each, the existing cap permits a kernel with total shortfall seven. We ask whether the cap can actually be attained. This is a finite set of targets, not a complete shortfall-seven histogram.

The regenerated template grid covers every constituent with shortfall at most seven. Indeed its declared row budget requires (rge 2h-2), hence (6r-hle720) implies (hle66); the pinned one-chain cap excludes (43le hle66) for these shortfalls. For any contiguous subrun of shortfall at most six, its count of chains and holes must occur in the [exact histogram](defect17-shortfall-budget6.json). For a shortfall-seven subrun there are two possibilities:

- A single shortfall-seven constituent lies between two zero-shortfall runs. Their hole counts must add to the prescribed total.
- At least two constituents have positive shortfall. There is a cut between those marks with both subruns of positive shortfall at most six. Both separate histogram states must exist.

These are necessary tests, not splicing rules that admit a completion. For every unresolved target the DFS checks actual label choices, class ownership and contiguous row caps. A recorded witness retires only its own target from the prefix feasibility test. It cannot remove a branch capable of reaching another unresolved target. Literal and bit-mask traversal give the same 15 attainability bits; an independent script checks the seven positive witnesses in each mode.

The eight impossible cap cells have four links and (h=33,34,35,36,37,38,39,41). Their caps fall from (84,86,88,90,92,94,96,100) respectively by one row. The scalar relaxation removes 417 profiles, 345 at retained weight at least 91.

## Four pairs require at least three row losses

Keep holes fixed for zero-link chains with 23, 24 or 26 holes. At each pinned cap and one and two rows below it, generate every normalized chain template in both ownership modes. Normalize the first member's frame, and test all relative relabelings of the second member's class set. There is no seam assumption in this pair test, so requiring disjoint ownership is a relaxation.

The literal test tries labels directly. The bit test removes labels that put any class in an already owned position. Both check all splits of at most two total lost rows (up to interchange of equal-hole members). They agree that the following ordinary, nonborrowed pairs cannot fit with fewer than three combined row losses: **23+24, 23+26, 24+26, and 26+26**. The equal pairs 23+23 and 24+24 admit a relaxed placement at total loss two, and are not included in the new inequalities.

The existing exact deficit solver now accepts these four unloaned-pair demands. Every selected deficit can be truncated at three without weakening an inequality, because coefficients are positive integers and no right-hand side exceeds three. This changes no older rule or default case. The pair-only mixed relaxation removes 268 profiles, 190 with retained weight at least 91.

With both new restrictions applied together and all previous mixed-packing filters retained, the count drops from 994,081 to 993,396: **685** fewer relaxed profiles, including **535** at retained weight at least 91. This is an exact joint rerun, not an addition of separate estimates.

The counts are relaxed arithmetic profiles, not candidate playlists. The unrestricted interval remains 5,901 to 5,905.

## Replay

From the repository root with the SHA-pinned D/RX tables:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
c++ -O3 -std=c++20 "$p/verify-defect17-priority-shortfall7.cpp" -o check-priority
c++ -O3 -std=c++20 "$p/verify-defect17-high-hole-demand3.cpp" -o check-repairs
node "$p/verify-defect17-priority-shortfall7-and-repairs.js" capD.txt capD_r.txt grid.txt ./check-priority ./check-repairs replay
```

Append `geometry-only` to replay the geometry and independent positive-witness checks without repeating the scalar and mixed arithmetic censuses.
