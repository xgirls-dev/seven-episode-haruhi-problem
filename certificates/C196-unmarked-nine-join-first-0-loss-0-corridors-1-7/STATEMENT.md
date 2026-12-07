# C196: An unmarked nine-join exclusion, first deficit 0, loss 0 and corridors 1 and 7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 0 with first-chain loss 0 and normalized first-corridor indices 1 and 7 (zero-based indices in the pinned enumerator). The corridor filter applies only to the first join.

The complete scoped enumeration finds no path. All four workers report one root call and zero traversed corridors, so neither first-corridor choice extends the unique zero-deficit, zero-loss starting shape. The independent bitset check confirms the empty mask and support outputs.

[C194](../C194-unmarked-nine-join-first-0-loss-0-corridors-2-3/STATEMENT.md) and [C195](../C195-unmarked-nine-join-first-0-loss-0-corridors-4-5/STATEMENT.md) cover corridors 2–5. At first deficit 0 and loss 0, first corridors 0 and 6 remain open. Other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
