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
