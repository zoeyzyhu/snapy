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
