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
