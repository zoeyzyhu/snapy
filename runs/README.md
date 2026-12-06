# Reproduction material: Zoey's m6b relaunch and m4 GPU (C4) run sets

This branch is based on JiachenLiu-Atmos/snapy `f07a7282831afa5136e4dc34cb06309e9294a9c1` (feat/m6-subcycle). Nothing outside `runs/` is changed. **No netCDF outputs are included.** The outputs' sha256 values are in each set's `SHA256SUMS`, so a rerun can be checked file by file. Every file here is a byte-for-byte copy of the original; the sha256 values below were taken after the commit.

## Set 1: m6b relaunch, run folder `20261206T061012Z` (`runs/m6b-20261206T061012Z/`)
- **snapy commit:** `f07a7282831afa5136e4dc34cb06309e9294a9c1` (feat/m6-subcycle; base feat/horizontal-implicit `e6325b3fb62bf1ae4a9b3c489e44de8d744ae581`). Every `run.json` records it.
- **Frozen m6 rule (reference only; the files are Linfeng's and are not included):** note `m6-rule-note.md` sha256 `d8551c6114a217be10c9c6427d0c2c5ab8304c231ccb43f0c4339ab592c52b7e` (25116 B); `m6_verdict.py` sha256 `abd634d1f1a903589c0448a07901cb08cdb8dacadd1652d91ba843a32e398963` (42157 B).
- **Build and driver hashes of the original run** (as posted in run.json):
  - driver binary `ff73241ba3563140632b8fd6a971b7df0cb07894ea79df91ba37d5e720eb04b1`
  - driver source `4817aa61cabc2b083f15b33e96be7fecd0c5cf5c6fe02ea69a274bdc8ca2676e` (`driver/crm_m6b_seed.cpp`)
  - libsnap `5613aba09152c4927cf47735f57ac55a71ed3f4e24f38547d8e56b1b80a14288`
  - libsnap_cuda `19e99e256226a3d7f9e2d5c65ef8e2617655ab4036a5770337f2d9190ba4061a`
  - (CUDA Release, nvcc 12.9, sm_120, RTX 5090, torch 2.10.0+cu128, kintera 2.6.14, FP64)
- **Layout:**
  - `ens_c09/s1..s5`: C=0.9 reference, dt 0.6484149855907781, n=1.
  - `ens_c4/s1..s5`: C=4 test, dt 2.881844380403458, n=5.
  - Each seed dir has the deck as run (`*.yaml`), `run.json` and `timing.json`.
  - The set also has `driver/crm_m6b_seed.cpp`, `driver/crm_m6b_seed.diff` (against the m4 driver `crm_influx_seed.cpp`), `m6_result_m6b.json` and `SHA256SUMS`.
- **Result:** the frozen verdict, lane m6b, is FAIL. D=0.196698, M=0.032650, S=0.097949. `m6_result_m6b.json` is 5906 B, sha256 `9a62c1f7f4edbe389b06c303bb2b894cbd99e173322d149967bbe3f0c120c8b2`. Its `ref_dir`/`test_dir` fields hold the absolute run-folder paths of the original machine; this is not a home path and contains no host name. The file is unedited, so its hash holds.
- **`SHA256SUMS`** (sha256 `812976a3dee496fc0393fe003748e353278caeee9fbaeff25ee68f80aa217eda`, 180 lines) covers the 130 netCDF outputs plus the deck, run.json, start.json, timing.json and run.log of every seed. start.json and run.log are not included here.
- **Left out:** the launcher `launch_m6b_v2.sh` (sha256 `96d3e25f14e6faa16880107ad60fe42ed739bd76215e5ea346d2b2981e136d7d`). It contains absolute local paths, including a home-directory path, and a posted-hash file may not be edited. What it does is described below.

## Set 2: m4 GPU (C4 lane), run folder `20261205T135059Z` (`runs/m4-gpu-20261205T135059Z/`)
- **snapy commit (from run.json):** `e6325b3fb62bf1ae4a9b3c489e44de8d744ae581` (feat/horizontal-implicit). All 10 run.json files record it.
- **Frozen m4 rule:** note sha256 `20eabac1c81c3040f4f9b5501be123da21db19552aca6426f290b3ddf5d04ac4` (reference only). `rule/verdict.py` sha256 `42d2270cbdf4bf7826b3fe4fcb89c6dd29e206417d4776bee313290aff8b4d71` (25673 B) is included.
- **Build and driver hashes of the original run:**
  - driver binary `73b5f0370319cca4a956e1be56c48e56ee6838908236779699acc94bfccd96e5`
  - driver source `dbf82396258ea44aaa18dc340b13cc4d9ece6deff4bc51708cbdb3d0ec0b86e0` (`driver/crm_influx_seed.cpp`; `driver/crm_influx_seed.diff` is its one-guard change from the item-1 driver e7b9455f…)
  - libsnap `6a75c94a8af2207daedb960d5674fd562940b11c73187face7644f9fec807e56`
  - libsnap_cuda `e8ac8340637a2ef07290a6ef6ebdb6aea41dfd2799277d250ed4b5294b5675e0`
  - (same toolchain and GPU as set 1)
- **Layout:**
  - `ens_c09/s1..s5`: C=0.9, dt 0.6484149855907781.
  - `ens_c4/s1..s5`: C=4, dt 2.881844380403458.
  - In-flux, x1+x2 implicit.
  - Each seed dir has its deck, `run.json` and `timing.json`; the set also has `m4_result_C4.json` and `SHA256SUMS`.
- **Result:** the frozen verdict is FAIL. D=1.454526, M=0.072984, S=0.218953. `m4_result_C4.json` is 4474 B, sha256 `3877a158acb24dcffb0367c2be7d2969839a461967138796f9d7a645101d1223`; it has the same `ref_dir`/`test_dir` path note as above.
- **`SHA256SUMS`** sha256 `b480b23bdd689b6357bb8a6a109b05ce6281c613b9c6990936b3311ba3b9b8e6` (180 lines, same coverage as above).
- **Left out:** `launch_m4c4_run.sh` (sha256 `dceb5de3ac140cad79bbd291f72bcd2f3e70bb81be56c282e22bc7044d4d72f8`, the one used) and `launch_m4c4.sh` (sha256 `b769a099596637df7606e6ce2a725edb489b60687c515664ccc7aff79c33ef5d`). Both contain absolute local paths, including a home-directory path, and may not be edited.

## How to rerun (both sets)
1. **Build snapy at the set's commit** (set 1: `f07a7282…`; set 2: `e6325b3f…`) as a CUDA Release, per the snapy README: `cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCUDA=ON -DNETCDF=ON -DBUILD_TESTS=ON -DCMAKE_CUDA_ARCHITECTURES=<arch>`, then `cmake --build build`.
2. **Compile the set's driver source** with the compile and link line of the `run_hydro.release` example target from that build tree, together with `examples/command_line.cpp` and `-I<snapy>/examples`, exactly like the `run_hydro` example.
3. **Run each seed** in its own directory, with the deck as the only `*.yaml` there:
   - command: `DEVICE=cuda DEVICE_ID=0 OMP_NUM_THREADS=1 <driver> -i <deck>.yaml`;
   - the driver uses the fixed dt `problem/dt` and writes `<deck>.out0.000NN.nc` (13 outputs, 0 … 7200 s);
   - the original runs ran the 5 seeds of one ensemble concurrently on one GPU, C=0.9 first, then C=4;
   - the launchers also wrote `run.json` with `{commit, exit_code, platform, driver_sha256, driver_source_sha256, seed}`, plus `libsnap_sha256` and `libsnap_cuda_sha256` for set 1.
4. **Check the outputs:** `sha256sum -c` against the set's `SHA256SUMS`, netCDF lines only. GPU results may not be bitwise reproducible on other hardware or software stacks.
5. **Verdicts:**
   - set 1: `python3 m6_verdict.py m6b ens_c09 ens_c4 --driver-sha256 … --driver-source-sha256 … --libsnap-sha256 … --libsnap-cuda-sha256 … --json m6_result_m6b.json`
   - set 2: `python3 rule/verdict.py ens_c09 ens_c4 4 --json m4_result_C4.json`

## File list with sha256
### Set 1
| File | Bytes | sha256 |
|---|---|---|
| SHA256SUMS | 17510 | `812976a3dee496fc0393fe003748e353278caeee9fbaeff25ee68f80aa217eda` |
| driver/crm_m6b_seed.cpp | 9633 | `4817aa61cabc2b083f15b33e96be7fecd0c5cf5c6fe02ea69a274bdc8ca2676e` |
| driver/crm_m6b_seed.diff | 3074 | `290ff1ed5aba16c256297a64178a024e0b80a5d563717d8c477d60ecd80eb17d` |
| ens_c09/s1/m6b_c09_s1.yaml | 1980 | `7622be40e329bca0e690ec292acf8cc06a0417c3b6fd3eb1415e51a9e505c890` |
| ens_c09/s1/run.json | 465 | `96f9e2a6e7e47889403230191741348769272d26c31e5280747172fac7d724c5` |
| ens_c09/s1/timing.json | 241 | `5169fcdf76117646c3df5c958e8dbb9f2d8263030144bb670ca0c951d5e21125` |
| ens_c09/s2/m6b_c09_s2.yaml | 1980 | `c1b9a14de1e30021fea9ea12b8000c51d6af935b53ae753bc47015db1b5ba1e4` |
| ens_c09/s2/run.json | 465 | `726930a5e3167635385ce512cbd58875e685eb6bdcc42b0c46b4f03f3922e477` |
| ens_c09/s2/timing.json | 241 | `63cc895bc86dbe8f32394d03ffcdbfc06643e6b6cf9108604326956df7c0c57d` |
| ens_c09/s3/m6b_c09_s3.yaml | 1980 | `410c7a93c6957cd1c891e6f07c0e5affaef4adabab60c4bbf74ec3218cb3bcdd` |
| ens_c09/s3/run.json | 465 | `2dcbabbaae103f5c0d1e2d31d78416d7e2bc6e89e07553bd5ed4f3f176dcaed0` |
| ens_c09/s3/timing.json | 241 | `4dbfcd9933664733fec2b983f55a26137fcff859ad025e0fd4262e2863db347b` |
| ens_c09/s4/m6b_c09_s4.yaml | 1980 | `97e9bf14027104129ec19b121ae917961d7c83dbe5c86fdc2b41dce408c9f9d1` |
| ens_c09/s4/run.json | 465 | `f092d5c4b1677013a7d72acbcbb0a80f4baa4f04c886bebb2578ba0b9f0019bc` |
| ens_c09/s4/timing.json | 241 | `32af6eec4605e38228e2b3b1a28566819c4be3d7a7e2b280055b322308ccca30` |
| ens_c09/s5/m6b_c09_s5.yaml | 1980 | `b708334d4fef05396fe071d7f94c92d7a94e0ca9506a6d8d1a49f3235e51f40e` |
| ens_c09/s5/run.json | 465 | `1a061ae6d594f51de1b9cfdd85274c84189e9b57b31e70a4515a727652af14ec` |
| ens_c09/s5/timing.json | 241 | `ada7dd251dc494235093218ecfbdb80f87cbd44b90ebccd57055965eb0b128d7` |
| ens_c4/s1/m6b_c4_s1.yaml | 1979 | `54eb8d717420ff951c6a16c21024d33e23603e820ef7c0e9541d8e0dbb8f2a25` |
| ens_c4/s1/run.json | 465 | `96f9e2a6e7e47889403230191741348769272d26c31e5280747172fac7d724c5` |
| ens_c4/s1/timing.json | 242 | `0db8e3b7b4e1a5d9dbd662a3f348b7cb29c64288a4fb1dea64ae90c59b9b2ee5` |
| ens_c4/s2/m6b_c4_s2.yaml | 1979 | `0d029aefe27ed9882ca035265f017a7c61a8dfd71e43008b41273d3a9fc29f44` |
| ens_c4/s2/run.json | 465 | `726930a5e3167635385ce512cbd58875e685eb6bdcc42b0c46b4f03f3922e477` |
| ens_c4/s2/timing.json | 241 | `8d8f278875599153fd8421aaa4159b45b109c75272f51cc5dbced75b519bfd5a` |
| ens_c4/s3/m6b_c4_s3.yaml | 1979 | `8463c507969b07714d9e48da460b8d4f23ff21e3601cb15ff1154931493e39af` |
| ens_c4/s3/run.json | 465 | `2dcbabbaae103f5c0d1e2d31d78416d7e2bc6e89e07553bd5ed4f3f176dcaed0` |
| ens_c4/s3/timing.json | 241 | `91e194b34c15a54aa3a0572618cc2a98a6b80a941fd744be384e76ab63234098` |
| ens_c4/s4/m6b_c4_s4.yaml | 1979 | `8b2dab6ab0b2eebe51f88b412d833692f4379654e937b76d2e6d5d610423dd7c` |
| ens_c4/s4/run.json | 465 | `f092d5c4b1677013a7d72acbcbb0a80f4baa4f04c886bebb2578ba0b9f0019bc` |
| ens_c4/s4/timing.json | 242 | `e37a5bd8a0fcf0308696faa4758c335be6f520d9fd6f5a301f5be8caef1f7f1f` |
| ens_c4/s5/m6b_c4_s5.yaml | 1979 | `54c5075394c17e7fdb9ecc2f2295345276dbc1e7c50cfe3a33916f73aeff88b4` |
| ens_c4/s5/run.json | 465 | `1a061ae6d594f51de1b9cfdd85274c84189e9b57b31e70a4515a727652af14ec` |
| ens_c4/s5/timing.json | 240 | `93c8188883ca7604c7cb974dd11fd61eaf3c575682ecf5eccf5a5496a1ab2802` |
| m6_result_m6b.json | 5906 | `9a62c1f7f4edbe389b06c303bb2b894cbd99e173322d149967bbe3f0c120c8b2` |

### Set 2
| File | Bytes | sha256 |
|---|---|---|
| SHA256SUMS | 17370 | `b480b23bdd689b6357bb8a6a109b05ce6281c613b9c6990936b3311ba3b9b8e6` |
| driver/crm_influx_seed.cpp | 9728 | `dbf82396258ea44aaa18dc340b13cc4d9ece6deff4bc51708cbdb3d0ec0b86e0` |
| driver/crm_influx_seed.diff | 464 | `5d4adcc1d05d06ecd4db94d97187c356603a30128a83d088b3fe88bfca85a2dd` |
| ens_c09/s1/m4_c09_s1.yaml | 1909 | `785576a23ebe89273bba1cb79e620e6bab6b3b8b75dc61913561fbff84fadd37` |
| ens_c09/s1/run.json | 193 | `30f9635c0b59e0bcbd2f3c4287322e5079a1de53f28a77310071b3d7319fc10c` |
| ens_c09/s1/timing.json | 241 | `593cb518889f12e87b2f78ee4caa63e65fc510ce9d25c3c5688974f1afe6aa08` |
| ens_c09/s2/m4_c09_s2.yaml | 1909 | `4dd4569565d779e203c7509b7e2e20aef0394903a81f2c25c524e7f8dd230465` |
| ens_c09/s2/run.json | 193 | `b4dfc9124567156a5de04f6c5a61a956ec2d149adb0446b47f8cc0f6fbf5b59a` |
| ens_c09/s2/timing.json | 241 | `9d96ebbf6daf6cc7738d25ee16f612422b9f5885daacfff32fc141edaef3e4b5` |
| ens_c09/s3/m4_c09_s3.yaml | 1909 | `8bc49de3b01a5a5e69c26c49c0583170e3bb298e62410c800ef08a7d3da31c74` |
| ens_c09/s3/run.json | 193 | `3871bba0dd0735ff07723fad343664c132248330d4f85c4ca49e101f1236f3bd` |
| ens_c09/s3/timing.json | 241 | `50d7ff97cd2d02ad599dee23a9add17a1abc92c9f79b3ed113a1ac8855c1c8d8` |
| ens_c09/s4/m4_c09_s4.yaml | 1909 | `8f4ff0baa800610bd021ea5d3895e2845c638ff441e5adb97ce1a6528c0c55ed` |
| ens_c09/s4/run.json | 193 | `745c2c9cc294a89591c607c3eac3bc1ee93420c550c2b4cf0962cbe4a1c0624c` |
| ens_c09/s4/timing.json | 241 | `7ce25d6ae21013591b22f1e44a6c38e8d7267723d92c639046adf7d7c38d2723` |
| ens_c09/s5/m4_c09_s5.yaml | 1909 | `2674e2dd8d55e0b62f7ab97aa587ae8ddb3ea557e1912d9c19f7b4d26548c6ca` |
| ens_c09/s5/run.json | 193 | `8e4f88726339bfc979ba69d562fac87b1d3dc6db89eb3e4fe68c9801ab3f56ab` |
| ens_c09/s5/timing.json | 240 | `67f4ddd61f7740ee00df963dad2a9209c6641de1990f9b590bc577256668f99c` |
| ens_c4/s1/m4_c4_s1.yaml | 1908 | `772849c3e1be90f536f12a42f25618bff9c705000f52a4da57323fb01b1a3611` |
| ens_c4/s1/run.json | 193 | `30f9635c0b59e0bcbd2f3c4287322e5079a1de53f28a77310071b3d7319fc10c` |
| ens_c4/s1/timing.json | 241 | `6f4fbde91b23d500507163b21d2c9e979dd3f25c58c7ba62e07298cb58d6383a` |
| ens_c4/s2/m4_c4_s2.yaml | 1908 | `01a947d5c8679de5b10fc323af7f8246bc682a08a394ff72a773519760b6581d` |
| ens_c4/s2/run.json | 193 | `b4dfc9124567156a5de04f6c5a61a956ec2d149adb0446b47f8cc0f6fbf5b59a` |
| ens_c4/s2/timing.json | 240 | `53563c7d61b941258db255444bf123cf73cb7832b8bdd77a8b34a043bbb3440a` |
| ens_c4/s3/m4_c4_s3.yaml | 1908 | `a97af20956a65bc8de13595249ec370f765d92174cf642553d28af64fa44f605` |
| ens_c4/s3/run.json | 193 | `3871bba0dd0735ff07723fad343664c132248330d4f85c4ca49e101f1236f3bd` |
| ens_c4/s3/timing.json | 241 | `f4460c9d98fea7eb78c1b77956d41239294749c689d8925cce56644629924c72` |
| ens_c4/s4/m4_c4_s4.yaml | 1908 | `de49ea407f0049b1601120dc8ada7ee0dcb7efda7e146f5a066d3a861e1a9916` |
| ens_c4/s4/run.json | 193 | `745c2c9cc294a89591c607c3eac3bc1ee93420c550c2b4cf0962cbe4a1c0624c` |
| ens_c4/s4/timing.json | 241 | `cec4aa64f87e9db276576ea68860e414a5d99e316d10fdabd9b3a6f01995add2` |
| ens_c4/s5/m4_c4_s5.yaml | 1908 | `96eb8c51ab99a080512e2a20fa4fd458e43ca1c2aef3c80432cb163332227787` |
| ens_c4/s5/run.json | 193 | `8e4f88726339bfc979ba69d562fac87b1d3dc6db89eb3e4fe68c9801ab3f56ab` |
| ens_c4/s5/timing.json | 241 | `ab37822c6512c8e1c97f9e2583c1fdcc4101a5aabb94440dd1af2453751d28f2` |
| m4_result_C4.json | 4474 | `3877a158acb24dcffb0367c2be7d2969839a461967138796f9d7a645101d1223` |
| rule/verdict.py | 25673 | `42d2270cbdf4bf7826b3fe4fcb89c6dd29e206417d4776bee313290aff8b4d71` |
