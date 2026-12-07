# C167: An unmarked eight-join exclusion, first four chains at deficit and loss 0, fifth deficit 4–7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. Each of the first four chains has deficit and loss 0. The fifth deficit is from 4 through 7, and the first corridor is 0 or 6, numbered from zero in the pinned enumerator. All other joins are unrestricted.

The complete census using first corridor 0 yields no normalized path with eight joins under these conditions. The checked swap of symbols 5 and 6 exchanges the first-corridor target permutations, preserves the initial set of classes and ordinary-ring catalogue, and preserves each later chain's deficit and loss. The exclusion therefore transfers to first corridor 6.

[C165](../C165-unmarked-eight-join-corridors-06-three-flat-fourth-0-loss-1/STATEMENT.md) and the preceding certificates exclude all other first-four-chain possibilities in this family. [C166](../C166-unmarked-eight-join-corridors-06-four-flat-fifth-8-24/STATEMENT.md) covers fifth deficits 8 through 24. Fifth deficits 0–3 with this prefix, and other join counts, remain outside scope. The unrestricted lower bound is unchanged.

The census uses a single shard, for which the modulo-one split guard rejects nothing. To replay from a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
