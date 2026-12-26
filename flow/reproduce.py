"""One command for the reduced results.
  python reproduce.py          short: solves four coarse published cases afresh (orifice at two pressure ratios, ISO plate at two openings), compares with the filed results, then coefficients, turn and comparison from the filed cases
  python reproduce.py full     every case on every mesh, in the order of results/; hours: the processor time of each is printed by `python reproduce.py list`
Exits 1 if a fresh coarse result differs from the filed one by more than .5 %."""
import sys, os, json, glob, subprocess, time, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); mode = sys.argv[1] if len(sys.argv) > 1 else 'short'; py = sys.executable
def jobs():          # the command that makes each filed result, from its name
    for f in sorted(os.path.basename(q)[:-5] for q in glob.glob('results/*.json')):
        for pat, cmd in ((r'orifice_([\d.]+)_L(\d)$', 'val_port.py orifice {0} {1}'), (r'poppet_([\d.]+)_L(\d)$', 'val_port.py poppet {0} {1}'), (r'iso_([\d.]+)_([\d.]+)_L(\d)$', 'val_port.py iso {0} {2} {1}'), (r'ejector_(\d+)_L(\d)$', 'val_ejector.py {0} {1}'), (r'fr(\d+\w?)_(lug|round)_L(-?\d)$', 'front.py {0} {2} {1}'), (r'front2d_(\d+)_L(\d)$', 'front2d.py steady {0} {1}'), (r'port_(\w+?)_(in|out)_([\d.]+)_L(\d)$', 'port.py {0} {1} {2} {3}'), (r'front2d_pulse_(\d+)_L(\d)$', 'front2d.py pulse {0} {1} 6'), (r'transient_(\w+?)_(in|out)_([\d.]+)_L(\d)$', 'transient.py {0} {1} {2} {3}')):
            m = re.match(pat, f)
            if m: yield f, cmd.format(*m.groups()); break
order = lambda j: any(k in j[0] for k in ('pulse', 'transient'))          # those start from a steady case
if mode == 'list': [print(f'{a:36s} python {b}') for a, b in sorted(jobs(), key=order)]; sys.exit()
def last(): [subprocess.check_call(c) for c in ([py, 'reduce.py'], ['node', 'compare.mjs'] + (['short'] if mode == 'short' else []))]
t = time.time(); bad = 0
if mode == 'short':
    import val_port as v; v.RUN = os.path.expanduser('~/flowrun/short'); os.makedirs(v.RUN, exist_ok=True)
    from concurrent.futures import ProcessPoolExecutor
    want = [('orifice_2_L0', v.orifice, (2., 0)), ('orifice_3_L0', v.orifice, (3., 0)), ('iso_0.5_0.98_L0', v.iso, (.5, 0, .98)), ('iso_0.3_0.98_L0', v.iso, (.3, 0, .98))]
    with ProcessPoolExecutor(3) as X: R = [(n, X.submit(f, *a)) for n, f, a in want]; R = [(n, r.result()) for n, r in R]
    for n, r in R: o = json.load(open(f'results/{n}.json')); d = r['C'] / o['C'] - 1; bad += abs(d) > .005; print(f"{n:18s} C {r['C']:.4f} filed {o['C']:.4f} ({100 * d:+.2f} %), published {r['C_test']:.4f}, miss {100 * r['miss']:+.1f} %")
else:
    for n, c in sorted(jobs(), key=order): print(n, flush=True); subprocess.check_call([py] + c.split())
last(); print(f'{time.time() - t:.0f} s', 'DIFFERS from the filed results' if bad else 'same as filed'); sys.exit(1 if bad else 0)
