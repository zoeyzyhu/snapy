"""Time each host lookup on its own. Names are not printed."""
import socket
import sys
import time

host = socket.gethostname()
print(f"== lookups: {sys.argv[1]}; host name is 'localhost': {host == 'localhost'}; "
      f"getfqdn patched: {socket.getfqdn.__name__ == '<lambda>'}")


def show(label, fn):
    for i in range(2):
        t = time.time()
        try:
            r = fn()
            out = r[0] if isinstance(r, tuple) else ""
            out = f"-> {out}" if out in ("localhost", "127.0.0.1", "::1", "::ffff:127.0.0.1") else "ok"
        except OSError as e:
            out = f"{type(e).__name__} {e}"
        print(f"{time.time() - t:8.3f} s  {label} #{i + 1}  {out}", flush=True)


show("gethostname()", socket.gethostname)
show("getfqdn()", socket.getfqdn)
show("getaddrinfo(host name)", lambda: socket.getaddrinfo(host, None))
show("getaddrinfo('localhost')", lambda: socket.getaddrinfo("localhost", None))
show("getaddrinfo('127.0.0.1')", lambda: socket.getaddrinfo("127.0.0.1", None))
FL = socket.AI_V4MAPPED | socket.AI_ALL | socket.AI_NUMERICSERV
for h in ("localhost", "127.0.0.1"):  # what the c10d client asks for (socket.cpp, tryConnect)
    try:
        r = socket.getaddrinfo(h, "29500", socket.AF_INET6, socket.SOCK_STREAM, 0, FL)
        print(f"            c10d IPv6 addresses of {h}: {[a[4][0] for a in r]}")
    except OSError as e:
        print(f"            c10d IPv6 addresses of {h}: {e}")
NS = socket.NI_NUMERICSERV
show("getnameinfo(127.0.0.1)", lambda: socket.getnameinfo(("127.0.0.1", 29500), NS))
show("getnameinfo(::1)", lambda: socket.getnameinfo(("::1", 29500, 0, 0), NS))
show("getnameinfo(::ffff:127.0.0.1)", lambda: socket.getnameinfo(("::ffff:127.0.0.1", 29500, 0, 0), NS))
show("getnameinfo(::ffff:127.0.0.1), numeric", lambda: socket.getnameinfo(
    ("::ffff:127.0.0.1", 29500, 0, 0), NS | socket.NI_NUMERICHOST))
