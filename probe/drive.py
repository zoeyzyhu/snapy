"""drive.py LABEL REPEATS CASE...  Time launches of two trivial ranks, cases interleaved."""
import os
import re
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("PROBE_OUT", "out")).resolve()
OUT.mkdir(exist_ok=True)
CASES = {
    "neither": ["PORT"],
    "standalone": ["--standalone"],
    "local-addr": ["PORT", "--local-addr=127.0.0.1"],
    "both": ["--standalone", "--local-addr=127.0.0.1"],
    "both-localhost": ["--standalone", "--local-addr=localhost"],
}


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def native_stack(proc, path, after):
    time.sleep(after)
    if proc.poll() is None and sys.platform == "darwin":
        subprocess.run(["sample", str(proc.pid), "1", "-mayDie", "-file", str(path)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def launch(tag, case, env_extra=None, sample=True):
    opts = [f"--master-port={free_port()}" if o == "PORT" else o for o in CASES[case]]
    evf, stf = OUT / f"{tag}.events", OUT / f"{tag}.stacks"
    evf.write_text("")
    env = dict(os.environ, PROBE_EVENTS=str(evf), PROBE_STACKS=str(stf), OMP_NUM_THREADS="1",
               **(env_extra or {}))
    t0 = time.time()
    p = subprocess.Popen([sys.executable, str(HERE / "launch.py"), *opts, "--nproc-per-node=2",
                          str(HERE / os.environ.get("PROBE_WORKER", "worker.py"))], env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True)
    if sample:
        for after in (15, 50):
            threading.Thread(target=native_stack, daemon=True,
                             args=(p, OUT / f"{tag}.sample{after}", after)).start()
    out, _ = p.communicate(timeout=300)
    t1 = time.time()
    ev = [l.split(" ", 2) for l in evf.read_text().splitlines()]

    def at(who, what):
        ts = [float(t) for t, w, n in ev if w.startswith(who) and n.startswith(what)]
        return ts

    def rel(ts, pick):
        return f"{pick(ts) - t0:6.2f}" if ts else "     -"

    def took(what):
        ds = [float(n.split("took=")[1]) for _, _, n in ev if n.startswith(what + ":end")]
        return "+".join(f"{d:.2f}" for d in ds) or "-"

    ports = re.findall(r"port=(\d+)", evf.read_text())
    print(f"{tag:26s} rc={p.returncode} total={t1 - t0:6.2f} | import {rel(at('launcher', 'torch-imported'), min)}"
          f" rdzv {rel(at('launcher', 'rendezvous:begin'), min)} ->{rel(at('launcher', 'rendezvous:end'), max)}"
          f" workers {rel(at('rank', 'start'), min)} ->{rel(at('rank', 'exit'), max)}"
          f" launcher-exit {rel(at('launcher', 'exit'), max)}"
          f" | took: endpoint-store {took('endpoint-store')} rendezvous {took('rendezvous')}"
          f" shared-store {took('shared-store')}"
          f" py-lookups {took('socket.getfqdn')},{took('socket.gethostname')},{took('socket.getaddrinfo')}"
          f" | ports {sorted(set(ports))} n={len(ports)}", flush=True)
    for _, who, n in ev:
        if n.startswith("joined"):
            print(f"    {who} {n}")
    if p.returncode or len(ports) != 2:
        print(out[-3000:])
    return t1 - t0, set(ports), p.returncode


def main():
    label, reps, cases = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    print(f"== {label}: total seconds from launcher start to launcher exit")
    total = {c: [] for c in cases}
    for r in range(reps):
        k = (r + int(os.environ.get("PROBE_OFFSET", "0"))) % len(cases)  # rotate the order
        for c in cases[k:] + cases[:k]:
            total[c].append(launch(f"{label}-{c}-{r + 1}", c)[0])
    print("--", label, "summary")
    for c, t in total.items():
        print(f"{c:16s} {' '.join(f'{x:7.2f}' for x in t)}   min {min(t):.2f} max {max(t):.2f}")


if __name__ == "__main__":
    main()
