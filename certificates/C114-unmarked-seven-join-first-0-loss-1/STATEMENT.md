# C114: An unmarked seven-join exclusion, first deficit 0, first loss 1

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, eight A-chains and exactly seven length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit zero and first-chain loss 1. The pinned chain bank has exactly one deficit-zero shape at each of losses 0 through 4.

The complete scoped path census gives 73,369 distinct normalized masks, each with 450 classes. A completion would require 54 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that every mask fails ordinary-ring coverage.

[C112](../C112-unmarked-seven-join-first-1/STATEMENT.md) and C107–C111 cover canonical first deficits 1 through 12. [C113](../C113-unmarked-seven-join-first-0-loss-2-4/STATEMENT.md) covers first deficit zero with first losses 2 through 4. First deficit zero with first loss 0 and other join counts are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
