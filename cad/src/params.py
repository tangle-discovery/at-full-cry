"""Every dimension comes from machine.json. This file only unwraps tags and derives positions (inches)."""
import json, math, os
from types import SimpleNamespace as NS
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def _un(v):
    if isinstance(v, dict):
        return _un(v['v']) if 'v' in v else NS(**{k: _un(x) for k, x in v.items() if not k.startswith('_')})
    return v

def load(path=None, overrides=None):
    raw = json.load(open(path or os.path.join(ROOT, 'machine.json')))
    for k, v in (overrides or {}).items():
        d = raw
        *head, last = k.split('.')
        for h in head: d = d[h]
        if isinstance(d.get(last), dict) and 'v' in d[last]: d[last]['v'] = v
        else: d[last] = v
    P = _un(raw)
    P.crank = P.cylinder.stroke / 2; P.left_ahead = math.radians(P.wheels_K4s.left_ahead)
    P.axle_z = P.wheels.driver_d / 2
    L = P.layout_K4s
    P.cyl_z = P.axle_z + P.gear_K4s.cylZ
    ds = P.cylinder.stroke - 28; db = P.cylinder.bore - 27          # change from the printed engine
    # a longer stroke pushes the cylinder forward by half the change; the piston rod grows with it
    P.rod_B = P.piston_K4s.rod_B + ds; P.rod_A = P.piston_K4s.rod_A + 2 * ds
    P.cyl_x = P.rods.main_len + (P.crosshead_K4s.neck_len - 9 - .75) + P.rod_B - P.piston_K4s.hub_from_face + P.piston_K4s.rim_w / 2
    P.cyl_y = L.cyl_y + db / 2
    P.valve_y = P.cyl_y + L.valve_outboard; P.gear_y = P.valve_y + L.gear_outboard
    P.main_y = P.cyl_y; P.side_y = P.main_y - P.rods_K4s.main_pin_l / 2 - P.rods_K4s.side_main_l / 2
    P.union_y = P.valve_y + L.union_outboard
    P.ds, P.db = ds, db
    s = P.wheels.driver_spacing
    P.drv_x = [s, 0, -s]
    P.trk_x = [x + P.cyl_x - L.cyl_x for x in L.truck_x]
    b, B = P.boiler, P.boiler_K4s
    P.stack_x = P.cyl_x
    P.fts_x = P.stack_x - B.stack_to_front_tubesheet
    P.bts_x = P.fts_x - b.tube_len
    P.dome_x = P.bts_x + B.dome_from_back_tubesheet
    P.roof_x1 = P.dome_x - B.roof_front_from_dome; P.roof_x0 = P.roof_x1 - B.roof_len
    P.ring_x0 = P.roof_x0 - B.backhead_slope; P.ring_x1 = P.ring_x0 + B.ring_len
    P.sbx_x = P.stack_x + B.stack_to_smokebox_front
    P.bz = b.centre_above_rail; P.sz = P.bz - L.smokebox_axis_drop
    P.trl_x = L.trailer_x + min(0, P.bts_x + 80)
    T = P.tender_K4s
    P.tnd_x = [P.trl_x - T.front_axle_gap]
    P.tnd_x += [P.tnd_x[0] - T.truck_wb, P.tnd_x[0] - T.truck_centres, P.tnd_x[0] - T.truck_centres - T.truck_wb]
    P.tubes = [(y, z) for y, z in B.tubes_half] + [(-y, z) for y, z in B.tubes_half if y > 0]
    P.flues = [(sg * c, r) for r in B.flue_rows for c in B.flue_cols for sg in (1, -1)]
    g = P.gear_K4s; g.crank = P.crank; g.rod = P.rods.main_len
    return P
