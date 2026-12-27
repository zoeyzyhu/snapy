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
