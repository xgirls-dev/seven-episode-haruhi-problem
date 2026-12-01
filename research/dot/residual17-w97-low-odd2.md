# Two more low one-odd quotas at W91 and W97

This closes `o2+e2+e1+e1+e1` and `o2+e2+e2+e1` among the fixed nonborrowed open value-35 sequences with 37 holes. The long target W97 has eleven chains and ten weight-four links; W91 has ten chains and nine links.

A removable five-block row would give a sequence in the corresponding [impossible W90/W96 target](residual17-w90-w96-complete.md). None of these chain types can have just one row. Thus no five-block row is allowed, and in either quota the exact local catalogue shrinks from 65 to 59 normalized literal chains. The two catalogue builds agree before filtering. The [marked-resource reversal and suffix](residual17-w96-even-four-balanced.md) checks retain every needed orientation and arithmetically admissible continuation.

| Typed quota | Visited states per mode | Deepest prefix after all marks |
| --- | ---: | ---: |
| o2+e2+e1+e1+e1 | 7,526,783 | 9 |
| o2+e2+e2+e1 | 4,019,003 | 9 |

In each case the relative-link bit and all-24 literal modes agree at every depth. Neither reaches a complete W97 candidate or a cap. Neither reaches a depth-ten prefix with all marks. Therefore the same W91 quota is empty by arithmetic padding with a saturated zero-hole chain. The no-five condition holds separately for W91, and no W97-only endpoint rule or geometric suffix cap is used in this transfer.

These are six of 21 typed quotas in each fixed lane, not an exclusion of other hole, weight or value shapes. The unrestricted 5,901–5,905 range remains unchanged.

```sh
node research/dot/verify-residual17-w97-low-odd2.js capD.txt
```

An optional final index selects a quota (0 or 1). The wrapper validates the capD blob and checks all exact counters in both modes.
