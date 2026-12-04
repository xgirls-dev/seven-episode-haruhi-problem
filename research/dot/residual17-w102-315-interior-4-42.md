# First-interior (4,42): reachability exclusions and checkpoint

This is the (light holes, heavy holes) pair (4,42) in the [same first-interior cost-137 slice](residual17-w102-315-first-interior.md). The heavy chain is at position 1 (zero-based), with its mirror covered by reversal. This is a partial result, not an exclusion of the entire pair or a change to the overall 5,901–5,905 interval.

The geometry enumerates 35 arithmetic profiles, 2,048 normalized right exteriors, and 10,321,920 possible relative joins. Of these, 736,000 disjoint exterior placements survive, recorded as 23,000 occupied-mask and left-exit signatures. The literal and bit-incidence collectors agree, including multiplicities. Alphabet relabeling gives 5,750 orbits, each accounting for 128 placements. With both exact attachment seams enforced, 4,281 orbits (547,968 placements) lack a required class in the two-sided reachable intersection. The other 1,469 orbits survive **this** check.

## Replay the reachability exclusion

From the repository root:

```sh
set -e
root="$PWD/research/dot"
cd "$(mktemp -d)"
node "$root/residual17-w102-315-interior-6-40-collect.cjs" "$root/residual17-w102-nine-link-315-even-2-42-capD.txt" 4 42 15000000
node "$root/residual17-w102-315-interior-4-42-reach.cjs" pilot.json
sha256sum pilot.json reach.json
```

Expected SHA-256: `00c705e73f62e82a3c9fab67bbf9cf8101c84c37f02f9d1feef537a7bf151fc9` for geometry, `e3ac2a2e311e1dcd99ed6550003711c9c44c54058b6dd027e68816e1d435749b` for reachability. The collector checks the pinned cap and overlay inputs. These two steps do not use an optimizer.

## Separate phase-check checkpoint

Additional exact row-and-seam checks have ruled out 233 more orbits (29,824 placements), leaving 1,236 orbits (158,208 placements) open overall. This commit does not include the precomputed phase certificates, so those 233 exclusions are a separate checkpoint, not part of the replay above. Of the open orbits, 1,192 have not been tested by the phase check; 44 have resisted the basic relaxation. Conditioning the latter check on two forced rows and the next root ruled out five continuations in a tested subset, but none of those parent orbits yet.

All counts refer to the fixed first-interior family specified above.
