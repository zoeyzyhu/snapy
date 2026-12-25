import os
import time

t0 = time.time()
r = os.environ["RANK"]
line = f"{t0:.3f} rank{r} start addr={os.environ['MASTER_ADDR']} port={os.environ['MASTER_PORT']}\n"
line += f"{time.time():.3f} rank{r} exit\n"
fd = os.open(os.environ["PROBE_EVENTS"], os.O_WRONLY | os.O_APPEND)
os.write(fd, line.encode())
os.close(fd)
