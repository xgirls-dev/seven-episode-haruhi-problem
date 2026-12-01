# What the fixed W102 proofs do and do not cover

These proofs concern a single open, nonborrowed ordinary kernel of retained weight 102 and value 35. They do not cover every mixed standard configuration or every possible seven-episode playlist.

Let (s) be its number of weight-four links. Then there are (s+1) chains, (H=102-6s) holes and (R=35+H+5s=137-s) rows. Their 720 owned circular classes satisfy (6R-H=720). Total chain shortfall is (5(s+1)+2H-R=72-6s). Each constituent has nonnegative shortfall, and an odd hole count needs shortfall at least two. Here the total hole count is even, so the number of odd-hole chains is even. The number of linked chains does not by itself determine feasibility.

| Weight-four links | Total shortfall | Arithmetic case types | Proof coverage in this fixed scope |
|---:|---:|---:|:---|
| 13 or more | negative | none | Impossible by nonnegative constituent shortfalls. |
| 12 | 0 | 1 | Closed by the [saturated-kernel verifier](verify-residual17-max-link-kernels.js). |
| 11 | 6 | 16 | [All 16 closed](residual17-w102-eleven-link-closed.md). |
| 10 | 12 | 211 | See the [continuously updated ten-link proof ledger](residual17-w102-ten-link-coverage-ledger.md). |
| 9 | 18 | 1,767 | [Single mark](residual17-w102-nine-link-single-mark.md), [two marks 1+17](residual17-w102-nine-link-two-mark-117.md), [odd two marks 2+16](residual17-w102-nine-link-two-mark-216odd.md), and [even two marks 2+16](residual17-w102-nine-link-two-mark-216even.md) are excluded (four of 1,767 types); the other types are not covered by those proofs. |
| 8 or fewer | at least 24 | not counted here | Not closed by these proofs. |

The arithmetic checker counts multisets of typed positive shortfalls, distinguishing odd-hole and even-hole chains, and pads the remaining chains with even zero-shortfall ones. These counts ignore shape and geometric constraints; they are not candidate playlists. The geometry replays are separate. The unrestricted length interval remains 5,901 to 5,905 plays.

```sh
node research/dot/verify-residual17-w102-link-scope-index.js
```
