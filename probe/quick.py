"""Exit 0 if a reverse lookup of both loopback addresses is fast in a new process."""
import socket
import sys
import time

worst = 0
for a in (("127.0.0.1", 29500), ("::1", 29500, 0, 0)):
    t = time.time()
    r = socket.getnameinfo(a, socket.NI_NUMERICSERV)
    dt = time.time() - t
    worst = max(worst, dt)
    print(f"{dt:8.3f} s  getnameinfo({a[0]}) -> {r[0]}", flush=True)
sys.exit(worst > 5)
