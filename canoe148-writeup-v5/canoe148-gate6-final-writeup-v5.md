# Gate 6: final write-up (CANOE-148), version 5

Zoey, 2026-12-27. Complete, for Sihe's check. It replaces version 4 (SHA-256 `67eba58f17f9da13f65a676352031b9450bd927b827e0c9c9625c88fe85e3201`).

**Changed since version 4**

- **Rerun result (sections 1, 3, 7):** all three bottom-cell errors are reproduced, on CPU and CUDA. The 104-level error is no longer single-source.
- **Ceilings (section 3):** the circularity note now covers all three.
- **Ruled wording (sections 3 and 6):** quoted from Jira as Cheng's agent read it. I have not opened Jira myself.
- **Check table (section 9):** rows 25, 26, 29, 30, 32 to 37, 39, 41, 42 and 44 changed; rows 45 to 49 new.
- **Not changed:** all scores, measured day-1 values, errors, ceilings and limits, the eight CANOE-248 rows, and sections 4, 5 and 8. Section 2 changes only in one Slack number.

## 1. Result

- **Gate 6 passed.** The score record says: "All 24 FP32 checks are within their limits, and all 12 convergence orders are at least 0.5. The scorer lists no miss and flags no case for Cheng." ([score report:3](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L3))
- **One earlier miss stands beside the score.** In the C48 check between two cards, up to step 240, P32 missed 4 of 10 checks. It is not one of the 24 scored checks, and its limits do not change ([score report:138](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L138)).
- **The day-1 runs are within the ruled limits.** At 26 and 52 levels, all four P64-to-stock ratios are inside the CANOE-248 limits. Both stock runs equal the #439 record at every recorded digit.
- **The wall-cell error is bounded, not fixed.** Cheng accepted the bound as CANOE-248 (Slack 1798382993.296879). The key-on bottom-cell error is 2.9236e-3, 1.6470e-3 and 8.0495e-4 N/m³ at 26, 52 and 104 levels, so it does not grow from 52 to 104. An independent rerun gives the same three values on CPU and CUDA. It uses the same method, so it checks the numbers and not the method.
- **Passing the ceilings is not evidence.** All three were set as the measured values plus 5 % (section 3).
- **Decided: the bottom-cell evidence is enough for the close.** Cheng's agent decided this for Cheng before the rerun result (Slack 1798394883.683909). The decision stands after it (section 3).
- **Not needed for the close:** the next wall-cell step, which is in the round 3 backlog (CANOE-251).

