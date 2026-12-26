"""The film of the valves, first with the gear put up wrong, then as the shop's method set it: where every moving part stands, picture by picture.   . ~/shop/env.sh; python renders/valves.py [FPS]   writes renders/valves.json in the form of motion.json
Places and port openings come from dense/valve_setting.py (its Engine and Setter: linkage solved, openings read on the solids), the faults and what is left of them from dense/valve_setting.json.
The reverse stays where the solids have it. No play in the pins here. She stands and the drivers turn, as on the shop's rollers, which are not drawn."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../dense'); import valve_setting as V
N = 240; HOLD, TURN = 2., 4.5


def main(fps=60):
    P = json.load(open(HERE + '/../dense/pose.json')); J = json.load(open(HERE + '/../dense/valve_setting.json')); arm = P['reverse_shaft']['photo'][3]; photo = -P['wheels_drv2']['photo'][3]
    full = lambda d: {k: dict(adv=math.radians(v['return_crank_deg']), rod=V.ROD + v['eccentric_rod_in'], stem=v['stem_in']) for k, v in d.items()}
    halves = []
    for name, f in (('wrong', full(J['assumed']['faults'])), ('set', full(J['left']))):
        e = V.Engine(f, play=0.); s = V.Setter(e); e._arm = arm; T = []; lead = {}
        for i in range(N):
            e._th = 2 * math.pi * i / N; q = e.pose(); row = {}
            for side, S in q['sides'].items():
                for k, v in S['nodes'].items(): row[f'{k}_{side[0].upper()}'] = [v[0] + (S['stem_in'] if k == 'valve' else 0.), v[1], v[2]]
            T.append(row)
        for end, th in (('front', 0.), ('back', math.pi)): e._th = th; lead[end] = round(s.steam('right', end), 3)
        halves.append(dict(name=name, turn=T, lead_in=lead, faults=J['assumed']['faults'] if name == 'wrong' else J['left'])); print(name, 'port open to steam on the dead centres, right side, inches:', lead, file=sys.stderr)
    # each half: stands on the front dead centre, half a turn, stands on the back one, half a turn
    soft = lambda u: u * u * (3 - 2 * u); run = []
    for h in (0, 1):
        for i in range(round(2 * (HOLD + TURN) * fps)): t = i / fps; k, r = divmod(t, HOLD + TURN); run.append([math.pi * (k + soft(max(0., r - HOLD) / TURN)), 0., 0., 0., h])
    json.dump(dict(fps=fps, cutoff=None, tons=0, photo=photo, reverse_arm=arm, halves=halves, turn=halves[0]['turn'], run=run), open(HERE + '/valves.json', 'w')); print(len(run), 'pictures', file=sys.stderr)


if __name__ == '__main__': main(*map(int, sys.argv[1:]))
