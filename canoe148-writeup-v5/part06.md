| energy rms | 1.2558e-03 | 1.1932e-03 | miss |

The cause is not known. Two hypotheses, both untested: FP32 rounding that differs by GPU architecture, and differences between the two builds ([score report:153](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L153)).

**Other cross-card comparisons.** The record lists the C24 and C48 comparisons at days 1 and 3 as pending, and says the write-up is not final without them ([score report:154](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L154)). Cheng later ruled in Slack 1798383675.929579 (CANOE-148 comment 10969) that the GTX 1080 Ti comparisons are no longer required for this write-up. I have seen no result for them and give none here.

### Gap to stock, day 1, not gating

P64 minus stock in column weight, max / rms: 41.25 / 10.27 Pa at C24, 41.39 / 10.27 Pa at C48 and 41.39 / 10.27 Pa at C96 ([score report:111](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L111)). **The gap does not shrink with horizontal resolution** ([score report:117](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L117)). The stock records come from other cards, and the C96 stock record ends 1.25 s earlier than the new run ([score report:118-119](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L118-L119)).

## 3. Wall-cell bound (CANOE-248)

### What is bounded, and why it is not a fix

With the key on, the bottom cell starts with a larger radial-momentum error than with the key off. #439 measured it at t = 0, at C24 in FP64 ([#439](https://github.com/chengcli/snapy/pull/439), "Bottom-cell t = 0 radial tendency rms"):

| Levels | Key on (N/m³) | Key off (N/m³) | Ratio |
|---|---:|---:|---:|
| 13 | 2.8797e-2 | 4.3228e-3 | 6.66 |
| 26 | 2.9236e-3 | 1.3540e-3 | 2.16 |
| 52 | 1.6470e-3 | 9.3690e-5 | 17.58 |

- **The cause is still in the code.** It is a local flux/source error in the wall cell. The face-pressure difference across that cell does not converge with layer depth: 3.5e-3 to 3.3e-3 N/m³ from 26 to 52 levels. None of the wall-face variants tried removes it ([design note:3094-3099](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/docs/derivations/perturbation-form.md?plain=1#L3094-L3099)).
- **The key-on error falls with more levels, while its ratio to key-off grows.** CANOE-248 says: "the key-on error falls more slowly than stock, so the gap to stock widens with resolution." The ratios are 2.16, 17.58 and 67.53 at 26, 52 and 104 levels. The key-off error at 104 levels is 1.1919e-5 N/m³. The rerun gives the same key-off value and ratios. The printed 104-level values divide to 67.535, so its last digit depends on rounding.
