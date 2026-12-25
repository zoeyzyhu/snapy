"""torchrun with time stamps and Python stack dumps; the launch path is unchanged."""
import faulthandler
import functools
import os
import socket
import time

EV = open(os.environ["PROBE_EVENTS"], "a", buffering=1)


def ev(name, dt=None):
    EV.write(f"{time.time():.3f} launcher {name}" + (f" took={dt:.3f}" if dt is not None else "") + "\n")


def timed(owner, attr, label):
    raw = owner.__dict__[attr]
    fn = getattr(owner, attr)
    if isinstance(raw, (staticmethod, classmethod)):
        raise TypeError(attr)

    @functools.wraps(fn)
    def wrapper(*a, **k):
        ev(label + ":begin")
        t = time.time()
        try:
            return fn(*a, **k)
        finally:
            ev(label + ":end", time.time() - t)

    setattr(owner, attr, wrapper)


ev("start")
faulthandler.dump_traceback_later(10, repeat=True, file=open(os.environ["PROBE_STACKS"], "w"))
import torch.distributed.run as run
from torch.distributed.elastic.agent.server.local_elastic_agent import LocalElasticAgent
from torch.distributed.elastic.rendezvous import c10d_rendezvous_backend as c10d
from torch.distributed.elastic.rendezvous.dynamic_rendezvous import DynamicRendezvousHandler
from torch.distributed.elastic.rendezvous.static_tcp_rendezvous import StaticTCPRendezvous

ev("torch-imported")
for name in ("getfqdn", "gethostname", "getaddrinfo"):
    timed(socket, name, "socket." + name)
timed(c10d, "_create_tcp_store", "endpoint-store")
timed(DynamicRendezvousHandler, "_create_tcp_store_server", "shared-store")
timed(DynamicRendezvousHandler, "next_rendezvous", "rendezvous")
timed(StaticTCPRendezvous, "next_rendezvous", "rendezvous")
timed(LocalElasticAgent, "_start_workers", "start-workers")
try:
    run.main()
finally:
    ev("exit")
    faulthandler.cancel_dump_traceback_later()
