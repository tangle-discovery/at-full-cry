# Change a size, and what follows

`python make.py` builds the sixteen subsystems from their scripts. The scripts share some numbers, but fewer than you might expect: most sizes stand in the script of the part itself. This page says which numbers carry through. **Tried** means we changed the number in a copy, rebuilt, and compared every piece before and after. **Read** means only that the script reads the number; we have not tried it.

## Numbers that move something

| number | in | what follows | |
|---|---|---|---|
| `JAW`, width of the pedestal jaws | `dense/layout.py` | main frame, binder bolts, driving boxes, shoes, wedges and their bolts, dust guards | tried |
| `X_SANDBOX`, place of the sand box | `dense/layout.py` | the box, its tank, sand, lid and bolts, fitted again to the boiler where it lands | tried |
| `rods_K4s.side_depth`, depth of the side rods | `machine.json` | both side rods | tried |
| `X_DOME`, place of the steam dome | `dense/layout.py` | **only half**: the dome, its cap, casing and lagging move, and the jacket is cut anew. The throttle inside it, the standpipe and the whistle's stub stay behind | tried |
| `TENDER_DECK`, height of the tender's deck | `dense/layout.py` | the deck, its sills, the tank, the coal and the letters. The platform at the front with the coal gate and the tools, the end sills and the hand brake keep their height, because they belong to the cab and the couplings | tried |
| `TENDER_TRUCK_CENTRES` | `dense/layout.py` | tender, tender trucks | read |
| `DRAWBAR_PIN` | `dense/layout.py` | frame, tender trucks | read |
| `SBZ`, height of the boiler's centre line | `dense/layout.py` | boiler, smokebox, cylinders, but not the firebox | read |
| the other values of `rods_K4s`, and `crosshead_K4s`, `piston_K4s`, `gear_K4s`, `wheels_K4s`, `boiler_K4s`, `trim_K4s` | `machine.json` | rods, cylinders, valve gear, drivers, firebox, front end | read |

## One example, before and after

`JAW` from 17.5 to 18.5 in, one inch more between the pedestal jaws:

- the main frame is cut wider and loses 0.6 % of its metal, and all 48 binder bolts move half an inch outward;
- the driving boxes grow with the opening (12 % more metal), shoes, wedges and dust guards change size, and wedge liners and wedge bolts move half an inch;
- the other 74 kinds in the drivers and 127 in the frame stay exactly where they were.

Do it yourself: `python cad/dense/resize.py jaw`. It works in a copy and leaves the repository alone. It lists what moved. It does not check for collisions; for that run `dense/fitcheck.py` on the rebuilt set.

## Numbers you must change by hand

- **The steam dome.** After changing `X_DOME`, move the throttle box, standpipe, bell crank and whistle stub in `dense/boiler.py` by the same amount, and the whistle in `dense/mountings.py`.
- **Driver spacing, cylinder place, piston stroke.** The moving parts are placed from `dense/pose.json`, the frame has its axle places written in, and the crank radius of 14 in stands in `dense/drivers.py`. Changing `AXLES` or `CYL` alone pulls the engine apart.
- **Boiler height.** The firebox has its own copy of the number (`BZ,SZ` in `dense/firebox.py`), so it would stay behind unless you change that too.
- **Pipes between subsystems** end at fixed points. After moving the sand box, the sand pipes in `dense/mountings.py` have to follow by hand.
- These names in `layout.py` are the agreed places the builders worked to, but no script reads them, so changing them does nothing: `X_BTS`, `X_FTS`, `X_BACKHEAD`, `X_THROAT`, `X_SMOKEBOX`, `R_SMOKEBOX`, `Y_FRAME`, `Y_SIDEROD`, `Y_MAINROD`, `Y_GEAR`, `Y_VALVE`, `Y_UNION`, `Z_MUD_FRONT`, `Z_MUD_BACK`, `Z_DOME_TOP`, `Z_STACK_TOP`, `Z_COUPLER`, `CHEST`, `FIRE_DOOR`, `PORTS`, `SILL`, `TENDER_TANK`, `TENDER_PLATFORM`, `TENDER_FRAME`.

## STEP files

`*.stpz` in this folder are STEP (AP242) text packed with gzip; some CAD programs open them as they are, otherwise `gunzip < rods.stpz > rods.stp`. The program must read the triangle bodies of AP242 (`TESSELLATED_SOLID`); older ones may show nothing. We have opened them only with OpenCascade 8. There is one file for each subsystem, 72 MB in all; each stands where it belongs on the engine, so loading all sixteen gives the whole machine. They hold the set of the pictures and the page, built from a clean clone of commit 4fbe4db: 39,335 solids, which are 35,244 parts, 3,543 pieces of load (coal, water, sand) and 548 of finish (paint, lettering). `files.json` lists pieces, bodies and volume of each.

One file with the whole engine as an assembly of the sixteen is another 72 MB and is not kept here. `python cad/dense/step.py --whole` writes it, `k4s_1737.stpz`, in about six minutes. We have not compared the places in that one since the correction below.

They are **faceted**: closed solids made of flat triangles, which is what our scripts produce, not exact cylinders and planes. Good for looking, measuring, meshing and printing; not for machining. Every shape is stored once and placed as often as it is used, so 300 equal rivets are one body in 300 places. Names, materials, colours and the source of each size are kept. Units are inches.

`python make.py --step` writes them again from the solids you have built, all sixteen and the whole. `python cad/dense/step.py --check rods --from=$PWD/dense/out` (a full path, or it looks beside the script) then reads a file back with OpenCascade (it needs `build123d` or `cadquery-ocp`) and compares the number of pieces, the volume, and the outer bounds of every single piece at its place.

The sixteen files here were read back like that once, on 25 December: OpenCascade finds every piece that was written, each within .0002 in of its place, and the same volume. OpenCascade is the only program they were opened with.

A warning from our first version: one missing underscore, `AXIS2_PLACEMENT3D` for `AXIS2_PLACEMENT_3D`, put every piece at the origin. OpenCascade skipped the unknown word without a complaint, and the count of pieces and the volume still agreed. Compare places, not only counts. The commit `d365ff0` holds those faulty files; do not use them.

## Weights

`make.py` adds up the weight from the solids and sets it beside the road's printed figures. `water.py` measures the water in the boiler: it slices the vessel every inch and counts what is neither metal, nor inside a tube, nor fire side. Slices that leak through a plug or a seam are taken from their neighbours, and it reports how many. Nothing is adjusted to meet a printed weight. The present boiler has not been measured like that, so `make.py` lists the engine dry.
