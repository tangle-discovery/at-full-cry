# how far the running jobs are: results written so far, the engine's series, and its counts of both floors and of entropy, read from the state it saved; no card
date; mkdir -p results/now; for j in sl1 sl2 sl3b sl4 orej e40w2 e40r2 e28w e28r p240b; do echo "== $j"; ls -la --time-style=+%H:%M ../flow-$j/results 2>/dev/null | tail -n +4 | cut -c20-; cp ../flow-$j/results/gas_* results/now/ 2>/dev/null; done
for h in 40 28; do for s in w r r240 r120; do O=$BIG/t7_${h}_$s; [ -f $O/save.npz ] || continue; ls -la --time-style=+%H:%M $O | grep "save\|turn\|series"; cp $O/series.npz results/now/t7_${h}_$s.npz; [ -n "$STATE" ] && [ -f $O/turn.npz ] && cp $O/turn.npz results/now/turn_${h}_$s.npz; python - $O/save.npz $BIG/c${h}_t7_${s:0:1}.npz <<'P'
import sys, numpy as np
q, c = np.load(sys.argv[1]), np.load(sys.argv[2]); X = c['X']; n = len(X); hit = q['mk_hit']; low = q['mk_low']; l = q['mk_law']; kn = q['mk_kn']; looks = int(q['mk_s'][0]); w = np.argsort(-hit.sum(1))[:4]; v = np.argsort(low)[:4]
print(f"  {n} cells, {int(q['steps'])} steps, {float(q['t']):.4f} s of running; floors: density {int(hit[:, 0].sum())}, pressure {int(hit[:, 1].sum())}, looks {looks}", [(int(hit[i].sum()), X[i].round(2).tolist()) for i in w if hit[i].sum()])
print(f"  entropy: looks {int(l[0])}, share of cells mean {l[1] / l[0]:.1e} most {l[3]:.1e}, of mass mean {l[2] / l[0]:.1e} most {l[4]:.1e}, least {low.min():.3f}, below half {int((low < .5).sum())}", [(round(float(low[i]), 3), X[i].round(2).tolist()) for i in v], f"; first order {kn[0] / 2 / int(q['steps']) / n:.1e} of cells, below in spite {int(kn[2])}")
P
done; done; true
