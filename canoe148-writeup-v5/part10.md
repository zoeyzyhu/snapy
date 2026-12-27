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
