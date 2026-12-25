"""Four launches at once, with torchrun's default port held: each keeps a port of its own (#467)."""
import os
import re
import shutil
import socket
import subprocess
import sys

RANK = r"""import os
os.write(1, f"rank port {os.environ['MASTER_PORT']}\n".encode())"""
with socket.socket() as held:
    held.bind(("0.0.0.0", 0))
    held.listen()
    port = held.getsockname()[1]
    env = dict(os.environ, PET_MASTER_PORT=str(port))
    runs = [subprocess.Popen([shutil.which("torchrun"), "--standalone", "--local-addr=localhost", "--no-python",
                              "--nproc-per-node=2", sys.executable, "-c", RANK], env=env, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for _ in range(4)]
    outs = [p.communicate(timeout=120)[0] for p in runs]
ports = [re.findall(r"rank port (\d+)", o) for o in outs]
print("ports of the four launches:", ports, "held:", port)
good = (all(p.returncode == 0 for p in runs) and all(len(p) == 2 and len(set(p)) == 1 for p in ports)
        and len({p[0] for p in ports}) == 4 and str(port) not in {p[0] for p in ports})
print("own port per launch:", "ok" if good else "FAIL")
sys.exit(not good)
