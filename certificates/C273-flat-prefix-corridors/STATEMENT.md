# C273: Only corridors 0 and 6 can join a flat three-chain prefix

Consider a path whose visited rotation classes are all distinct. Its first A-chain has deficit zero and loss either zero or one. Its second and third A-chains both have deficit and loss zero, and the two joins are length-three corridors. **Each of these two corridors must be 0 or 6**, indexed as in the existing normalized corridor catalogue. This is a prefix obstruction; it does not assume ten joins, a total deficit, a ring budget, or a particular continuation.

At deficit zero, each strand has five O steps. Loss zero therefore gives the word `55555`, and loss one gives `5555`. The source enumerator at deficit cap zero and loss cap one independently checks that these are the only such words. They contribute 30 and 24 rotations respectively, counting the initial vertex. Starting at `1234567` is without loss of generality because a global permutation of the labels preserves all joins and equalities of rotation classes.

For each starting word, all eight first corridors and eight second corridors are tested. After the first join only corridors 0 and 6 reach the full prefix size (60 or 54). For each of those four first prefixes the distinct-class counts after the third chain, in second-corridor order 0–7, are:

| Starting word | First corridor | Counts |
| --- | ---: | --- |
| `55555` | 0 | 90, 60, 78, 78, 78, 78, 90, 60 |
| `55555` | 6 | 90, 60, 78, 78, 78, 78, 90, 60 |
| `5555` | 0 | 84, 54, 73, 72, 73, 72, 84, 54 |
| `5555` | 6 | 84, 54, 72, 73, 72, 73, 84, 54 |

The independent Python check builds the corridor targets from the overlap definition, applies the O and A moves directly and compares literal rotation classes. The JavaScript check uses the repository's existing path routine. Both compare the complete allowed set of corridor pairs and the displayed counts. A class already repeated within the prefix cannot be repaired by extending the path.

In the [C272](../C272-unmarked-ten-join-first-0-loss-1-corridor-0-flat-second-third-second-corridor-0/STATEMENT.md) scope this leaves only second corridor 6 after first corridor 0 with a flat second and third chain. It also cuts six of the eight second-corridor choices for the flat prefix starting with corridor 6 at first loss one, or either surviving first corridor at first loss zero. No unrestricted length bound changes.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh`. Requires Bash, Node.js, Python 3 and a C++20 compiler.
