# C1214: Resource-only exclusions in seven low minimum-rank U56 bands

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join S=0 six-block ordinary path family, U=56, E=16 and Q=4, consider a minimum profile rank in one of seven disjoint bands A: [1,1], [2,5], [6,9], [10,12], [13,16], [17,27], [28,29]. The completed pinned bank contains 994 actual profile ranks. For each A band the independent resource enumeration rules out six A-only blocks, so if a path exists there must be a minimum rank b outside A, above its upper rank. Every block then has rank in A or at least b, at least one of each A and b occurs, and exact resources are d=56, e=16, q at most 4.

The first exact recurrence chooses one A block and one b block, then permits arbitrary multiplicities of the remaining A or >=b profiles in four slots, testing exact d/e/q sums. The independent second recurrence explicitly chooses the positive multiplicities of A and b and the exact sum of all A blocks, then consults a separately constructed descending threshold table for the remaining blocks, whose ranks must be strictly greater than b. Each recurrence only uses resource profiles, deliberately ignoring geometry and long-join constraints. Both agree for every mode.

| Minimum-rank band A | Required outside ranks tested | Resource-impossible | Resource-feasible |
| --- | ---: | ---: | ---: |
| 1 | 993 | 872 | 121 |
| 2–5 | 989 | 915 | 74 |
| 6–9 | 985 | 645 | 340 |
| 10–12 | 982 | 940 | 42 |
| 13–16 | 978 | 929 | 49 |
| 17–27 | 967 | 898 | 69 |
| 28–29 | 965 | 934 | 31 |
| Total | 6,859 | 6,133 | 726 |

The table contains every required-rank mode in the seven bands, with no duplicate mode. The 6,133 resource-impossible modes cannot occur in a path of the stated family. Feasible modes may still be impossible geometrically, so they require other checks. These are necessary resource-mode exclusions, not 6,133 ordinary anchor hypotheses; the canonical 1,548-case U56 path frontier is unchanged by this certificate. No original family or unrestricted length is excluded.

The verifier pins the bank, independently counts its actual profile multiplicities and recomputes both recurrences, comparing the complete ordered table byte for byte.
