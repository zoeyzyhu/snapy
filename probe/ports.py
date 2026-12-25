"""Each launch keeps its own port: four at once, with torchrun's default port held."""
import socket
import sys
from concurrent.futures import ThreadPoolExecutor

from drive import launch

case = sys.argv[1]
with socket.socket() as held:
    held.bind(("0.0.0.0", 0))
    held.listen()
    port = str(held.getsockname()[1])
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda i: launch(f"ports-{case}-{i}", case, {"PET_MASTER_PORT": port}, False), range(4)))
ports = [p for _, s, _ in res for p in s]
ok = all(rc == 0 for *_, rc in res) and len(ports) == len(set(ports)) == 4 and port not in ports
print(f"own port per launch, {case}: {'ok' if ok else 'FAIL'}")
sys.exit(not ok)