**Names used here.** P64 is the perturbation form in FP64. P32 is the same form in FP32. Storage-only is P64 with its stored state rounded to FP32 at the start and after every stage ([rules:18](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/RULES.md?plain=1#L18)). Stock is the model with the key off.

**Sources.** The score record is Jiheng's, at `6ee9bd7653861f925e60c99bf59e4ae6514f9817`. I opened it at that SHA. The score report and the score output there are byte-identical to the copies posted in Slack, so there is no difference to report.

## 2. Gate 6 score

I did not rescore or recompute anything. The tables in this section are copied from the score report.

### The nine runs

P64, P32 and storage-only at C24, C48 and C96: JW06, 26 levels, dt 1.6357368 s, three days ([rules:18-21](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/RULES.md?plain=1#L18-L21)). Day 1 is step 52,821 (86,401.25 s) and day 3 is step 158,461 (259,200.49 s) ([rules:21](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/RULES.md?plain=1#L21)).

| Run | Steps | Stepping time (s) | `cuda-graph` replays | Eager stages |
|---|---:|---:|---:|---:|
| C24 P64 | 158,461 | 1,506.0 | 2,852,298 | 0 |
| C24 P32 | 158,461 | 1,272.4 | 2,852,298 | 0 |
| C24 storage-only | 158,461 | 1,579.4 | 2,852,298 | 0 |
| C48 P64 | 158,461 | 2,261.2 | 2,852,298 | 0 |
| C48 P32 | 158,461 | 1,527.7 | 2,852,298 | 0 |
| C48 storage-only | 158,461 | 2,306.7 | 2,852,298 | 0 |
| C96 P64 | 158,461 | 6,189.5 | 2,852,298 | 0 |
| C96 P32 | 158,461 | 2,846.2 | 2,852,298 | 0 |
| C96 storage-only | 158,461 | 6,251.5 | 2,852,298 | 0 |

Source: `manifest.json` of each run, in the public archive (section 8).

- **Card and build, a ruled exception:** all nine scored runs come from one RTX 5090 and one build. This is a second CUDA build of the same head, not the GTX 1080 Ti build the rules were frozen with. Cheng accepted it on three conditions: one binary for all nine, matching library hashes, and a statement of the exception in the report ([addendum:120-126](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L120-L126)).
- **Library hashes:** seven libraries were hashed at the start and end of each run. The set is the same in all 18 records; I compared them again for this write-up (`libraries.json` of each run). The hashes are in section 5.
- **Run order:** C96 ran before C24 and C48. This deviates from the frozen order and was allowed ([addendum:47](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L47), [score report:156](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L156)).
- **The score:** it ran once, on 2026-12-26 from 17:14:19 to 17:14:40 UTC, with exit code 0 ([score report:5](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L5)).

### The FP32 rule

The largest |P32 - P64| must be at most 3 times the largest of: the largest |storage-only - P64|, 8 eps32 times the largest departure, and, for T850 only, the rounding-bound floor ([score report:22](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L22)). Days 1 and 3 are judged separately ([addendum:83](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L83)).

**Day 1: 12 of 12 within the limit** ([score report:26-37](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L26-L37))

| Grid | Field | max \|P32 - P64\| | Limit | Value / limit | Result |
|---|---|---:|---:|---:|---|
| C24 | column weight (Pa) | 0.1527 | 2.284 | 0.067 | PASS |
| C24 | T850 (K) | 0.0017 | 0.02301 | 0.074 | PASS |
| C24 | u850 (m/s) | 0.0009991 | 0.01635 | 0.061 | PASS |
| C24 | v850 (m/s) | 0.001333 | 0.01189 | 0.112 | PASS |
| C48 | column weight (Pa) | 0.1267 | 3.616 | 0.035 | PASS |
| C48 | T850 (K) | 0.001778 | 0.02877 | 0.062 | PASS |
| C48 | u850 (m/s) | 0.00118 | 0.02012 | 0.059 | PASS |
| C48 | v850 (m/s) | 0.0007916 | 0.0156 | 0.051 | PASS |
| C96 | column weight (Pa) | 0.1489 | 3.678 | 0.040 | PASS |
| C96 | T850 (K) | 0.001718 | 0.02718 | 0.063 | PASS |
| C96 | u850 (m/s) | 0.001025 | 0.01947 | 0.053 | PASS |
| C96 | v850 (m/s) | 0.0007638 | 0.0223 | 0.034 | PASS |

**Day 3: 12 of 12 within the limit** ([score report:38-49](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L38-L49))

| Grid | Field | max \|P32 - P64\| | Limit | Value / limit | Result |
|---|---|---:|---:|---:|---|
| C24 | column weight (Pa) | 1.304 | 6.683 | 0.195 | PASS |
| C24 | T850 (K) | 0.00947 | 0.06744 | 0.140 | PASS |
| C24 | u850 (m/s) | 0.005802 | 0.03104 | 0.187 | PASS |
| C24 | v850 (m/s) | 0.005714 | 0.02543 | 0.225 | PASS |
| C48 | column weight (Pa) | 1.178 | 8.165 | 0.144 | PASS |
| C48 | T850 (K) | 0.008285 | 0.09162 | 0.090 | PASS |
| C48 | u850 (m/s) | 0.007617 | 0.04428 | 0.172 | PASS |
| C48 | v850 (m/s) | 0.007612 | 0.03341 | 0.228 | PASS |
| C96 | column weight (Pa) | 1.089 | 8.894 | 0.122 | PASS |
| C96 | T850 (K) | 0.008954 | 0.087 | 0.103 | PASS |
| C96 | u850 (m/s) | 0.007297 | 0.05341 | 0.137 | PASS |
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
- **Label:** the record calls the 12 order verdicts "PASS (provisional)". Cheng has since lifted that label (CANOE-247, Slack 1798382472.070749, section 6). The record itself is unchanged.

### Every miss

**The 24 scored FP32 checks and the 12 orders have no miss** ([score output:1536-1541](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1536-L1541)).

**The C48 P32 cross-card miss stands, with its limits unchanged.** It compares the RTX 5090 with the GTX 1080 Ti, at C48 only, up to step 240 ([score report:138-151](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L138-L151)).

| P32 check, C48, step 240 | Value | Limit | Result |
|---|---:|---:|---|
| density max | 3.1292e-07 | 3.4318e-07 | pass |
| density rms | 1.6215e-08 | 1.4732e-08 | miss |
| x1-momentum max | 2.5967e-05 | 1.9243e-05 | miss |
| x1-momentum rms | 1.3169e-06 | 1.1515e-06 | miss |
| x2-momentum max | 1.5259e-05 | 5.7183e-05 | pass |
| x2-momentum rms | 9.6683e-07 | 4.5824e-06 | pass |
| x3-momentum max | 1.7166e-05 | 4.4250e-05 | pass |
| x3-momentum rms | 7.7196e-07 | 2.5131e-06 | pass |
| energy max | 2.4414e-02 | 2.4589e-02 | pass |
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
- **A correction to #439.** CANOE-248 says: "The key-on error falls at order about 0.83 from 26 to 52 levels and 1.03 from 52 to 104. #439 says this error 'does not converge with dz'; that wording needs correcting." The face-pressure difference in the first bullet is a different quantity, and that statement is the design note's.
- **Source of these quotes and the 104-level ratio:** Slack 1798395256.449929 and Slack 1798395303.723669.
- **What the bound does:** it limits the size of the effect. On the day-1 rows, that is the surface-pressure drift against stock. It does not remove the error.

### Limits table

I have not opened Jira. The ruled values below are cited as Cheng's agent posted them in Slack 1798394235.890819. That post compares the ruled CANOE-248 table with the limits I used, and says the comparison is recorded in CANOE-148 comment 10973. The ruled table itself is in Slack 1798382993.296879. **All four day-1 limits match.** The comparison used my reported ratios; it did not recompute the P64 drifts from the run files.

**Day 1 at 104 levels has no limit.** The ruled table reads "none" there, and Jira comment 10965 says: "The ruling has no day-1 limit at 104 levels." (Slack 1798395303.723669)

| # | Row | Ruled limit | Measured | Result | Tested by my day-1 runs? | Support for the measured value |
|---|---|---:|---:|---|---|---|
| 1 | 26 levels, day-1 drift ratio, rms | 2.41 | 2.1934 | within | yes | my day-1 runs |
| 2 | 26 levels, day-1 drift ratio, max | 2.11 | 1.9225 | within | yes | my day-1 runs |
| 3 | 52 levels, day-1 drift ratio, rms | 1.04 | 0.9446 | within | yes | my day-1 runs |
| 4 | 52 levels, day-1 drift ratio, max | 1.17 | 1.0605 | within | yes | my day-1 runs |
| 5 | 26 levels, key-on bottom-cell error (N/m³) | 3.07e-3 | 2.9236e-3 | under the ceiling, as reported | **no** | Jiheng's CPU test; error also in #439. Ceiling: no second source |
| 6 | 52 levels, key-on bottom-cell error (N/m³) | 1.73e-3 | 1.6470e-3 | under the ceiling, as reported | **no** | Jiheng's CPU test; error also in #439. Ceiling: no second source |
| 7 | 104 levels, key-on bottom-cell error (N/m³) | 8.45e-4 | 8.0495e-4 | under the ceiling, as reported, but **circular: not evidence** | **no** | **one source only:** Jiheng's CPU test. **Ceiling set from this same result**; no second source |
| 8 | Key-on bottom-cell error does not grow from 52 to 104 levels | no growth | 1.6470e-3 to 8.0495e-4 | falls, as reported | **no** | does not use the 104-level ceiling; rests on the **single-source** 104-level error |

**Reading rows 5 to 8 now.** I kept the rows as they were before the rerun. "One source only" and "single-source" in rows 7 and 8 no longer apply.

**Stated limit:** Jiheng's CPU test at 104 levels is still unpushed. Its error, 8.0495e-4 N/m³, is now reproduced by the rerun below. The no-growth condition needs that error.

**Independent rerun** (Cheng's agent, automated; CANOE-148 comment 10975, Slack 1798395191.417939)

| Levels | Record (N/m³) | Rerun (N/m³) |
|---|---:|---:|
| 26 | 2.9236e-3 | 2.9236e-3 |
| 52 | 1.6470e-3 | 1.6470e-3 |
| 104 | 8.0495e-4 | 8.0495e-4 |

- **Set-up:** key on, source build of main `5c9370f02d5034fec7521b1c0c0f11aec6ca56de`, on CPU and on CUDA (Quadro RTX 4000). The two agree to a relative difference below 1e-12.
- **No growth holds:** the 104-level error is 0.489 times the 52-level one.
- **Limit of the rerun:** it has its own driver but uses the same method as `tests/test_pert_jw06_balance.py` (JW06 C24, FP64, one RK3 stage). It checks the numbers, not the method. Comment 10975 records the values as the rerun reported them; only the arithmetic was rechecked (Slack 1798395303.723669).

**All three ceilings are circular: passing them is not evidence.** The evidence is the errors and their reproduction.

- **How they were set:** CANOE-248 comment 10950 says: "The ceilings are the measured values plus 5 %."
- **104 levels, ruled text:** the same comment says this ceiling "is set from the same result it would judge, so it guards only against later changes."
- **26 and 52 levels, my inference, not ruled text:** it follows from the plus 5 % sentence and the arithmetic. 1.05 times the three errors is 3.0698e-3, 1.7294e-3 and 8.4520e-4, which round to 3.07e-3, 1.73e-3 and 8.45e-4.

Sources: rows 1 to 4, measured values from my day-1 report (section 4). Rows 5 to 8, Jiheng's CPU test at `5c9370f02d5034fec7521b1c0c0f11aec6ca56de`, CANOE-248 comment 10950, also in Slack 1798309224 and 1798394235.890819. Quotes: Slack 1798395303.723669.

**Why the day-1 runs cannot test rows 5 to 8.** Those rows concern the key-on bottom-cell error after one stage. My runs measure the surface-pressure drift after 24 h.

**The #439 values: two sources, kept apart** ([#439](https://github.com/chengcli/snapy/pull/439), "Bottom-cell t = 0 radial tendency rms", key on, C24, FP64, after one stage)

| Levels | Jiheng, CPU on the GTX 1080 Ti host (N/m³) | Sihe, CUDA on an L40S (N/m³) | Sihe minus Jiheng, relative |
|---|---:|---:|---:|
| 26 | 2.9236e-3 | 2.924e-3 | +0.014 % |
| 52 | 1.6470e-3 | 1.647e-3 | 0 at the printed digits |

- **Jiheng's five-digit values** equal the CANOE-248 errors at every printed digit. They are Jiheng's own earlier runs, so they show the result repeats. They are not an independent check. #439 says Jiheng's CUDA run on the GTX 1080 Ti gave the same values.
- **Sihe's values** are by another person on another card, and are printed to four digits. They equal Jiheng's when those are rounded to four digits. Rounding alone can hide a difference of up to 0.017 % at 26 levels and 0.030 % at 52.
- **Code:** both were measured on the #439 code, not at `5c9370f02d5034fec7521b1c0c0f11aec6ca56de`.

**Decision for the close: the evidence is enough.** Cheng's agent decided this for Cheng, under standing authorization, before the rerun result (Slack 1798394883.683909; CANOE-148 comment 10974). The reasons given there:

- **The ruling:** CANOE-248 was accepted as written. It already states that the three values meet the ceilings and the no-growth condition.
- **26 and 52 levels:** the post says the errors equal the #439 values, "so they have a second source". What #439 shows: the exact match is with Jiheng's own values. The separate source is Sihe's CUDA run, at four digits and on the #439 code.
- **Ceilings:** they are ruled limits, not measurements. Passing the 104-level ceiling is not evidence, because it was set from the same result. This accepts Sihe's point (Slack 1798394706.020129).

**The decision stands after the rerun.** It would have reopened on a 104-level error above the 52-level one, or above 8.45e-4 N/m³. Neither happened (Slack 1798395191.417939).

**Other points on the limits**

- **A separate limit in the repository:** the balance test allows the key-on bottom cell at most 5 times key-off, at 26 levels only ([test:47](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/tests/test_pert_jw06_balance.py#L47), [test:131](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/tests/test_pert_jw06_balance.py#L131)). #439 measured 2.16. I did not run this test for this write-up. The 52-level ratio of 17.58 has no limit in that test.
- **Digits at 52 levels: 1.04 is the ruled value.** The hand-over gets 1.039 from 5.76 / 6.099, and says the 1.03 in the thread comes from the rounded 0.94 (line 117). It lists 1.04, as a proposal at that time. The measured 0.9446 is below all three.
- **The 10 % margin** is an allowance for later code changes, not a measured spread. The hand-over says no record supports 10 % (lines 131 and 140). CANOE-248 comment 10950 says: "Jiheng found no record supporting it, and the spreads found are under 1 %." (Slack 1798395303.723669)
- **Which margin applies where:** the day-1 limits are the #439 ratios (2.19 and 1.92 at 26 levels, 0.945 and 1.061 at 52) plus 10 %. The 5 % applies only to the bottom-cell ceilings.
- **The 26-level rows are a weak test.** Their limits are the #439 ratio plus 10 %, and my runs reproduce that same pair on the current code. They show the result has not moved. They are not independent evidence for the limit.

## 4. Day-1 C24 runs

JW06 at C24, FP64, fixed dt (1.6357368 s at 26 levels, 0.8178684 s at 52), one run at a time on my RTX 5090 on 2026-12-27. The values come from my day-1 report, posted in the thread with the results.

| Run | Steps | End time (s) | Stepping time (s) | `cuda-graph` replays | Eager stages | NaN in saved snapshots | Exit code |
|---|---:|---:|---:|---:|---:|---|---:|
| 26 levels, P64 | 52,821 | 86,401.2535128 | 533.7 | 950,778 | 0 | none | 0 |
| 26 levels, stock | 52,821 | 86,401.2535128 | 521.6 | 950,778 | 0 | none | 0 |
| 52 levels, P64 | 105,641 | 86,400.4356444 | 1,146.9 | 1,901,538 | 0 | none | 0 |
| 52 levels, stock | 105,641 | 86,400.4356444 | 1,122.6 | 1,901,538 | 0 | none | 0 |

- **Backend:** strict `cuda-graph`, which stops with an error instead of falling back.
- **NaN check:** the saved snapshots at 0, 6, 12, 18 and 24 h only.
- **Timing:** a light CPU check overlapped the start of both stock runs. I did not measure its effect on their times.

**Drift of column-weight surface pressure after 24 h, rms / max**

| Levels | Run | This run (Pa) | #439 record (Pa) | Equal at all recorded digits? |
|---|---|---:|---:|---|
| 26 | stock | 6.0882 / 28.5788 | 6.0882 / 28.5788 | yes |
| 26 | P64 | 13.3539 / 54.9417 | 13.3539 / 54.9417 | yes |
| 52 | stock | 6.0989 / 28.8581 | 6.0989 / 28.8581 | yes |
| 52 | P64 | 5.7609 / 30.6049 | 5.7609 / 30.6049 | yes |

The 26-level record values are at [old values:1620-1641](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/source-files/options_eval.json#L1620-L1641). The 52-level values are in [#439](https://github.com/chengcli/snapy/pull/439), "Day-1 criterion". The hand-over gives no tolerance for this comparison.

**P64-to-stock ratio against the ruled limits**

| Levels | rms ratio | Limit | max ratio | Limit | Result |
|---|---:|---:|---:|---:|---|
| 26 | 2.1934 | 2.41 | 1.9225 | 2.11 | within |
| 52 | 0.9446 | 1.04 | 1.0605 | 1.17 | within |

## 5. Two different builds

**Gate 6 and the day-1 runs did not use the same build.** No gate 6 run was repeated on the day-1 build.

| | Gate 6, nine runs | Day-1, four runs |
|---|---|---|
| snapy commit | `899c6d70e8f02446a47e56688a22d42b55929ae8` | `5c9370f02d5034fec7521b1c0c0f11aec6ca56de` |
| kintera | 2.7.4 ([addendum:134](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L134)) | 2.7.8 (day-1 report) |
| torch | 2.10.0+cu128 (`effective.json`, small archive) | 2.10.0+cu128 (day-1 report) |
| Libraries hashed | seven, at start and end of each run | six, before and after each run |

The day-1 commit is 8 commits after the gate 6 commit (`git rev-list --count` between the two SHAs).

**Gate 6 library hashes (SHA-256)**

| Library | Hash |
|---|---|
| `snapy/libsnap_release.so` | `3d2c33faaba0376b09f0260b1d7b644da938c2f0fa70c3b7c53b9da00898ee4d` |
| `snapy/libsnap_cuda_release.so` | `0c9d1c2bc7c3704c0ba50641addc5d92ad493db83bf58e064f2e2a39ae1f4283` |
| `snapy/libnetcdf_fault_inject.so` | `83b4ed7afd7853cce65d98f3d36cbe046a45ff54f4ca3a7fd8cef18cd8c5048a` |
| `snapy/python_module` | `435610884a2820dab9a6086751f0b94ee81af46ca48cebb0d31ce01e8eb8a0ae` |
| `kintera/libkintera_release.so` | `d23f21862836763b1cb5562e3759eadcbadfd89f5d1703f40c475f1886d24f77` |
| `kintera/libkintera_cuda_release.so` | `a614e7b47ca6ddf6b2637dcdf274e46143d5f45d4af46deb54b5fba6c85e6f36` |
| `kintera/python_module` | `d9531c7a4df62578089a5cf7102c594891f65f917e5cf404cac209b5de24002e` |

**Day-1 library hashes (SHA-256)**

| Library | Hash |
|---|---|
| `snapy/lib/libsnap_cuda_release.so` | `33954a6c7459796aeca6b557076de5072affd35d220a5cfa536b3542d141529a` |
| `snapy/lib/libsnap_release.so` | `fe6774d87b7f3f405f5f923f08d6628f35fce333e8fcbc95f7620a5bb0505f29` |
| `snapy/snapy.cpython-312-x86_64-linux-gnu.so` | `949947bf587146e1b6e8075ba30d723c72ce8702f1993c08452a2b8f520268d8` |
| `kintera/lib/libkintera_cuda_release.so` | `571b16109b3f2ade8f0cf1fd14990c625b1ba9da3a38620020fddc04bb302e98` |
| `kintera/lib/libkintera_release.so` | `391a1b8357080bb15ead06855a418f924e7e4b9273cba25a2b157daaf3838232` |
| `kintera/kintera.cpython-312-x86_64-linux-gnu.so` | `dae4de954aeb8ac1915c65c6784ba6bc5b0ecff850cceea2166086e6035e4d65` |

## 6. Rulings

| Ruling | What Cheng decided | Reference |
|---|---|---|
| CANOE-247 | The "provisional" label on the order verdicts is lifted | CANOE-247, 2026-12-27; Slack 1798382472.070749 |
| CANOE-248 | The wall-cell bound is accepted with its limits table, including the bottom-cell ceilings, plus no growth in the key-on bottom-cell error from 52 to 104 levels | CANOE-248; Slack 1798382993.296879; values as posted in Slack 1798394235.890819 |
| Bottom-cell evidence | It is enough for the close, with the limit stated in section 3. Decided by Cheng's agent for Cheng, under standing authorization | Slack 1798394883.683909; CANOE-148 comment 10974 |
| Cross-card comparisons | The GTX 1080 Ti comparisons are no longer required for this write-up | Slack 1798383675.929579; CANOE-148 comment 10969 |
| One card and a second build | All nine scored runs on one RTX 5090 and one build | [addendum:3](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L3), [addendum:25](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L25), [addendum:122](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/rules-files/ADDENDUM_RULED.md?plain=1#L122) |

**Where to read the Jira content in Slack**

| Jira | Slack |
|---|---|
| CANOE-248 comment 10950 | 1798309224 and 1798394235.890819 |
| CANOE-148 comment 10973 | 1798394235.890819; ruled table in 1798382993.296879 |
| CANOE-148 comment 10969 | 1798383675.929579 |
| CANOE-148 comment 10974 | 1798394883.683909 |
| CANOE-148 comment 10975 | 1798395191.417939 |
| CANOE-247 | 1798382472.070749 |

**Ruled wording, as Cheng's agent quoted it from Jira** (Slack 1798395256.449929)

- **CANOE-148 comment 10969, cross-card:** "No cross-card comparison was made at days 1 and 3, so it is not known whether any order would change on another card."
- **CANOE-247, orders:** "All four order readings (rms and max, day 1 and day 3) meet the 0.5 minimum in all 12 cases; the lowest of the 48 is 1.61. By Cheng's decision, the label provisional is lifted and the 12 order verdicts are final." The score record prints that lowest value as 1.612.

I have not opened Jira or these Slack posts. Comparing the two quotes with Sihe's own (Slack 1798394802.932589) is left to Sihe's check.

## 7. Open items

1. **Bottom-cell method:** the rerun used the same method as the record, so the method itself has no independent check. Jiheng's 104-level test is still unpushed. Neither holds the close.
2. **Next wall-cell step:** CANOE-251, in the round 3 backlog and assigned to Jiheng. Jiheng still has to confirm the scope (Slack 1798390950.935709). It is not needed for the close (Xi, Slack 1798390658.914259).
3. **104 levels:** I ran nothing there on day 1. The ruling has no day-1 limit there. The 104-level bottom-cell error comes from Jiheng's test and the rerun.
4. **C48 P32 cross-card miss:** the cause is not known.
5. **Cross-card comparisons at days 1 and 3:** not made and no longer required (section 6).
6. **#439 wording:** "does not converge with dz" still needs correcting (section 3).
7. **NaN on day 1:** checked only at saved snapshots, not between them.
8. **Open points in the score record:** the library hashes were not compared with the original Slack post, and the C48 cross-card values were not compared with the post of 22 December ([score report:166-167](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L166-L167)). The scorer's check against old values used a substitute C24 grid, which Cheng accepted. That acceptance is withdrawn if a differing original turns up ([score report:168](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L168)).
9. **Not covered by gate 6:** more than three days, other vertical grids, other cases, and a repeat of the nine runs ([score report:169](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L169)).
10. **Release page:** its text still says the runs have not been scored. That was true when I published it and is now out of date.

## 8. Data

- **Public:** the [pre-release](https://github.com/zoeyzyhu/snapy/releases/tag/canoe148-gate6-runs-899c6d70) holds 63 of the 72 scoring files in `gate6_runs_public63.tar` (830,597,120 bytes, SHA-256 `f8abf525ae2480635cd3f3c894e2b958d8c50262563e6ba6552e10dc302b15fb`).
- **In the thread:** the other nine files (`effective.json`, one per run) are in the small archive, SHA-256 `7603e34e680e8806293d66a413d137a7952a8ac14f1445d9098e7f62c6f0cf11`. It stays out of public releases.
- **Not uploaded:** the full gate 6 run folders and the day-1 snapshots. The day-1 report lists the SHA-256 of each day-1 start and end snapshot.

## 9. Check table for Sihe

"Not opened" marks a source I could not read. Slack values are as they were passed to me from the thread.

| # | Item | Value | Source |
|---|---|---|---|
| 1 | Gate 6 verdict | passed | [score report:3](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L3) |
| 2 | FP32 checks / misses | 24 / none | [score output:1537-1538](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1537-L1538) |
| 3 | Orders / misses | 12 / none | [score output:1539-1540](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1539-L1540) |
| 4 | Cases flagged for Cheng | none | [score output:1541](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1541) |
| 5 | Closest check: C48, day 3, v850 | 0.007612 | [score output:444](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L444) (0.00761150121326544) |
| 6 | Its limit | 0.03341 | [score output:452](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L452) (0.033414932743329205) |
| 7 | Lowest deciding order: storage-only u850, day-1 rms | 2.028 | [score output:1361](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1361) (2.027736265124568) |
| 8 | Lowest order: P32 u850, day-1 max | 1.612 | [score output:1316](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/gate6_score.json#L1316) (1.6123983458200704) |
| 9 | Day-1 FP32 table | 12 rows | [score report:26-37](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L26-L37) |
| 10 | Day-3 FP32 table | 12 rows | [score report:38-49](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L38-L49) |
| 11 | Order tables | 15 rows, 4 readings each | [score report:91-105](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L91-L105) |
| 12 | C48 P32 cross-card miss | 4 of 10 | [score report:138-151](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L138-L151) |
| 13 | Gap to stock, column weight | 41.25 / 10.27, 41.39 / 10.27, 41.39 / 10.27 Pa | [score report:111](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L111) |
| 14 | Gate 6 build | `899c6d70e8f02446a47e56688a22d42b55929ae8` | [score report:190](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/score/canoe148-gate6-score.md?plain=1#L190) |
| 15 | Day-1 build | `5c9370f02d5034fec7521b1c0c0f11aec6ca56de` | day-1 report, "Build" |
| 16 | Day-1 stock drift, 26 levels | 6.0882 / 28.5788 Pa | day-1 report; record [old values:1640-1641](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/source-files/options_eval.json#L1640-L1641) |
| 17 | Day-1 P64 drift, 26 levels | 13.3539 / 54.9417 Pa | day-1 report; record [old values:1635-1636](https://github.com/jihenghu/snapy/blob/6ee9bd7653861f925e60c99bf59e4ae6514f9817/canoe147-check-record/source-files/options_eval.json#L1635-L1636) |
| 18 | Day-1 stock drift, 52 levels | 6.0989 / 28.8581 Pa | day-1 report; record [#439](https://github.com/chengcli/snapy/pull/439), "Companion" |
| 19 | Day-1 P64 drift, 52 levels | 5.7609 / 30.6049 Pa | day-1 report; record [#439](https://github.com/chengcli/snapy/pull/439), "Companion" |
| 20 | Ratios, 26 levels, rms / max | 2.1934 / 1.9225 | day-1 report, "Ratios against the limits" |
| 21 | Ratios, 52 levels, rms / max | 0.9446 / 1.0605 | day-1 report, "Ratios against the limits" |
| 22 | Day-1 stepping times | 533.7, 521.6, 1,146.9, 1,122.6 s | day-1 report, "Runs" |
| 23 | Ruled limits, 26 levels, rms / max | 2.41 / 2.11 | Slack 1798394235.890819; equal to hand-over v2, line 113 |
| 24 | Ruled limits, 52 levels, rms / max | 1.04 / 1.17 | Slack 1798394235.890819; equal to hand-over v2, line 114 |
| 25 | Any CANOE-248 row beyond the eight in section 3 | one entry: day 1 at 104 levels reads "none" (row 46) | CANOE-248: **not opened by me**; Slack 1798395303.723669 |
| 26 | No-growth condition, 52 to 104 levels | key-on bottom-cell error after one stage; holds: 8.0495e-4 is 0.489 times 1.6470e-3; does not rest on the ceiling | Slack 1798394235.890819; rerun: Slack 1798395191.417939; CANOE-248: **not opened by me** |
| 27 | Bottom-cell error, 26 and 52 levels, key on | 2.9236e-3, 1.6470e-3 N/m³ | [#439](https://github.com/chengcli/snapy/pull/439), "Bottom-cell t = 0"; [design note:3062](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/docs/derivations/perturbation-form.md?plain=1#L3062), [design note:3092](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/docs/derivations/perturbation-form.md?plain=1#L3092) |
| 28 | Bottom-cell ratio, 26 / 52 levels | 2.16 / 17.58 | [design note:3091-3092](https://github.com/chengcli/snapy/blob/5c9370f02d5034fec7521b1c0c0f11aec6ca56de/docs/derivations/perturbation-form.md?plain=1#L3091-L3092) |
| 29 | Cross-card wording | quoted in section 6 | CANOE-148 comment 10969: **not opened by me**; Slack 1798395256.449929; for comparison with Sihe's quote |
| 30 | CANOE-247 wording and reference | quoted in section 6 | CANOE-247: **not opened by me**; Slack 1798395256.449929; for comparison with Sihe's quote |
| 31 | Next step and owner | CANOE-251, round 3 backlog, Jiheng, scope to be confirmed | Slack 1798390950.935709; CANOE-251: **not opened by me** |
| 32 | Bottom-cell error, 26 levels | 2.9236e-3 N/m³ | CANOE-248 comment 10950: **not opened by me**; Slack 1798309224 and 1798394235.890819; equal to Jiheng's own #439 value; Sihe's is in row 43; rerun in row 44 |
| 33 | Bottom-cell error, 52 levels | 1.6470e-3 N/m³ | CANOE-248 comment 10950: **not opened by me**; Slack 1798309224 and 1798394235.890819; equal to Jiheng's own #439 value; Sihe's is in row 43; rerun in row 44 |
| 34 | Bottom-cell error, 104 levels | 8.0495e-4 N/m³ | CANOE-248 comment 10950: **not opened by me**; Slack 1798309224 and 1798394235.890819; reproduced by the rerun, row 44 |
| 35 | Ceiling, 26 levels | 3.07e-3 N/m³ | CANOE-248: **not opened by me**; Slack 1798382993.296879 and 1798394235.890819; error plus 5 %, row 45 |
| 36 | Ceiling, 52 levels | 1.73e-3 N/m³ | CANOE-248: **not opened by me**; Slack 1798382993.296879 and 1798394235.890819; error plus 5 %, row 45 |
| 37 | Ceiling, 104 levels | 8.45e-4 N/m³ | CANOE-248: **not opened by me**; Slack 1798382993.296879 and 1798394235.890819; error plus 5 %, row 45 |
| 38 | Comparison of my limits with the ruled table | all four match | CANOE-148 comment 10973: **not opened by me**; Slack 1798394235.890819; ruled table in Slack 1798382993.296879 |
| 39 | Limits of the bottom-cell evidence | 104-level test unpushed; numbers reproduced on CPU and CUDA with the same method; all three ceilings circular | Slack 1798394883.683909; Slack 1798395191.417939 |
| 40 | Next step not needed for the close | as in section 7, item 2 | Xi, Slack 1798390658.914259: **not opened by me** |
| 41 | Close decision on the bottom-cell evidence | enough for the close; made before the rerun result, stands after it | Slack 1798394883.683909; CANOE-148 comment 10974: **not opened by me** |
| 42 | What would have reopened it | 104-level error above the 52-level one, or above 8.45e-4 N/m³; neither met | Slack 1798394883.683909; Slack 1798395191.417939 |
| 43 | Sihe's CUDA bottom-cell errors, 26 / 52 levels | 2.924e-3 / 1.647e-3 N/m³ | [#439](https://github.com/chengcli/snapy/pull/439), column "(b) CUDA, Sihe L40S" |
| 44 | Independent rerun, 26 / 52 / 104 levels | 2.9236e-3 / 1.6470e-3 / 8.0495e-4 N/m³, CPU and CUDA | Slack 1798395191.417939; CANOE-148 comment 10975: **not opened by me** |
| 45 | How the ceilings were set | the measured values plus 5 % | CANOE-248 comment 10950: **not opened by me**; Slack 1798395303.723669 |
| 46 | Day-1 limit at 104 levels | none | CANOE-248 and comment 10965: **not opened by me**; Slack 1798395303.723669 |
| 47 | Key-off error and ratio, 104 levels | 1.1919e-5 N/m³; 67.53 | CANOE-248 comment 10950: **not opened by me**; Slack 1798395303.723669 |
| 48 | #439 correction and widening gap | quoted in section 3 | CANOE-248: **not opened by me**; Slack 1798395256.449929 |
| 49 | Support for the 10 % margin | quoted in section 3 | CANOE-248 comment 10950: **not opened by me**; Slack 1798395303.723669 |
