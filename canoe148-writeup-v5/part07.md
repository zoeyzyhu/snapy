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
