# A 5,901-play candidate needs corridor deficit at least 42

**Claim.** In the exact corridor decomposition of a shortest seven-symbol
superpermutation of length at most 5,901, the corridor deficit is $U\ge42$.
The unrestricted range remains **5,901–5,905**. This certificate excludes
one deficit at 5,901, not the length itself.

The [previous certificate](../C973-corridor-5901-u41/STATEMENT.md) and the
existing 5,901 lower bound reduce the new case to $R=855,U=41,E=11$.
The capacity identity is
$U+C+q+7S+6T_3+12T_4+18T_5+24T_6=102$.

## Long joins and exceptional components

Each path join above length three costs five excess per additional
unit. Opening a cycle at a join of length four costs at least eleven;
at length five or above it costs at least sixteen. A length-six path
join does not fit. A length-five path join or two length-four path
joins leave at most one excess unit. Blocks of excess zero or one
have even deficit, and ordinary rings and rotors contribute zero
deficit, so neither branch can give odd $U$. A length-four cycle
join leaves only excess-zero blocks and is likewise incompatible
with odd $U$.

With one length-four path join, coexistence with an exceptional cycle
or extra incidence rank consumes the entire excess. Rank itself
contributes no deficit. Every cost-six exceptional cycle has even
deficit: the O/q cycle has zero; the A/B cycles opened at block cost
five have deficit eight; and a T3 opening is a sum of excess-zero
blocks. This mixed case cannot give odd $U$ either.
The remaining length-four path branch has mutually disjoint blocks and
uses the bank through excess six. Reserving the surcharge leaves at
most ten blocks. The score $4(d-e)-13$ has positive total. The checker
finds no budget path across 10,144 bank entries.

When all long joins have length three, at most one exceptional cycle
or one extra rank unit can fit. The rank-only search reserves seven
capacity and six excess units, allows at most one cross-block repeat,
and uses the bank through excess five. It finds no budget path.
For the cycle-only branch, represent an opened cycle by its deficit
$d$, excess above six $e_c$, class count $|Z|$ and charge
$h=(|Z|-11d+6e_c)/5$. The complementary open path has deficit $41-d$,
excess budget $5-e_c$, and reserves $h$ and $|Z|$ in the capacity and
coverage tests. The O/q and A/B profiles yield no paths. The T3 cycle
census and complementary path search yield 330 profiles, 60 budget
paths and 50 profile-local normalized masks. None of the 238,560
relabeled pair checks clears the necessary coverage test.

## Mutually disjoint open-path blocks

The disjoint case allows ordinary rings and rotors outside the open
path. Within-block repeats are charged, not prohibited. The
[scalar relaxation and last-minimum anchor rule](../C973-corridor-5901-u41/STATEMENT.md)
apply with score $4(d-e)-10$. If a block cannot appear in an exact
scalar combination at $(U,E)=(41,11)$, omit it from the trie but
preserve its raw bank index. The relaxation charges $6+q+7r$ per
block, refunds six for the first block, and charges seven per unused
excess unit for a rotor. It ignores geometry and therefore cannot
rule out a feasible exact completion. Trie metadata skips a subtree
only if every leaf exceeds the available deficit or excess.

The cap-eleven bank contains 3,641,065 entries. The recorded sweep
covers 1,230 disjoint bulk intervals and thirteen single anchors
checked separately. For a split anchor, eight pieces classify paths
by their first right bridge; paths turning immediately are divided
by their first left bridge or by having no left bridge. These are
disjoint and exhaustive. The sweep found two budget paths (both at
anchor 2,169,840 with no rotors); both failed the necessary exterior
coverage condition. No mask survives.

## Replay

From an LF checkout with GNU-compatible C++20 and Python 3, run
`python -B certificates/C974-corridor-5901-u42/verify.py`.
Use `--smoke` for the bank, path and small-interval controls.
The complete run is computer-assisted and can take hours.
