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
