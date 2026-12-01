# A native verifier for normalized ordinary-chain catalogues

This is a reusable checker for normalized single-chain geometry. It does not change a row cap or exclude a new playlist length by itself.

Each row uses between one and six distinct circular classes in its fixed rotation order. At a row break try all six weight-three continuations. Every recursive step rejects repeated circular classes, imposes exact rows and holes, and uses the pinned zero-link row cap on the remaining suffix. The window mode also checks every contiguous interval ending at the latest row. The literal mode omits that extra cut; both modes are checked against the same independent catalogue.

For the populated types in the published shortfall-seven grid, both modes reproduce all **25,125** normalized chain histories, in the original order, across **118** row/holes pairs. The portable replay checks every row spelling, terminal frame, and completion marker. The optional bound on emitted normalized paths is a selection tool only; a query marked `BOUNDED` does not certify exhaustion. The replay uses zero (unbounded) and requires every query to be marked `COMPLETE`.

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid7.txt
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
node "$p/verify-defect17-ordinary-chain-native.js" capD.txt grid7.txt ./check-chains replay-chains
```
