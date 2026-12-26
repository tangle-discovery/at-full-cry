"""30 sampled steps of 86d3030 against the leaf each names. python3 validation/truth/verdict_recorded.py
yes = the leaf describes this act at this point; part = it names the act, more is claimed; no = it names at most the gear or the gang; false = it says otherwise."""
import json
from verdict_published import wilson
R = dict(recorded=[('no','n107 says only that parts "connected with the spring and brake rigging" are on. No washer, no pin, no 1.5 in'),
('no','n107: spring rigging is on before the wheels. Laying springs on saddles is not described'),
('no','WRONG LEAF: p. 37 has no plugs. They are on p. 30, leaf n67, which does not say when they go in'),
('part','n77: driving the liner into place, yes. Riveting over studs, no'),
('yes','n63 and n58; 75 to 100 tons is printed for an 8 in pin'),
('no','n208 lists "brake rigging". No cylinder casting'),
('yes','n54'), ('yes','n208: blocked up until true by line and straightedge'),
('false','n62, p. 25: passenger tyres are turned "the last thing BEFORE the crankpins are forced in place". The order turns them after the pins: quarter.front_turn, quarter.main_turn, quarter.rear_turn'),
('part','n210: clamped, taper reamed, bolted. Nut and cotter are ours'),
('no','n208 lists "brake rigging". No shaft'), ('no','n107: "spring rigging". No equaliser, roller or jack'),
('yes','n74, with its reason'), ('yes','n58'),
('no','n107: "brake rigging". No washers or split pins')],
borrowed=[('part','n221: rods go on after wheeling. How, no'), ('part','n221: boiler is bolted to the saddle. Lock nuts and way are ours'),
('part','n22: "the parts have to be fitted into place"; no liner, no way'), ('part','as the other saddle lock nut'),
('no','n222: a caption, "Note Pile of Pipe in Foreground". No clip'), ('yes','n210'),
('no','n197: the ring is machined. The smokebox going over it is not described'), ('yes','n57, for a driving axle'), ('yes','n62, for driving tyres'),
('part','n120: bolted, reamed, tight taper bolts. "Twelve" and "driven outward" are not there'), ('part','n22, as the other brass'),
('yes','n208 names pilot among the gang\'s work; the step says that its order is ours'),
('no','n197: flange trimmed on the mill. Setting it is not described'), ('no','n222: the same caption. No coupling, no 1.5 in'),
('part','n197: the ring is machined, yes. Sliding it on, no')])
if __name__ == '__main__':
    d = json.load(open('sample_recorded_86d3030.json'))
    for k in R:
        for s, (v, r) in zip(d[k], R[k]): print(f"{k:9} {v:5} {s['file'].split('/')[-1]} {s['id']}: {r}")
        for v in ('yes', 'part', 'no', 'false'): print('   ', k, v, wilson(sum(x[0] == v for x in R[k]), 15))
