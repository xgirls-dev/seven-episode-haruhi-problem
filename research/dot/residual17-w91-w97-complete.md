# Complete W91 and W97 value-35 coverage

The fixed nonborrowed open kernels with 37 holes and retained value 35 are empty at both retained weights. W91 has nine weight-four links, ten chains, and 117 rows; W97 has ten weight-four links, eleven chains, and 122 rows. These are sequence exclusions; no assumption about the attachments is necessary.

For a chain with h holes and r rows, its shortfall is d=5+2h−r. The sum at either target is seven. A hole-odd chain has d≥2 by the single-chain cap; an even-hole chain with d=0 is saturated. Since 37 is odd, an odd number of the chains must have odd holes. Thus one or three chains are odd, and the list below exhausts the typed partitions of seven. In the table `o` and `e` denote hole parity, not shortfall parity. Unlisted chains are saturated.

| Quota | Report | Verifier |
| --- | --- | --- |
| `o7` | [single-mark](residual17-w97-single-mark.md) | [replay](verify-residual17-w97-single-mark.js) |
| `o2^3+e1` | [three-odd](residual17-w97-three-odd.md) | [replay](verify-residual17-w97-three-odd.js) |
| `o2^2+o3` | [three-odd](residual17-w97-three-odd.md) | [replay](verify-residual17-w97-three-odd.js) |
| `o2+e1^5` | [o211111](residual17-w97-o211111.md) | [replay](verify-residual17-w97-one-odd.js) |
| `o2+e2+e1^3` | [low-odd2](residual17-w97-low-odd2.md) | [replay](verify-residual17-w97-low-odd2.js) |
| `o2+e2^2+e1` | [low-odd2](residual17-w97-low-odd2.md) | [replay](verify-residual17-w97-low-odd2.js) |
| `o2+e3+e1^2` | [o2311](residual17-w97-o2311.md) | [replay](verify-residual17-w97-suffix-dual.js) |
| `o2+e3+e2` | [o232](residual17-w97-o232.md) | [replay](verify-residual17-w97-o232.js) |
| `o2+e4+e1` | [o241](residual17-w97-o241.md) | [replay](verify-residual17-w97-o241.js) |
| `o2+e5` | [o25](residual17-w97-o25.md) | [replay](verify-residual17-w97-o25.js) |
| `o3+e1^4` | [o31111](residual17-w97-o31111.md) | [replay](verify-residual17-w97-o31111.js) |
| `o3+e2+e1^2` | [o3211](residual17-w97-o3211.md) | [replay](verify-residual17-w97-o3211.js) |
| `o3+e2^2` | [o322](residual17-w97-o322.md) | [replay](verify-residual17-w97-o322.js) |
| `o3+e3+e1` | [o331](residual17-w97-o331.md) | [replay](verify-residual17-w97-o331.js) |
| `o3+e4` | [o34](residual17-w97-o34.md) | [replay](verify-residual17-w97-o34.js) |
| `o4+e1^3` | [o4111](residual17-w97-o4111.md) | [replay](verify-residual17-w97-o4111.js) |
| `o4+e2+e1` | [o421](residual17-w97-o421.md) | [replay](verify-residual17-w97-o421.js) |
| `o4+e3` | [o43](residual17-w97-o43.md) | [replay](verify-residual17-w97-o43.js) |
| `o5+e1^2` | [o511](residual17-w97-o511.md) | [replay](verify-residual17-w97-o511.js) |
| `o5+e2` | [o52](residual17-w97-o52.md) | [replay](verify-residual17-w97-o52.js) |
| `o6+e1` | [o61](residual17-w97-o61.md) | [replay](verify-residual17-w97-o61.js) |

Each result is negative in both occupancy modes. Entries using arithmetic padding justify it explicitly in their individual reports. In those entries, any shorter candidate would have a depth-ten prefix with all marks and an arithmetically admissible remaining hole sum. This does not assume a physical continuation. Other entries run the two targets separately in the same traversal.

## Stronger conclusion at W97

The terminal-row descent in [the W96 proof](residual17-w96-value-descent.md) now applies. At W97, if a multirow endpoint has x=1 through 5 holes in its outer row, deleting that row keeps the ten links and leaves H=37−x and V'=V−1+x. At V≥35 these new values are at least 35, 36, 37, 38 and 39 respectively, exceeding the corresponding caps 34, 34, 34, 32 and 32. The first cap is the proved W96 bound; the others are the pinned table and overlay. Therefore every outer row of a multirow endpoint is full.

At V≥36 the total shortfall is 42−V≤6. A single-row chain costs at least four shortfall, so the two endpoint chains cannot both be single rows. Deleting the full outer row at a multirow endpoint decreases V by one with H and link count unchanged. Repetition reaches the excluded V35 case. Hence the W97 ten-link value cap is **34**. The W91 statement is **only** the exclusion at V35; the same descent does not follow for the nine-link parameters.

The unrestricted Haruhi bounds remain **5,901 to 5,905** plays.

```sh
node research/dot/verify-residual17-w91-w97-coverage.js capD.txt
```

This command checks the arithmetic coverage, the stored exhaustion certificates and the descent inequalities. Each linked replay independently recomputes its own search.
