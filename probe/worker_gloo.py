"""worker.py plus a real process group: both ranks join and reduce once."""
import os
import runpy
import time
from datetime import timedelta
from pathlib import Path

import torch
import torch.distributed as dist

t = time.time()
dist.init_process_group("gloo", timeout=timedelta(seconds=200))
x = torch.ones(1)
dist.all_reduce(x)
assert x.item() == 2
fd = os.open(os.environ["PROBE_EVENTS"], os.O_WRONLY | os.O_APPEND)
os.write(fd, f"{time.time():.3f} rank{os.environ['RANK']} joined and reduced took={time.time() - t:.2f}\n".encode())
os.close(fd)
runpy.run_path(str(Path(__file__).with_name("worker.py")), run_name="__main__")
dist.destroy_process_group()
