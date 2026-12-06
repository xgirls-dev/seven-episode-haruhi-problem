# C144: An unmarked eight-join exclusion, first deficit and loss 0, first corridors 1 and 7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. The first-chain deficit and loss are both 0. This certificate covers only first corridors 1 and 7, numbered from zero in the pinned enumerator. Later joins are unrestricted.

The scoped enumeration is empty: neither first corridor can yield a normalized path with eight joins under these assumptions. No relabelling argument is needed for these two exclusions.

[C143](../C143-unmarked-eight-join-first-0-loss-1/STATEMENT.md) and the preceding certificates eliminate the other first shapes in this eight-join family. At the zero-deficit, zero-loss start, first corridors 0, 2, 3, 4, 5 and 6 remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
