#!/usr/bin/env python3
"""m4 (CANOE-26/28) moist CRM ensemble gate: judge one C against its reference.

Rule: m4-rule-note.md (frozen with this file; both are hashed before any run).

Usage
-----
  python3 verdict.py REF_DIR TEST_DIR C [--json OUT.json]
      REF_DIR   the C=0.9 in-flux reference ensemble (CPU for C=2,3; GPU for C=4)
      TEST_DIR  the ensemble at C (2, 3 or 4)
      prints the metrics, margin, drop-one-seed range and the result, and
      writes a small JSON (default ./m4_result_C<C>.json)

  python3 verdict.py combine J2.json J3.json J4.json [--json OUT.json]
      reads the per-C JSONs, given in the order C = 2, 3, 4, and applies the
      outcome rule (note, sec. 6). A file that is missing, unreadable,
      malformed, from another script, or for the wrong C counts as a
      bookkeeping INVALID for its slot; combine never stops on it.

Exit status (judge): 0 PASS, 1 FAIL, 2 INCONCLUSIVE, 3 INVALID; 64 usage error.
Exit status (combine): 0 when an outcome is written; 64 usage error.

Directory layout (note, sec. 4): each ensemble directory holds exactly the
seed directories s1 .. s5. Each seed directory holds
  run.json  {"commit", "exit_code", "platform", "driver_sha256", "seed"}
  exactly one *.yaml (the deck as run)
  the run's netCDF outputs <basename>.out<N>.<NNNNN>.nc (snapy e6325b3f writer)

Needs Python 3, numpy, PyYAML (to read the deck) and netCDF4 (snapy writes
NETCDF4/HDF5 files, which numpy cannot read).
"""

import glob
import hashlib
import itertools
import json
import os
import re
import sys

import numpy as np

# ---------------------------------------------------------------- constants
PIN_FULL = "e6325b3fb62bf1ae4a9b3c489e44de8d744ae581"  # snapy feat/horizontal-implicit
C_REF = 0.9
C_TESTS = (2, 3, 4)
DX2 = 250.0  # horizontal cell width [m]
C_SOUND = 347.0  # m/s; item-1 deck: 0.9 * 250 m / 0.6484149855907781 s
SEEDS = (1, 2, 3, 4, 5)
OUT_DT = 600.0  # output interval [s]
N_OUT = 13  # nominal outputs at 0, 600, ..., 7200 s
K_WINDOW = tuple(range(3, 13))  # 1800, 2400, ..., 7200 s: 10 outputs
K_EARLY = 1  # 600 s, reported only
T_END = 7200.0
QL_VAR = "H2O_l_"  # H2O(l) after snapy's netCDF name sanitising
NX1, NX2 = 150, 256
DZ = 100.0
BAND = (0.0, 1000.0)  # 0 <= z < 1000 m
Z_PROBE = 350.0  # q_l(350 m): the cell centred at 350 m
T_TOL = 1.0e-3  # s; float32 time stamps carry ~5e-4 s at 7200 s
DT_RTOL = 1.0e-12
STRIP_KEYS = (("problem", "seed"), ("problem", "dt"), ("problem", "dt_sub"))


def dt_of(c):
    """Fixed time step for horizontal acoustic Courant number c (note, sec. 2)."""
    return float(c) * DX2 / C_SOUND


