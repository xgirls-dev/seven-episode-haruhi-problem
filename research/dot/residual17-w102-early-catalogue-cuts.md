# Apply the endpoint and reversal conditions before catalogue signatures

This is an exact reordering of two necessary tests in the fixed W102, ten-link, ordinary kernel join. It is not an exclusion of a new profile or an unrestricted length bound.

## End intervals

The complete kernel has eleven chains, 42 holes and 12 units of chain shortfall. An interval of (k) chains with (h) holes and shortfall (d) must have (5k+2h-d) rows and obey the pinned row cap (C[k,h]). If an outside prefix of length (j) consumes resources ((h_p,d_p)), the entire remainder has (k=11-j) and resources ((42-h_p,12-d_p)), regardless of its internal order or geometry. The same holds after removing a known suffix from the other end. Check all such outside cuts on each role independently. For a right role, the removed resources come from **suffixes**, computed by subtracting its earlier cumulative counts from its final counts.

The original final matcher already checks these intervals: the interval includes the deferred chain, all of the opposite role and the appropriate remaining part of the current role. The early check merely moves this subset of final conditions before geometry and the orbit-signature index. It cannot remove a valid completion.

## Midpoint reversal

At split five, the original reversal rule starts by comparing the total shortfalls on the two five-chain exterior roles. It requires (d_Lle d_R). The sum of these shortfalls is fixed to (D_{
m out}=12-	ext{gap}). This gives independent tests (2d_Lle D_{
m out}) and (2d_Rge D_{
m out}). Keep both equality cases; the original full tie-breaker still runs. The early rule only runs when the original midpoint rule is active. It is not used on unequal splits.

These checks are optional and do not affect the pinned baseline replay. The baseline also continues to check all interval, typed quota, reversal and exact footprint conditions after finding an orbit-signature hit. Role files and partition searches are not changed.

## Checks on published inputs

Both paths use byte-checked role and catalogue files from the existing certificates. The number of final completions is zero in each listed control. “Represented placements” counts catalogue placements before intersecting occupancy, not processor instructions.

| Profile | Split | Left roles kept / before | Right roles kept / before | Represented placements before | After |
| --- | ---: | ---: | ---: | ---: | ---: |
| odd 3+5, even 3+1 | 1 | 151 / 151 | 74,055 / 210,590 | 1,707,504 | 1,702,992 |
| odd 3+5, even 3+1 | 2 | 12,019 / 12,047 | 486,810 / 1,115,374 | 116,751,744 | 116,608,992 |
| odd 3+5, even 3+1 | 5 | 12,640 / 1,853,802 | 1,810,972 / 1,853,802 | 9,150,062,904 | 164,175,960 |
| odd 3+5, even 2+2 | 5 | 8,787 / 1,312,190 | 1,291,141 / 1,312,190 | 5,984,399,880 | 124,817,808 |

On a single x86 host, the portable scalar split-five runs went from 44.59 to 6.89 seconds (-116), and from 33.45 to 6.03 seconds (-117), including input load. These timings are observations for these two inputs. Isolating the conditions on -116 shows that the midpoint check gives nearly all the split-five improvement. The endpoint check alone retains 9,137,763,192 represented placements, and the midpoint check alone retains 164,175,960, the same as the combined mode. On splits one and two there is no midpoint check, but the endpoint condition substantially shrinks the right-side signature index.

## Replay

Regenerate the inputs using the [odd 3+5, even 3+1 certificate](residual17-w102-ten-link-two-odd-35-even31.md) and the [odd 3+5, even 2+2 certificate](residual17-w102-ten-link-two-odd-35-even22.md). Use the uncompressed role directories produced by those instructions.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-join.cpp" -o /tmp/check-early-w102
node "$p/verify-residual17-w102-early-catalogue-cuts.js" \
  "$p/two-odd-35-even31-catalogue-certificate.json" roles-116 chains.txt /tmp/check-early-w102
node "$p/verify-residual17-w102-early-catalogue-cuts.js" \
  "$p/two-odd-35-even22-catalogue-certificate.json" roles-117 chains.txt /tmp/check-early-w102
```

Without the optional environment variables, the compiled engine uses the existing method. The control wrapper runs without the early checks first, asserts the original counters, then enables both only for the early-check replay.
