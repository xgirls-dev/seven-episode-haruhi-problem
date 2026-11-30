# Stronger sequence caps from virtual padding and fixed link cuts

Scope: arithmetic screening at cost 137 in [Halfar's standard configuration model](u25-global-5902-coverage.md). This strengthens caps on individual sequences and reduces the number of relaxed positive-item profiles. It neither certifies the remaining geometries nor proves a higher unrestricted playlist-length bound.

## Two valid cap operations

**Virtual padding with holes.** The [zero-hole padding argument](residual17-prefix-padding.md) applies to any local hole/row shape that has a nonempty exact catalogue for the target replay. For a proposed prefix with `n` link-free chains, `h` holes and value `v`, and a target with `N` chains, `H` holes and `R` rows, the virtual suffix needs

- `N-n` chains;
- `H-h` holes;
- `R-(h+5(n-1)+v)` rows.

It has to meet these sums only arithmetically; it need not have a physical join. If it does, the real prefix would be visited by some applicable target replay. The verifier uses the exact empty depths from the [98/99](residual17-near-max-kernel.md), [100](residual17-w100-quota.md), and [101](residual17-w101-odd-shards.md) searches, plus the full prefix-hole histogram of the [saturated-chain replay](residual17-max-link-kernels.md). It generates the literal shape lists again and compares two independent arithmetic checks of padding feasibility. Starting at each previous cap it lowers it only while the current top value is excluded. This tightens 67 cells of the starting table.

**Cut at a specified link.** In a sequence with `s` links and `h` holes, choose the link after the first `i` links, where `0 <= i < s`. Removing that link leaves sequences with `i` and `s-1-i` links. If their row caps are `B`, their rows sum to at most:

```text
max_x (B[i,x] + B[s-1-i,h-x]), for 0 <= x <= h
```

This holds for each fixed choice of `i`, so take the minimum over link positions. Both smaller-link bounds have already been processed when sweeping in increasing `s`. Computing all cuts or only one of each reflected pair gives identical caps. The combination of padding and link cuts tightens 205 cells; it does not overwrite the pinned source.

## Replayed arithmetic census

Apply the tightened caps to the [existing RX screen](defect17-complement-screen.md), leaving the other inherited tests unchanged:

| Cap layer | Tightened cells | Surviving profiles | Removed vs baseline | Removed at retained weight 91 or more |
|---|---:|---:|---:|---:|
| Pinned baseline with RX | 0 | 1,113,067 | 0 | 0 |
| Padding only | 67 | 1,111,138 | 1,929 | 1,764 |
| Fixed cuts only | 95 | 1,109,405 | 3,662 | 3,276 |
| Padding and fixed cuts | 205 | 1,108,886 | 4,181 | 3,741 |

The combined survivor counts at retained excess 0 through 3 are `[322794, 515478, 246291, 24323]`. The [machine-readable overlay](defect17-sequence-cap-overlay.json) records the exact cap cells and replay counts. All counts refer to arithmetic profiles, not complete playlists or confirmed realizable retained pieces.

## One use in the remaining weight-102 search

For the eleven-link, weight-102, value-35 target, removing a first or last chain with holes `h` and shortfall `d` leaves a real ten-link sequence with holes `36-h` and value `35-h+d`. Either endpoint must pass the ten-link cap on that remaining sequence. Only 20 of the 73 local shapes can be endpoints under this test, though the others can occur inside. It reduces the ordered arithmetic shape lists from 16,856,500,002 to 14,957,278,920; that is not a measured runtime gain. This endpoint test applies only when checking full sequences, not when inferring empty prefix levels from a filtered run.

```sh
node research/dot/verify-defect17-sequence-cap-overlay.js capD.txt capD_r.txt
```

Use the [pinned D](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt) and [pinned RX](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD_r.txt) tables; both digests are checked. The verifier regenerates the padding lists and saturated histogram, applies the cap operations, and runs all four censuses. Rerunning the referenced geometry searches separately verifies the empty-depth inputs.
