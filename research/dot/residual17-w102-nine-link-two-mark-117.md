# The 1 + 17 profile in the fixed nine-link branch is impossible

This covers a second type of the [fixed nine-link kernel](residual17-w102-nine-link-single-mark.md): retained weight 102, value 35, ten chains with 48 holes and 128 rows. Thus the shortfalls (5+2h-r) sum to 18 and the disjoint circular-class count is all 720. Here the two positive shortfalls are 1 and 17. The shortfall-one chain must have even holes by the pinned cap, as do all eight shortfall-zero chains. Therefore the shortfall-17 chain has even holes as well.

Defer the shortfall-17 chain and take all ten positions. Use the three zero-shortfall templates and 15 normalized shortfall-one templates for the exterior runs. Both input generators enumerate actual class-disjoint runs with zero or one shortfall-one chain, retaining the full ordered hole and shortfall histories. At joining time the two outer runs must together use exactly one such chain. Every contiguous subrun must respect the pinned row caps.

## Boundary quotient

A left role is recorded in its exit frame. Its occupancy mask only matters up to relabelings fixing the final three symbols, since those are the symbols shared with the deferred chain. A right role is normalized at its first entry and only the first three symbols are seen from the deferred chain. Relabeling the other four symbols leaves that boundary fixed. For each side retain a representative for each exact ordered hole/shortfall history and each orbit of its mask under these 24 relabelings.

This preserves feasibility. For a replacement left role, a global relabeling aligns the original occupied mask to the representative while keeping the shared ordered triple in the corresponding exit frame. Apply that relabeling to everything after it. For a replacement right role, transform the representative to the required mask and first triple, which leaves the already placed left and marked chains unchanged. In both cases the exterior is still disjoint, and all cap tests involving a prefix or suffix get the same arithmetic inputs. Empty exterior runs are included; when the left is empty the deferred entry is fixed to the identity by global relabeling.

The literal and bit input modes agree on every raw role byte and on all ten quotient files. The quotient reduces 48,875,994,744 raw arithmetic-compatible relative-label and right-empty tests to **3,108,672,898**. Both occupancy modes check all those tests, leaving **7,303,640** disjoint exterior alignments. The exact remaining-mask DFS checks all allowed weight-two sequences, all weight-three continuations, the marked hole and row budgets, and the final shared triple if the right run is present. No allowed mark fills the complement. The independently checked raw endpoint cases are also negative.

This does not rule out other partitions of the 18 units of shortfall in this branch, or change the unrestricted length range.

## Replay

From the repository root using the pinned D/RX inputs from the exact-shortfall proof:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
node "$p/verify-residual17-w102-nine-link-two-mark-117-roles.js" grid.txt capD.txt capD_r.txt raw-bits bits
node "$p/verify-residual17-w102-nine-link-two-mark-117-roles.js" grid.txt capD.txt capD_r.txt raw-literal literal
c++ -O3 -std=c++20 "$p/verify-residual17-w102-nine-link-two-mark-117.cpp" -o check-117
node "$p/verify-residual17-w102-nine-link-two-mark-117.js" raw-bits raw-literal ./check-117 reduced
```

The runner regenerates quotient files in both modes and verifies their hashes before checking all positions. Append a position from 0 to 9 for one split; distinct splits can be replayed concurrently because their output filenames are separate.
