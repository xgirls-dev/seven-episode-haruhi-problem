# C131: An unmarked eight-join exclusion, first deficit 2, first loss 0, first corridors 1/2/5/7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 2 and first-chain loss 0, with first corridor in {1, 2, 5, 7}. Corridor indices are zero-based in the pinned enumerator, and later joins are unrestricted.

The complete scoped path census is empty: none of these first corridors extends to an open path with all eight joins, deficit 24 and loss nine. There is no path to complete with ordinary rings.

[C127](../C127-unmarked-eight-join-first-3/STATEMENT.md) and C119–C126 cover first deficits 3 through 12. [C128](../C128-unmarked-eight-join-first-2-loss-3-8/STATEMENT.md) covers first losses 3 through 8. [C129](../C129-unmarked-eight-join-first-2-loss-2/STATEMENT.md) covers first loss 2. [C130](../C130-unmarked-eight-join-first-2-loss-1/STATEMENT.md) covers first loss 1. At deficit 2 and loss 0, first corridors 0, 3, 4 and 6 remain outside this certificate, as do smaller starting deficits and other join counts. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
