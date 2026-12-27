| C96 | v850 (m/s) | 0.007061 | 0.03499 | 0.202 | PASS |

- **Closest check:** v850 at C48, day 3: 0.007612 against 0.03341, 22.8 % of the limit ([score report:7](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L7)).
- **What sets the limit:** the storage-only term, in all 24 checks ([score report:51](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L51)).
- **Excluded columns:** none, at any grid or time ([score report:9](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L9)).

### Convergence orders

Each arm's own order over C24, C48 and C96 must be at least 0.5. The day-1 rms order decides ([score report:87](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L87)).

**Day 1** ([score report:91-105](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L91-L105))

| Arm | Field | rms | max | At least 0.5? |
|---|---|---:|---:|---|
| P64 | column weight | 2.105 | 1.925 | yes |
| P64 | T850 | 2.036 | 1.939 | yes |
| P64 | u850 | 2.048 | 1.620 | yes |
| P64 | v850 | 2.162 | 2.406 | yes |
| P64 | bottom cell | 2.049 | 1.932 | yes; recorded, not gating |
| P32 | column weight | 2.107 | 1.921 | yes |
| P32 | T850 | 2.034 | 1.939 | yes |
| P32 | u850 | 2.042 | 1.612 | yes |
| P32 | v850 | 2.153 | 2.403 | yes |
| P32 | bottom cell | 2.051 | 1.933 | yes; recorded, not gating |
| storage-only | column weight | 2.085 | 1.935 | yes |
| storage-only | T850 | 2.040 | 1.939 | yes |
| storage-only | u850 | 2.028 | 1.613 | yes |
| storage-only | v850 | 2.148 | 2.396 | yes |
| storage-only | bottom cell | 2.028 | 1.979 | yes; recorded, not gating |

**Day 3** ([score report:91-105](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L91-L105))

| Arm | Field | rms | max | At least 0.5? |
|---|---|---:|---:|---|
| P64 | column weight | 2.033 | 1.889 | yes |
| P64 | T850 | 2.154 | 2.102 | yes |
| P64 | u850 | 2.086 | 1.828 | yes |
| P64 | v850 | 2.138 | 1.937 | yes |
| P64 | bottom cell | 2.002 | 1.815 | yes; recorded, not gating |
| P32 | column weight | 2.049 | 1.915 | yes |
| P32 | T850 | 2.159 | 2.079 | yes |
| P32 | u850 | 2.077 | 1.689 | yes |
| P32 | v850 | 2.138 | 1.914 | yes |
| P32 | bottom cell | 2.013 | 1.886 | yes; recorded, not gating |
| storage-only | column weight | 2.042 | 1.957 | yes |
| storage-only | T850 | 2.159 | 2.076 | yes |
| storage-only | u850 | 2.070 | 1.628 | yes |
| storage-only | v850 | 2.132 | 1.920 | yes |
| storage-only | bottom cell | 2.007 | 1.889 | yes; recorded, not gating |

- **Lowest order that decides a verdict:** 2.028, storage-only u850. **Lowest of all 48 gating-field orders:** 1.612, P32 u850, day-1 maximum ([score report:8](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L8)).
