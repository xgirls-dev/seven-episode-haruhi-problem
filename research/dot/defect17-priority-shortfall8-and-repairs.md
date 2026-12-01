# Targeted shortfall-eight caps and three-loss repairs

This extends the [shortfall-seven cap and pair proof](defect17-priority-shortfall7-and-repairs.md). It only changes the stated relaxation; it does not close a playlist length.

## Seven four-link caps fall again

The previous proof invalidated the old caps in eight cells. This pass checks the new cap in each cell, where a five-chain ordinary kernel would have total shortfall eight. In both enumeration modes the target with 33 holes admits a placement, and the seven targets with 34, 35, 36, 37, 38, 39, or 41 holes do not. Their caps fall from 85, 87, 89, 91, 93, 95, and 99 rows, respectively, by one row each. Each mode's positive placement has been checked independently.

To prove completeness of the constituent catalogue for these targets, start with every positive-row one-chain type at up to 41 holes and shortfall at most eight, obeying its one-chain cap. The 41-hole bound is immediate since constituent holes are nonnegative and no target has more. A loose additive DP asks whether four other types can reach the residual hole and shortfall sums for any of the eight targets. A constituent used in a real placement passes this test by taking the other four actual types. The retained 116 types generate 27,772 normalized templates in each of two independently implemented catalogue modes.

For any contiguous subrun of shortfall eight, either it contains two or more positively marked constituents and can be cut between marks, or one shortfall-eight constituent lies between two zero-shortfall runs. The two sides in the cut case have positive shortfall at most seven. Use the earlier necessary support tables for these subruns. In the single-mark case use the shortfall-eight types in the target catalogue; that is safe here because the single-mark constituent is also a constituent of the entire prescribed five-chain target. These are necessary tests only. In both enumeration modes the DFS also checks actual relabelings, disjoint rotation-class ownership, and the row cap for every contiguous subrun.

## Three pairs require at least four losses

The previous proof already ruled out total loss zero, one, or two for ordinary nonborrowed hole pairs 23+24, 23+26, 24+26, and 26+26. Regenerate the normalized zero-link templates at each pinned cap and three rows below (including the intermediate levels). For each of the four pairs, try every allocation of exactly three total lost rows and all relative relabelings, up to interchange of two equal-hole roles. Literal and bit-mask engines agree on all allocation counts and outcomes. Only 23+24 admits any relaxed disjoint placement at loss three. Thus the other three pairs require at least four combined row losses. There is no seam assumption; disjoint occupancy alone is necessary.

The exact arithmetic deficit solver uses cap four only when a four-loss constraint is supplied. Truncating a variable at four preserves feasibility because the coefficients are nonnegative integers and no demand exceeds four. The state key is an exact integer in base five with at most sixteen digits.

## Joint result

With all earlier mixed filters retained, a full joint replay changes **993,396 to 992,956** relaxed arithmetic profiles, **440 fewer**. Of these, **344** have retained weight at least 91. This count is not a count of playlists. The unrestricted range remains **5,901–5,905**.

## Replay

From the repository root with the pinned D/RX tables:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid7.txt
c++ -O3 -std=c++20 "$p/verify-defect17-priority-shortfall8.cpp" -o check-priority8
c++ -O3 -std=c++20 "$p/verify-defect17-high-hole-demand4.cpp" -o check-repairs4
node "$p/verify-defect17-priority-shortfall8-and-repairs.js" capD.txt capD_r.txt grid7.txt ./check-priority8 ./check-repairs4 replay8
```

Append `geometry-only` to skip the two full mixed arithmetic censuses. The witness checker uses Python 3.
