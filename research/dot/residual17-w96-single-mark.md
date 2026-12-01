# A single shortfall-six chain cannot complete the W96 ten-link kernel

This excludes one exact sequence stratum of the [cost-137 standard-configuration search](u25-global-5902-coverage.md): a nonborrowed open sequence with retained weight 96, value 35, ten weight-four links, 36 holes and 121 rows. The sequence would own 690 distinct circular classes. No assumption about the complement is needed.

Cut at the ten links. If a chain has h holes and r rows, its local shortfall is d=5+2h−r. We consider exactly one chain with d=6 and ten chains with d=0. This spends the required total shortfall, 6. A zero-shortfall chain is necessarily even-hole, so the one marked chain also has even holes. Other shortfall patterns are not excluded here.

## Complete chain and seam enumeration

The pinned [single-chain cap table](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt) limits the candidate local shapes. A normalized chain starts at `0123456`. Each row advances inside the literal weight-two orbit and every new row is reached by an exact weight-three continuation. All circular classes must be distinct within the chain. Generating the complete catalogue both with and without interval cap pruning gives the same sequences: one saturated chain at each of h=0,2,4, and 2,648 shortfall-six chains at even h from 2 through 22.

Place the marked chain in each of the eleven positions. The first chain can be normalized by relabeling all symbols at once. At each seam, the first three symbols of the next chain are fixed by exact overlap, and the other four have all 24 possible orders. Whole-prefix occupancy then enforces distinct classes across all chains. The suffix check uses only remaining parity and the saturated hole totals 0,2,4; it never assumes a possible physical continuation.

One replay indexes pair-compatible relative seams and tests an exact 720-bit occupied mask. A second tries all 24 literal continuations and marks each occupied class independently. They agree at every depth and every mark position. They each exhaust 728,172 viable prefixes and reach no full eleven-chain sequence. There is no cap or truncated shard.

## Two neighboring exclusions by virtual padding

The same searches reach at most 8 chains **after** the mark has appeared. If a shorter real sequence already contains the one mark and has k chains and H holes, it appears as a prefix of the arithmetic search whenever `36−H` can be filled by `11−k` saturated chains. This requires only the arithmetic possibility of the remaining holes, not any physical seam to a suffix.

Therefore the same proof excludes k=9 with even H from 28 through 36, and k=10 with H=32,34,36. In particular, H=36 gives retained weight 84 at eight links and retained weight 90 at nine links, each with value 35. All three statements require the same single shortfall-six chain and otherwise saturated chains. They do not close any unrestricted numerical length.

```sh
node research/dot/verify-residual17-w96-single-mark.js capD.txt
```

The replay validates the pinned cap table and compares the exact depth vectors to the saved certificate.
