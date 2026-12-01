# A single shortfall-six chain cannot complete the eleven-link W102 lane

This is the nonborrowed, retained weight 102, value 35, open twelve-chain lane of the residual-17 model. Eleven weight-four links consume 66 units of weight, leaving 36 holes. The row total is 126 because the retained value is rows minus holes minus five times the link count. Define a chain's shortfall as five plus twice its holes minus its rows; the total is six. Each chain owns six times its rows minus its holes in distinct circular classes, so all twelve must jointly own all 720 classes.

Here exactly one chain has positive shortfall. Since the shortfall-zero chains have 0, 2 or 4 holes by the pinned cap, the exceptional chain has even holes. This leaves 2,648 normalized shortfall-six templates. The previously checked shortfall-zero catalogue has exactly three templates, one in each hole grade. The verifier enumerates genuine disjoint zero-only runs in two ways and matches their entire length/hole histogram to the prior [saturation verifier](verify-residual17-max-link-kernels.js).

## Exact complement, with no assumed position for the exceptional chain

Let (k) be the number of zero-only chains to the left of the marked chain. Take every (k=0,ldots,11), including both endpoints. When there are left chains, use the alphabet frame given by the final left exit. The marked entry then starts with the forced final three letters, and the verifier embeds its remaining four in all 24 orders. With an empty left side, fix the marked entry to the identity using global relabeling. Discard any marked embedding that shares a class with the left run.

For each of these disjoint pairs, the right run must have the remaining holes and own exactly the complement of their class masks. Its first three letters must agree with the marked exit. Pick a frame taking that ordered triple to 012. Each possible right run is normalized at its first entry, then indexed in that frame under all 24 relabelings fixing 012. These exhaust the remaining alphabet choices. The right side is empty only when the complement is empty. The literal mode compares sorted class sets; the bit mode uses exact bit masks. Six real and six altered masks check the boundary normalization and exact lookup in each mode.

Each mode tested **121,607,814** left/marked placements whose remaining hole totals were available on the right. Both kept **13,138** disjoint partial placements, and neither found one exact right complement. Thus the one-mark profile is impossible. This does not close the whole eleven-link lane: distributions of the six shortfall units among multiple chains are not covered. It does not change the known unrestricted length interval.

## Replay

From the repository root, using the pinned D and RX tables used by the [existing exact-shortfall verifier](verify-defect17-exact-shortfall.js):

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
node "$p/verify-residual17-w102-eleven-link-single-mark.js" grid.txt capD.txt 6 bits
node "$p/verify-residual17-w102-eleven-link-single-mark.js" grid.txt capD.txt 6 literal
```

The grid generator regenerates the chain templates in both ownership modes before checking the pinned grid hash. Both scans should print identical counts for all twelve splits. The replay can also take the optional half-open bounds on (k).
