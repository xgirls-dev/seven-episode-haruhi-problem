# Exclude two even ones and the odd shortfalls 2, 2, 3 at W93/W99

At 39 holes and retained value 35, an open nonborrowed retained sequence cannot have two even-hole chains of shortfall one, two odd-hole chains of shortfall two, and one odd-hole chain of shortfall three, with all other chains saturated. This covers only the W93 nine-link, 119-row and W99 ten-link, 124-row targets.

The [paired solver](residual17-w93-w99-o2-seven-ones.md) generates 79 templates and retains 43. The unsharded run covers all eight canonical first-resource tokens. Both occupancy modes agree: 811,672 union visits per mode, 278,545 and 811,672 flagged for W93 and W99, respectively, and no target leaves.

With the same pinned capD input, run `node research/dot/verify-residual17-w93-w99-e11-o223.js capD.txt`. Both outputs should match `result` in the [ledger](residual17-w93-w99-e11-o223.json).

## Three-odd-chain coverage

At both fixed targets the sum of chain shortfalls is 9, because `V = 5 + H - sum(d_i) = 35`. The pinned single-chain cap implies an odd-hole chain has shortfall at least 2. Since total holes are odd, the number of odd-hole chains is odd and can only be one or three. With exactly three, their positive shortfalls sorted must be one of 222, 223, 224, 225, 233, 234, or 333. For each, partition the remaining shortfall among positive even-hole shortfalls; all remaining chains are saturated. This gives exactly the ten profiles below, matching the regenerated parity and hole-sum inventory.

| Shortfall profile | Replay |
| --- | --- |
| `e1+e1+e1+o2+o2+o2` | [Notes](residual17-w93-w99-o222-e111.md) · [Ledger](residual17-w93-w99-o222-e111.json) |
| `e1+e1+o2+o2+o3` | [Notes](residual17-w93-w99-e11-o223.md) · [Ledger](residual17-w93-w99-e11-o223.json) |
| `e1+e2+o2+o2+o2` | [Notes](residual17-w93-w99-e12-o222.md) · [Ledger](residual17-w93-w99-e12-o222.json) |
| `e1+o2+o2+o4` | [Notes](residual17-w93-w99-e1-o224.md) · [Ledger](residual17-w93-w99-e1-o224.json) |
| `e1+o2+o3+o3` | [Notes](residual17-w93-w99-e1-o233.md) · [Ledger](residual17-w93-w99-e1-o233.json) |
| `e2+o2+o2+o3` | [Notes](residual17-w93-w99-e2-o223.md) · [Ledger](residual17-w93-w99-e2-o223.json) |
| `e3+o2+o2+o2` | [Notes](residual17-w93-w99-e3-o222.md) · [Ledger](residual17-w93-w99-e3-o222.json) |
| `o2+o2+o5` | [Notes](residual17-w93-w99-o225.md) · [Ledger](residual17-w93-w99-o225.json) |
| `o2+o3+o4` | [Notes](residual17-w93-w99-o234.md) · [Ledger](residual17-w93-w99-o234.json) |
| `o3+o3+o3` | [Notes](residual17-w93-w99-o333.md) · [Ledger](residual17-w93-w99-o333.json) |

All ten three-odd-chain profiles are excluded. The running tally is 14 of 55 fixed profiles, so 41 one-odd profiles remain. This classification does not cover borrowed configurations or other weights and does not improve the overall 5,901–5,905 interval.
