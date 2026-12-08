# C308: A flat prefix has at most four chains

Consider a path with distinct seven-symbol rotation classes, whose initial A-chains have deficit and loss zero and whose joins between these chains are all length-three corridors. The chain bank at deficit and loss zero has the single chain word `55555`; each such chain visits 30 classes. By globally relabeling the initial permutation, start at `1234567`.

The two checks add the flat chain through every corridor to every surviving prefix. They verify the following numbers of admissible prefixes by number of chains:

| Flat chains | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Admissible prefixes | 1 | 2 | 4 | 8 | 0 |

A repeated class cannot be repaired by a continuation, so a class-injective path cannot start with five or more flat chains. For each fixed length from one through four, the admissible prefixes have the same full class set after renaming their full tail permutation to `1234567`. Thus just one prefix per length is needed when testing unrestricted continuations under label-invariant conditions, extending [C305](../C305-flat-start-corridor-symmetry/STATEMENT.md) to four flat chains.

The check also applies the next corridor without appending another chain. Normalize by the seven-symbol head on the far side of that corridor and compare the entire visited class set of the prefix, excluding the next head until the next chain is appended. For prefixes of one, two or three flat chains the corridor-equivalence classes are {0,6}, {1,7}, {2,5}, {3,4}. For a prefix of four flat chains the classes are {0,2,3,4,5,6} and {1,7}. Within a class the rename sends one next head and full previously visited set to the other, so all later overlaps, continuation budgets and ordinary-ring incidence are preserved. This works for any next chain word and neither assumes a total deficit nor a join count.

In the unmarked ten-join branch, when the first three chains are flat, only four third corridors need be tried for any fourth chain. If the fourth chain is flat as well, only one four-chain state remains up to relabeling, and the fifth chain is nonflat with only two corridor representatives. This is a reduction, not a new bound on the unrestricted problem.

Run `sha256sum -c SHA256SUMS && bash verify.sh` from this directory in a full checkout. Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`) are required.
