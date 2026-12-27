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
