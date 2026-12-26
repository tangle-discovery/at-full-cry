"""At most N heavy jobs at once on this box (16 GB limit, 8 cores; two geometry jobs at most). with slot('geo'): ...   kinds: geo=2, render=2
Command line: python tools/slot.py render CMD...   waits for a place, then runs CMD. SHOT_BIG=1 takes both render places.
First come, first served. SLOT_PRIO=1 (the lead's whole-engine builds) goes to the front."""
import fcntl, os, time, sys, contextlib
LIM = dict(one=1, geo=2, render=1, look=4, page=2, flow=2, build=3)                                     # three single-processor part builds of some seconds each, two heavy CAD jobs, one render, four light previews (one processor, under 1 GB each)
MEM_START = 9.5e9                                                      # bytes really in use above which no new job starts (limit 17.2e9; nine jobs were killed at 10:22 on 23 Dec)
MEM_LOOK = 7.5e9                                                       # while more than two builds wait, previews start only below this
def _share():                                                          # the two figures above belong to a box of 17.2e9; elsewhere the same share of what that computer has, so a clean clone on a larger one does not wait for nothing
    try: t = int(open("/sys/fs/cgroup/memory.max").read())
    except Exception:
        try: t = int(next(l for l in open("/proc/meminfo") if l.startswith("MemTotal")).split()[1]) * 1024
        except Exception: return 1.
    return max(1., t / 17.2e9)
MEM_START *= _share(); MEM_LOOK *= _share()
def memory():
    try: return next(int(l.split()[1]) for l in open("/sys/fs/cgroup/memory.stat") if l.startswith("anon "))
    except Exception: return 0
def _waiting(d, kind):
    os.makedirs(d, exist_ok=True)
    out = []
    for f in os.listdir(d):
        if not f.startswith(kind + ".t."): continue
        try: os.kill(int(f.rsplit(".", 1)[1]), 0); out.append(f)
        except ProcessLookupError:
            try: os.remove(f"{d}/{f}")
            except OSError: pass
        except (PermissionError, ValueError): out.append(f)
    return sorted(out)
@contextlib.contextmanager
def slot(kind="geo"):
    if os.environ.get("SLOT_HELD"): yield; return
    d = os.path.expanduser("~/slots"); os.makedirs(d, exist_ok=True); t = time.time()
    if kind != "look" and os.path.exists(d + "/ONE"): kind = "one"      # a computer shared with others: the file ONE lays all kinds but the small previews into one line, one job at a time
    me = f"{kind}.t.{'0' if os.environ.get('SLOT_PRIO') else '1'}.{t:017.3f}.{os.getpid()}"; open(f"{d}/{me}", "w").close(); got = None
    try:
        while got is None:
            q = _waiting(d, kind)
            if kind == "look" and os.path.exists(d + "/QUIET"): time.sleep(1); continue      # the lead keeps previews back while a final picture renders
            if (me not in q or q.index(me) == 0) and (memory() < (MEM_LOOK if kind == "look" and len(_waiting(d, "geo")) > 2 else MEM_START) or time.time() - t > 1500):      # only the first in line tries, and only when memory is free
                for i in range(LIM[kind]):
                    f = open(f"{d}/{kind}{i}", "a+")
                    try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); got = f; break
                    except OSError: f.close()
            if got is None: time.sleep(.3)
    finally:
        try: os.remove(f"{d}/{me}")
        except OSError: pass
    if time.time() - t > 5: print(f"[slot] waited {time.time()-t:.0f}s for {kind}", file=sys.stderr)
    if kind != "render" and os.nice(0) < 5:                              # the one render goes first on this crowded machine (about 3.4 processors for all of us)
        with contextlib.suppress(OSError): os.nice((6 if kind == "page" else 19 if os.path.exists(d + "/QUIET") else 5) - os.nice(0))
    try: yield
    finally: got.close()

if __name__ == "__main__":
    import subprocess
    kind, cmd = sys.argv[1], sys.argv[2:]
    with slot(kind):
        big = None
        if kind == "render" and os.environ.get("SHOT_BIG"):               # final pictures: also wait for the second place, still first in line
            big = []; d = os.path.expanduser("~/slots")
            for i in range(LIM[kind]):
                f = open(f"{d}/{kind}{i}", "a+")
                try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError:
                    if any(os.path.samefile(f"/proc/self/fd/{q}", f.name) for q in os.listdir("/proc/self/fd") if q != str(f.fileno()) and os.path.exists(f"/proc/self/fd/{q}")): f.close(); continue
                    fcntl.flock(f, fcntl.LOCK_EX)
                big.append(f)
        sys.exit(subprocess.call(cmd, env=dict(os.environ, SLOT_HELD="1")))