# ------------------------------------------------------------ m1 metrics
def l2(a, b):
    """L2(a, b) = ||a - b||_2 / ||b||_2 over the band cells; b is the reference."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return float(np.linalg.norm(a - b) / np.linalg.norm(b))


def overlap(r1, r2):
    """Ranges [min, max] overlap iff max(min1, min2) <= min(max1, max2)."""
    return max(r1[0], r2[0]) <= min(r1[1], r2[1])


def decide(d, m, u_min, u_max, ranges_overlap):
    """m1's decision order (item-1 note, sec. 4), with m4's margin."""
    if not ranges_overlap:
        return "FAIL"
    if d < m and u_max < m:
        return "PASS"
    if d >= m and u_min >= m:
        return "FAIL"
    return "INCONCLUSIVE"


# ------------------------------------------------------------ file helpers
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def deck_core_hash(cfg):
    """sha256 of the deck with problem/seed, problem/dt, problem/dt_sub removed
    (and sedimentation/split: false dropped, since false is the default),
    serialised as sorted-key JSON. Equal core hash = same deck except seed and dt."""
    cfg = json.loads(json.dumps(cfg))  # deep copy, plain types
    for sec, key in STRIP_KEYS:
        if isinstance(cfg.get(sec), dict):
            cfg[sec].pop(key, None)
    if isinstance(cfg.get("sedimentation"), dict) and cfg["sedimentation"].get("split") is False:
        cfg["sedimentation"].pop("split")
    blob = json.dumps(cfg, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def read_outputs(run_dir):
    """Return list of (file_number, time, x1, q_l[x1, x2]) sorted by file number."""
    import netCDF4  # imported here so 'combine' works without it

    pat = re.compile(r"^(?P<base>.+)\.out(?P<fid>\d+)\.(?P<num>\d{5})\.nc$")
    files = []
    for p in glob.glob(os.path.join(run_dir, "*.nc")):
        mt = pat.match(os.path.basename(p))
        if mt:
            files.append((mt.group("base"), mt.group("fid"), int(mt.group("num")), p))
    streams = {(b, f) for b, f, _, _ in files}
    if len(streams) != 1:
        raise ValueError(f"expected one netCDF output stream, found {sorted(streams)}")
    out = []
    for _, _, num, p in sorted(files, key=lambda t: t[2]):
        with netCDF4.Dataset(p) as ds:
            ds.set_auto_mask(False)
            t = np.asarray(ds.variables["time"][:], dtype=np.float64).ravel()
            x1 = np.asarray(ds.variables["x1"][:], dtype=np.float64)
            v = ds.variables[QL_VAR]
            if tuple(v.dimensions) != ("time", "x1", "x3", "x2"):
                raise ValueError(f"{p}: {QL_VAR} dims {v.dimensions}")
            q = np.asarray(v[:], dtype=np.float64)
        if t.size != 1 or q.shape != (1, NX1, 1, NX2):
            raise ValueError(f"{p}: time size {t.size}, {QL_VAR} shape {q.shape}")
        out.append((num, float(t[0]), x1, q[0, :, 0, :]))
    return out


def pick_nominal(outputs, dt):
    """For nominal output k (time 600k) pick the first file whose time is in
    [600k, 600k + dt] (the writer fires on the first step at or after 600k)."""
    picked = {}
    for k in range(N_OUT):
        tk = k * OUT_DT
        for num, t, x1, q in outputs:
            if tk - T_TOL <= t <= tk + dt + T_TOL:
                picked[k] = (num, t, x1, q)
                break
    return picked


# ------------------------------------------------------------ one run
def check_run(run_dir, seed, c, platform_want):
    """Check one run's preconditions. Returns (problems, info).
    info["run_failure"] lists the problems that are run failures (note, sec. 7):
    a nonzero integer exit_code, or non-finite q_l. Every other problem is
    bookkeeping."""
    probs, info = [], {"dir": run_dir, "seed": seed, "run_failure": []}
    tag = f"{os.path.basename(os.path.dirname(run_dir.rstrip('/')))}/s{seed}"
    # run.json
    try:
        with open(os.path.join(run_dir, "run.json")) as f:
            man = json.load(f)
    except Exception as e:  # noqa: BLE001
        return [f"{tag}: run.json missing or unreadable ({e})"], info
    if not isinstance(man, dict):
        return [f"{tag}: run.json is a {type(man).__name__}, not an object"], info
    commit = str(man.get("commit", ""))
    if not (len(commit) >= 8 and PIN_FULL.startswith(commit.lower())):
        probs.append(f"{tag}: commit '{commit}' is not the e6325b3f pin")
    ec = man.get("exit_code")
    if ec != 0:
        probs.append(f"{tag}: exit_code {ec!r} (need 0)")
        if isinstance(ec, int) and not isinstance(ec, bool):
            info["run_failure"].append(probs[-1])
    if man.get("seed") != seed:
        probs.append(f"{tag}: run.json seed {man.get('seed')!r}")
    if man.get("platform") != platform_want:
        probs.append(f"{tag}: platform {man.get('platform')!r} (need '{platform_want}')")
    info["driver_sha256"] = man.get("driver_sha256")
    if not isinstance(info["driver_sha256"], str) or len(info["driver_sha256"]) != 64:
        probs.append(f"{tag}: driver_sha256 missing or not a sha256")
    # deck
    decks = sorted(glob.glob(os.path.join(run_dir, "*.yaml")))
    if len(decks) != 1:
        probs.append(f"{tag}: expected exactly one *.yaml deck, found {len(decks)}")
    else:
        import yaml

        info["deck"] = os.path.basename(decks[0])
        info["deck_sha256"] = sha256_file(decks[0])
        try:
            with open(decks[0]) as f:
                cfg = yaml.safe_load(f)
        except Exception as e:  # noqa: BLE001
            cfg = None
            probs.append(f"{tag}: deck unreadable ({type(e).__name__}: "
                         f"{' '.join(str(e).split())[:120]})")
        if cfg is not None and not isinstance(cfg, dict):
            probs.append(f"{tag}: deck is a {type(cfg).__name__}, not a mapping")
            cfg = None
        if cfg is not None:
            try:
                deck_problems(cfg, tag, seed, c, probs, info)
            except Exception as e:  # noqa: BLE001  (a section of the wrong type)
                probs.append(f"{tag}: deck unusable ({type(e).__name__}: {str(e)[:120]})")
    return outputs_check(run_dir, tag, c, probs, info)


def deck_problems(cfg, tag, seed, c, probs, info):
    """Deck preconditions (note, sec. 7, items 4-6)."""
    info["deck_core_sha256"] = deck_core_hash(cfg)
    if not isinstance(cfg.get("sedimentation"), dict):
        probs.append(f"{tag}: deck has no sedimentation section")
    else:  # e6325b3f reads split with default false (sed_options.cpp)
        sed = cfg["sedimentation"].get("split", False)
        if sed is not False:
            probs.append(f"{tag}: sedimentation/split is {sed!r} (in-flux needs false)")
    dirs = (cfg.get("integration") or {}).get("implicit-directions")
    if not (isinstance(dirs, list) and sorted(dirs) == [1, 2]):
        probs.append(f"{tag}: implicit-directions {dirs!r} (x1+x2 needs [1, 2])")
    prob = cfg.get("problem") or {}
    if prob.get("seed") != seed:
        probs.append(f"{tag}: deck problem/seed {prob.get('seed')!r}")
    dt = prob.get("dt")
    want = dt_of(c)
    if not isinstance(dt, (int, float)) or abs(dt - want) > DT_RTOL * want:
        probs.append(f"{tag}: deck problem/dt {dt!r} (C={c} needs {want!r})")
    tlim = (cfg.get("integration") or {}).get("tlim")
    if not isinstance(tlim, (int, float)) or tlim < T_END:
        probs.append(f"{tag}: integration/tlim {tlim!r} < {T_END}")


def outputs_check(run_dir, tag, c, probs, info):
    """Output preconditions (note, sec. 7, item 9)."""
    dt = dt_of(c)
    try:
        outs = read_outputs(run_dir)
    except Exception as e:  # noqa: BLE001
        probs.append(f"{tag}: outputs unreadable ({e})")
        return probs, info
    if not outs:
        probs.append(f"{tag}: no netCDF outputs")
        return probs, info
    t_last = max(t for _, t, _, _ in outs)
    info["t_last"] = t_last
    if t_last < T_END - T_TOL:
        probs.append(f"{tag}: last output t = {t_last:.3f} s < {T_END} s")
    for num, t, _, _ in outs:  # fixed dt: every time stamp is n * dt
        if abs(t - round(t / dt) * dt) > T_TOL:
            probs.append(f"{tag}: output {num:05d} t = {t!r} is not a multiple of dt {dt!r}")
            break
    picked = pick_nominal(outs, dt)
    missing = [k for k in range(N_OUT) if k not in picked]
    if missing:
        probs.append(f"{tag}: missing nominal outputs at t = {[k * OUT_DT for k in missing]}")
        return probs, info
    x1 = picked[0][2]
    want_x1 = DZ / 2 + DZ * np.arange(NX1)
    if x1.shape != (NX1,) or np.max(np.abs(x1 - want_x1)) > 1e-3:
        probs.append(f"{tag}: x1 grid is not 150 cells of 100 m")
        return probs, info
    for k in range(N_OUT):
        if not np.all(np.isfinite(picked[k][3])):
            probs.append(f"{tag}: non-finite q_l at t = {picked[k][1]!r}")
            info["run_failure"].append(probs[-1])
    info["times"] = {k: picked[k][1] for k in range(N_OUT)}
    info["picked"] = picked
    return probs, info


def profile(picked):
    """Q(z): horizontal mean over all columns at each window output, averaged
    over the 10 window outputs (m1 definition)."""
    hm = [picked[k][3].mean(axis=1) for k in K_WINDOW]
    return np.mean(hm, axis=0)


# ------------------------------------------------------------ ensembles
def load_ensemble(path, c, platform_want):
    probs, runs = [], {}
    if not os.path.isdir(path):
        return [f"{path}: not a directory"], runs
    seed_dirs = sorted(d for d in os.listdir(path)
                       if re.fullmatch(r"s\d+", d) and os.path.isdir(os.path.join(path, d)))
    got = sorted(int(d[1:]) for d in seed_dirs)
    if got != list(SEEDS):
        probs.append(f"{path}: seed directories {got} (need exactly {list(SEEDS)})")
    for s in SEEDS:
        d = os.path.join(path, f"s{s}")
        if not os.path.isdir(d):
            continue
        p, info = check_run(d, s, c, platform_want)
        probs += p
        runs[s] = info
    return probs, runs


def judge(ref_dir, test_dir, c):
    c = int(c)
    if c not in C_TESTS:
        raise SystemExit(64)
    platform = "cuda" if c == 4 else "cpu"
    res = {"C": c, "C_ref": C_REF, "platform": platform,
           "ref_dir": os.path.abspath(ref_dir), "test_dir": os.path.abspath(test_dir),
           "dt_ref": dt_of(C_REF), "dt_test": dt_of(c), "pin": PIN_FULL,
           "script_sha256": sha256_file(os.path.abspath(__file__))}
    p_ref, ref = load_ensemble(ref_dir, C_REF, platform)
    p_tst, tst = load_ensemble(test_dir, c, platform)
    probs = p_ref + p_tst
    allruns = list(ref.values()) + list(tst.values())
    cores = {r.get("deck_core_sha256") for r in allruns}
    if len(cores) != 1 or None in cores:
        groups = {}
        for side, ens in (("ref", ref), ("test", tst)):
            for s, r in sorted(ens.items()):
                groups.setdefault(str(r.get("deck_core_sha256"))[:12], []).append(f"{side}/s{s}")
        probs.append(f"deck core hash differs across runs: {groups}")
    drivers = {r.get("driver_sha256") for r in allruns}
    if len(drivers) != 1 or None in drivers:
        probs.append(f"driver_sha256 differs across runs: {sorted(str(x) for x in drivers)}")
    res["deck_core_sha256"] = sorted(str(x) for x in cores)
    res["deck_sha256"] = {f"{side}/s{s}": r.get("deck_sha256")
                          for side, ens in (("ref", ref), ("test", tst))
                          for s, r in sorted(ens.items())}
    if probs:
        res["result"] = "INVALID"
        res["problems"] = probs
        rf = [x for r in allruns for x in r.get("run_failure", [])]
        # a comparison with any run failure is a run failure (note, sec. 7)
        res["invalid_kind"] = "run_failure" if rf else "bookkeeping"
        return res

    z = DZ / 2 + DZ * np.arange(NX1)
    band = (z >= BAND[0]) & (z < BAND[1])
    i350 = int(np.argmin(np.abs(z - Z_PROBE)))
    Qr = {s: profile(ref[s]["picked"]) for s in SEEDS}
    Qt = {s: profile(tst[s]["picked"]) for s in SEEDS}
    Er = np.mean([Qr[s] for s in SEEDS], axis=0)
    Et = np.mean([Qt[s] for s in SEEDS], axis=0)

    D = l2(Et[band], Er[band])
    pairs = {f"{i}-{j}": l2(Qr[i][band], Qr[j][band])
             for i, j in itertools.permutations(SEEDS, 2)}
    S = max(pairs.values())
    M = S / 3.0
    U = []
    for dr, dt_ in itertools.product(SEEDS, SEEDS):
        er = np.mean([Qr[s] for s in SEEDS if s != dr], axis=0)
        et = np.mean([Qt[s] for s in SEEDS if s != dt_], axis=0)
        U.append(l2(et[band], er[band]))
    q350_r = [float(Qr[s][i350]) for s in SEEDS]
    q350_t = [float(Qt[s][i350]) for s in SEEDS]
    rr, rt = (min(q350_r), max(q350_r)), (min(q350_t), max(q350_t))
    ov = overlap(rr, rt)
    result = decide(D, M, min(U), max(U), ov)

    # reported, not counted
    same_seed = {f"s{s}": l2(Qt[s][band], Qr[s][band]) for s in SEEDS}

    def hmean(info, k):
        return info["picked"][k][3].mean(axis=1)

    early_ss = {f"s{s}": l2(hmean(tst[s], K_EARLY)[band], hmean(ref[s], K_EARLY)[band])
                for s in SEEDS}
    early_pairs = [l2(hmean(ref[i], K_EARLY)[band], hmean(ref[j], K_EARLY)[band])
                   for i, j in itertools.permutations(SEEDS, 2)]

    def grid(a, b):
        return float(np.linalg.norm(a - b) / np.linalg.norm(b))

    early_grid_ss = {f"s{s}": grid(tst[s]["picked"][K_EARLY][3], ref[s]["picked"][K_EARLY][3])
                     for s in SEEDS}
    early_grid_pairs = [grid(ref[i]["picked"][K_EARLY][3], ref[j]["picked"][K_EARLY][3])
                        for i, j in itertools.permutations(SEEDS, 2)]
    med_g = float(np.median(early_grid_pairs))

    res.update({
        "result": result,
        "D": D, "S": S, "M": M,
        "U_min": float(min(U)), "U_max": float(max(U)), "U_all": [float(u) for u in U],
        "q350_ref": q350_r, "q350_test": q350_t,
        "q350_ref_range": list(rr), "q350_test_range": list(rt), "q350_overlap": ov,
        "reported_only": {
            "D_reverse": l2(Er[band], Et[band]),
            "ref_pairs": pairs,
            "same_seed_L2": same_seed,
            "early_600s_times": {"ref": {f"s{s}": ref[s]["times"][K_EARLY] for s in SEEDS},
                                 "test": {f"s{s}": tst[s]["times"][K_EARLY] for s in SEEDS}},
            "early_600s_band_L2_same_seed": early_ss,
            "early_600s_band_L2_ref_pair_median": float(np.median(early_pairs)),
            "early_600s_grid_ql_same_seed": early_grid_ss,
            "early_600s_grid_ql_ref_pair_median": med_g,
            "early_600s_decorrelated": {k: bool(v >= 0.5 * med_g)
                                        for k, v in early_grid_ss.items()},
        },
        "band_cells_z": [float(x) for x in z[band]],
        "probe_cell_z": float(z[i350]),
    })
    return res


def print_judge(res):
    p = print
    p(f"m4 gate  C = {res['C']} vs C = {res['C_ref']} reference  ({res['platform']})")
    p(f"  dt_ref = {res['dt_ref']!r} s   dt_test = {res['dt_test']!r} s   pin {res['pin'][:8]}")
    p(f"  script sha256 {res['script_sha256']}")
    if res["result"] == "INVALID":
        p("  preconditions not met:")
        for x in res["problems"]:
            p(f"    - {x}")
        p(f"  INVALID kind: {res['invalid_kind']}")
        p("Result: INVALID (missing or failed runs, or a broken precondition; not a FAIL)")
        return
    ro = res["reported_only"]
    p(f"  band 0-1 km cells: {res['band_cells_z'][0]:.0f}-{res['band_cells_z'][-1]:.0f} m "
      f"({len(res['band_cells_z'])}), window 1800-7200 s (10 outputs)")
    p(f"  D = L2(E_test, E_ref)        = {res['D']:.6f}")
    p(f"  S = max ref seed-pair L2     = {res['S']:.6f}")
    p(f"  M = S/3 (margin)             = {res['M']:.6f}")
    p(f"  drop-one-seed D, 25 values   : [{res['U_min']:.6f}, {res['U_max']:.6f}]")
    p(f"  q_l({res['probe_cell_z']:.0f} m) ref  per seed: "
      + " ".join(f"{x:.6e}" for x in res["q350_ref"]))
    p(f"  q_l({res['probe_cell_z']:.0f} m) test per seed: "
      + " ".join(f"{x:.6e}" for x in res["q350_test"]))
    p(f"  q_l ranges overlap: {res['q350_overlap']}")
    p("  reported, not counted:")
    p(f"    reverse L2(E_ref, E_test) = {ro['D_reverse']:.6f}")
    p("    same-seed L2: " + " ".join(f"{k}={v:.4f}" for k, v in ro["same_seed_L2"].items()))
    p("    ref pairs (20): " + " ".join(f"{k}={v:.4f}" for k, v in ro["ref_pairs"].items()))
    p("    600 s band L2 same-seed: "
      + " ".join(f"{k}={v:.4f}" for k, v in ro["early_600s_band_L2_same_seed"].items())
      + f"  (ref pair median {ro['early_600s_band_L2_ref_pair_median']:.4f})")
    p("    600 s grid q_l same-seed: "
      + " ".join(f"{k}={v:.4f}" for k, v in ro["early_600s_grid_ql_same_seed"].items())
      + f"  (ref pair median {ro['early_600s_grid_ql_ref_pair_median']:.4f})")
    p(f"Result: {res['result']}")


# ------------------------------------------------------------ outcome
RESULTS = ("PASS", "FAIL", "INCONCLUSIVE", "INVALID")
KINDS = ("bookkeeping", "run_failure")
C_INTERMEDIATE = (2, 3)  # Xi, ts 1796453326: bookkeeping INVALID here -> one rerun


def read_result(path, c, me):
    """Read the per-C result for slot C. Returns (result, kind, reasons);
    never raises. Anything unusable is a bookkeeping INVALID."""
    if path is None:
        return "INVALID", "bookkeeping", [f"C={c}: no result file given"]
    try:
        with open(path, "rb") as f:
            r = json.loads(f.read().decode("utf-8"))
    except FileNotFoundError:
        return "INVALID", "bookkeeping", [f"C={c}: result file {path} does not exist"]
    except IsADirectoryError:
        return "INVALID", "bookkeeping", [f"C={c}: {path} is a directory, not a result file"]
    except (OSError, UnicodeDecodeError, ValueError) as e:
        return "INVALID", "bookkeeping", [f"C={c}: {path} is unreadable or not JSON "
                                          f"({type(e).__name__}: {str(e)[:100]})"]
    if not isinstance(r, dict):
        return "INVALID", "bookkeeping", [f"C={c}: {path} holds a JSON {type(r).__name__}, "
                                          "not a result object"]
    bad = [k for k in ("C", "result", "script_sha256") if k not in r]
    if bad:
        return "INVALID", "bookkeeping", [f"C={c}: {path} lacks key(s) {bad}"]
    if r["script_sha256"] != me:
        return "INVALID", "bookkeeping", [f"C={c}: {path} was written by a different script "
                                          f"(sha256 {str(r['script_sha256'])[:64]})"]
    if type(r["C"]) is not int or r["C"] != c:
        return "INVALID", "bookkeeping", [f"C={c}: {path} is for C={r['C']!r}, but it was given "
                                          f"in the C={c} slot (order is C=2, 3, 4)"]
    if r["result"] not in RESULTS:
        return "INVALID", "bookkeeping", [f"C={c}: {path} has unknown result {r['result']!r}"]
    if r["result"] != "INVALID":
        return r["result"], None, []
    kind = r.get("invalid_kind")
    if kind not in KINDS:
        return "INVALID", "bookkeeping", [f"C={c}: INVALID without a known kind ({kind!r})"]
    probs = r.get("problems")
    reasons = [f"C={c}: {x}" for x in probs] if isinstance(probs, list) and probs else \
        [f"C={c}: INVALID ({kind})"]
    return "INVALID", kind, reasons


def combine(paths):
    """Outcome rule (note, sec. 6). paths[i] is the result for C = C_TESTS[i]."""
    me = sha256_file(os.path.abspath(__file__))
    results, kinds, reasons = {}, {}, {}
    for i, c in enumerate(C_TESTS):
        res, kind, why = read_result(paths[i] if i < len(paths) else None, c, me)
        results[c] = res
        if res == "INVALID":
            kinds[c], reasons[c] = kind, why
    documented = C_REF
    for c in C_TESTS:  # contiguity reading (note, sec. 6)
        if results[c] != "PASS":
            break
        documented = c
    uncounted = [c for c in C_TESTS if results[c] == "PASS" and c > documented]
    rerun = [c for c in C_INTERMEDIATE if kinds.get(c) == "bookkeeping"]
    if rerun:
        nxt = (f"bookkeeping INVALID at intermediate C={rerun}: rerun that ensemble once with "
               "identical settings, then judge and combine again (Xi, ts 1796453326); "
               "this outcome is provisional")
    elif results[2] == "FAIL":
        nxt = ("C=2 failed: rerun C=4 with microphysics and sedimentation "
               "subcycled at the reference dt before changing theta or the stage weighting")
    elif results[2] in ("INCONCLUSIVE", "INVALID"):
        nxt = f"C=2 is {results[2]}: no C above 0.9 is documented; Xi decides the next step"
    else:
        nxt = "none required by the rule"
    return {"results": {str(c): results[c] for c in C_TESTS},
            "invalid_kind": {str(c): k for c, k in kinds.items()},
            "reasons": {str(c): w for c, w in reasons.items()},
            "documented_C": documented, "passes_reported_not_counted": uncounted,
            "final": not rerun, "rerun_required": rerun,
            "next_step": nxt, "script_sha256": me}


def print_combine(o):
    print("m4 outcome" + ("" if o["final"] else " (PROVISIONAL: a rerun is required first)"))
    for c, r in o["results"].items():
        kind = o["invalid_kind"].get(c)
        print(f"  C = {c}: {r}" + (f" ({kind})" if kind else ""))
        for w in o["reasons"].get(c, []):
            print(f"      {w}")
    print(f"  documented C range: C <= {o['documented_C']}")
    if o["passes_reported_not_counted"]:
        print(f"  passes reported, not counted (a smaller C did not pass): "
              f"{o['passes_reported_not_counted']}")
    print(f"  next step: {o['next_step']}")


# ------------------------------------------------------------ CLI
def main(argv):
    out = None
    if "--json" in argv:
        i = argv.index("--json")
        if i + 1 >= len(argv):
            print(__doc__)
            return 64
        out = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if argv and argv[0] == "combine":
        if len(argv) > 1 + len(C_TESTS):
            print("combine takes at most three result files, in the order C = 2, 3, 4")
            return 64
        o = combine(argv[1:])
        print_combine(o)
        out = out or "m4_outcome.json"
        with open(out, "w") as f:
            json.dump(o, f, indent=1)
        print(f"wrote {out}")
        return 0
    if len(argv) != 3:
        print(__doc__)
        return 64
    try:
        c = float(argv[2])
    except ValueError:
        print(__doc__)
        return 64
    if c not in C_TESTS:
        print(f"C must be one of {C_TESTS}")
        return 64
    res = judge(argv[0], argv[1], int(c))
    print_judge(res)
    out = out or f"m4_result_C{int(c)}.json"
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=str)
    print(f"wrote {out}")
    return {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 2, "INVALID": 3}[res["result"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
