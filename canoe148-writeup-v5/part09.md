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
