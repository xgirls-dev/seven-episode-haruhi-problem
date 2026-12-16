# Seven long joins at weight nine require deficit at least 47 at 5,901 plays

Let D count long joins and W = T3 + 2 T4 + 3 T5 + 4 T6 be their weighted count, with Tj denoting length-j joins. In an exact corridor decomposition of a shortest 5,901-play candidate with W = 9 and D = 7, **U ≥ 47**, where U is the corridor deficit. This rules out U = 43–46 in this family. It does not rule out the length 5,901, and the unrestricted range remains **5,901–5,905**.

## Remaining patterns and budgets

[C974](../C974-corridor-5901-u42/STATEMENT.md) gives U ≥ 42. [C984](../C984-5901-long-join-weight/STATEMENT.md) excludes U = 42 for W = 9 and D = 7 and derives the constraints C+q=48−U and S=0 in this join-weight family. Here C counts the ordinary exterior rings, q counts marked q seams, and S=0 implies no nonordinary exterior cycles or positive incidence rank. Therefore no repeated class slots may occur apart from the prescribed q endpoint mergers. All seven joins lie on the single open path. Its eight blocks are mutually class-disjoint.

The only possible join multisets are five T3 and two T4, or six T3 and one T5. Either spends ten excess units beyond the blocks. Hence the eight blocks have total deficit U, total excess U−40, and at most 48−U q seams. A B seam or a q seam is allowed in a block where the local resources permit it. On a q move only the shared endpoint class is merged. Every other newly counted slot must introduce a class absent from the entire path.

## Search and results

The [complete block generator](../corridor-blocks/STATEMENT.md) is run at excess caps three through six. Its banks contain 220, 851, 3,046 and 10,144 normalized spellings; 21 cap-six spellings exceed the q cap and are discarded. Relabeling permits the path to start at the identity state. A resource-only dynamic program retains each possible next spelling if the remaining blocks can attain the exact deficit and excess without exceeding the remaining q budget. It does not restrict geometries.

The first search deliberately permits every good-state endpoint matching the source suffix, including when intervening windows would make the join illegal: 24 targets of length three, 120 of length four, and 720 of length five. It precomputes each needed block's class mask in every phase and rejects mask intersections. For memory efficiency it only stores masks for spellings eligible as the first block of an exact resource tuple, plus controls. Any spelling usable at any position is eligible there by reordering the resource tuple, since the resource test ignores geometry. The second search walks each block literally, testing each new slot right away. It instead uses 8, 44 and 296 join targets, obtained by checking intervening windows and shorter overlaps. Both modes independently cross-check their endpoint generators against literal symbol enumeration. The larger search alone suffices for exclusion; the second is a tighter check, not an independent proof of the accounting.

At U=43 the exact block resource test already rules out every starting spelling. At U=44–46 both searches run to completion and find no path, even without checking how ordinary rings attach. The larger search admits 100, 178, and 1,254 normalized starting spellings at the respective deficits, in each join multiset. At U=46 it finds eight seven-block prefixes per multiset but none can extend to the required eight blocks. Both engines also reproduce the U=42 controls and a nonzero marked control whose literal q paths agree. See [counts.tsv](counts.tsv) for depth counts.

## Replay

Run `python3 certificates/C985-5901-seven-long-joins/verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. It checks sources, rebuilds banks at caps two through six, and runs both engines. Use `--smoke` to rebuild the banks but replay only the rows through U=44. The full replay can take several minutes. All published rows ran to completion; there is no node or time limit in the verifier. The U=47–48 cases and the other join-count families are outside this result.
