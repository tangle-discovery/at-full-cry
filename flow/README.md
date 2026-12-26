# Flow: steam and gas through her own ports, nozzle, smokebox and stack

Nothing here has been built in metal. Every number comes from a calculation or from a printed test that is named beside it.

**The engine's own flow is NOT SOLVED (work frozen on 25 December 2026).** What stands is a method, its tests, and one unfinished look.

- **Turns do not repeat.** On the last turn we have (the second), one of the four beats still differed from the turn before by 10.6 % of a mean beat with the valves right and 8.2 % with them wrong; 1 % is allowed. The smokebox draught still moved 7.3 % with the valves right; 2 % is allowed.
- **One mesh only,** cells of .4 in. The runs were lost with the rented machine; no finer mesh was run.
- **Steam read at the nozzle comes out 11.6 % low, cause not known.** Over the whole engine the gas balances: steam and flue gas in, less stack out, less stored, leaves less than a millionth of the steam over the second turn. So none was lost by the engine as a whole. The flow through the faces of the cells at the nozzle was to be added up; that was written but never run. The factor in `turns.py` that mends the reading rests on the steam that left the valves, not on that test.
- No comparison with the plant's cards or draught was made, and there is no file for the page.

**Misses against published tests, largest first** (solved less measured; full table further down):

- By the other, packaged solver: poppet valve -29 to +14 % on its finest mesh, a failed comparison.
- Slot opened by a sleeve .3 in, flow outward: +4.3 to +13.4 % on the second mesh, where the pressure floor also acted 156 times in one cell; +3.1 to +11.8 % on the first; -.9 to +6.4 % on the third.
- Sharp orifice: +3.2 to +10.2 %, not better on finer meshes; cause not known.
- Slot .1 in, inward, first mesh only: +2.0 to +6.0 %, two of five points not settled.
- Slot .2 in, inward: -5.0 to -.8 % on the first mesh, -2.7 to +.9 % on the second.
- Ejector, first mesh only: air drawn in -.4 to -2.4 %, but the pressure along the wall off by 21 to 33 % of its depth (rms).
- Not finished: slot .1 in outward, the third mesh of the inward slots, finer ejector meshes.

## Two programs

| | OpenFOAM 2412 (`foam.py` and what imports it) | gas3d (`gas3d.py`, `cells.py`, `movers.py`, `engine3d.py`) |
|---|---|---|
| Runs on | processors | one graphics card, NVIDIA warp 1.7 |
| Solves | averaged flow with a turbulence model (k-omega SST), friction on walls | flow in time, no turbulence model, **no friction on walls** |
| Shapes | meshes fitted to the solids | cubes cut by the solids; a cube parted by a thin wall becomes two cells |
| Moving parts | sliding meshes (`engineMotion`) | pistons and valves as bodies of revolution, cut out exactly along their axis |
| Used for | published tests, steady front end, second opinion on one engine case | published tests, the running engine, if it passes them |

The packaged OpenFOAM computes friction wrongly in every flow that has a z direction. `bash flow/openfoam_defect/test.sh` shows it: entry zx of a transposed tensor comes out 7 and not 3. Everything here runs through the shop's `foam` command, which mends it.

## What is not solved

- Friction on the walls (gas3d only). Estimate for the exhaust branch from valve to nozzle, 58 sq in and about 70 in long, friction factor .005: at the highest flow of a beat .2 psi at 38 % and 60 rpm, .8 psi in full gear at 60 rpm, .4 psi at 38 % and 240 rpm; each is a fifth of the velocity head there.
- Heat to the walls, and so no steam condensing on them. This matters most at low speed.
  Size, by the one-dimensional model with handbook wall films (`node flow/walls.mjs`, valves right): leaving the heat out gives at 60 rpm .9 % too much power; steam per turn 4 % too low in full gear and 7 % at 38 %; draught 10.4 in for 10.9 and 2.38 for 2.66. With films twice as strong: 6 and 12 % of the steam. At 240 rpm in full gear: 2.2 % too much power, .3 % of the steam. The unevenness of the beats moves by .2 points at most. Condensing adds nothing: with superheat the iron stays near or above boiling (420 F and more at 60 rpm).
  **To stand beside every three-dimensional result: walls without heat; by the simple model steam a turn 7 % low, power .9 % high at 38 % and 60 rpm, evenness of the beats unchanged.**
- Heat to the walls can be switched on in the three-dimensional run (`FLOW_WALLS=1`): by a handbook figure, not solved. Law and iron temperature of the simple model, taken evenly from the gas of each cylinder end. Checked on 16 steps only (24 December 2026): at each of the four ends the run's heat flow is within .5 kW of the law worked out separately from the same pressure and volume (187, -104, -159 and 2 kW), and what was taken from the gas equals the law's sum within .01 J at each end. Over a tenth of a turn (flow-time2) 129.4 J were taken where the law says 127.2, 1.7 % apart; not followed up. **The switch is off in every run shown.**
- Clearance: 1287 front and 1262 back cu in, with the room round the rod up to the packing. With 1259 and 1211 (to the plugs of the leak test) the power is .3 % less at 38 % and 60 rpm; the four beats are .6 % apart instead of .3. With the L1s's own shares, 8.4 front and 7.0 back, as much power as with the plugs' and 3.0 % apart (full gear 6.6 % instead of 5.2).
- Two separate gases. Steam and flue gas are one gas with R 288 and gamma 1.31, and the steam has the temperature that gives it its true p v. For two gases of equal gamma that is exact for mass, momentum and energy. Steam has 1.30, flue gas 1.33 to 1.36. `twogas.py` measures what this costs.
- The hiss of the jet. The grid carries no sound that high.
- Leakage past rings, and the throttle.
- The cover's true shape: a flat end stands in for it and keeps the clearance volume of the solids.

The faults of the wrong valve setting are assumed, and the equal-lead target of the right one is inferred (`dense/valve_setting.py`).

## Tests of gas3d against exact answers

    python flow/gas3d_test.py [sod rest cycle shut crack wall level speed]

What went wrong on the way, and is mended:

- A closed port leaked. A covered opening kept 1e-7 of its area from rounding, and the step that lets small cells share their state took that for an opening.
- Gas flowing back in at an open end was given the sideways speed of the cell behind it. It fed itself and ran away.
- A cell just uncovered by a valve ring found no neighbour to share with, and did its work with an old pressure.

## A slot whose answer is exact

    python flow/slot_test.py all

Gas at rest leaving through a plane slot in a thin wide wall contracts to pi/(pi+2) = .6110 of the slot. The solver comes down to that from above:

| cells across the slot | edge on a cell boundary | inside a cell | inside, turned 27 degrees |
|---|---|---|---|
| 16 | +1.3 to +4.3 % (old slopes +5.2) | +4.4 % (+5.0) | +10.7 % (+10.7) |
| 32 | +1.4 to +2.4 % (+2.4) | +5.6 % (+6.0) | +6.1 % (+6.4) |
| 64 | +1.3 to +2.1 % (+1.4) | | +1.9 % (+3.4) |

Slopes by least squares, law of entropy kept, 24 December 2026, 20:30 (`flow/farm/law_b.sh`); the range is over walls of 1/8 to 1/2 of the half-width. The one case with the edge on a boundary and a wall of 1/8 at 32 cells ran at less than half the usual step. Both floors zero, no cell below the law, in all these cases. The mended slopes help little here; the miss falls as the slot gets more cells. The round orifice further down does not do that: there finer cells did not help, and we do not know why. **Within 5 % wherever the edge falls takes between 32 and 64 cells across the opening.**

The round orifice of TN 1947 is further down, under the published experiments.

A small cell used to join its neighbour across the opening, and the flow then did not feel the throat. It now looks for a partner on its own side first.

## Time the packaged solver takes

Stand-in engine of 203,000 cells, shared machine: 1.6 s a step on 8 processors, .81 s on 16, 10 to 13 s on 32 (machine overbooked). One turn at 60 rpm on 16 would take about 52 hours.

## Published experiments

| test | source | script |
|---|---|---|
| ejector: slot jet in a shaped mixing section | Gilbert and Hill, NASA CR-2251, 1973 | `val_ejector.py`, `val_gas.py ejector` |
| sharp orifice, pressure ratio 1.2 to 3 | Callaghan and Bowden, NACA TN 1947, 1949 | `val_port.py orifice`, `val_gas.py orifice` |
| orifice plate in a pipe | ISO 5167-2 | `val_port.py iso` |
| slot uncovered by a sliding sleeve, both ways | Waldron, NACA Report 717, 1941 | `val_sleeve.py`, `val_gas.py sleeve` |
| poppet valve | Lewis and Nutting, NACA TR 24, 1918 | `val_port.py poppet` |

**The poppet valve is a failed comparison, not a validation of a port** (worst below and above over five lifts: first mesh -28 and +38 %, second -26 and +22 %, third, 2,600 to 4,500 cells, -29 and +14 %; an earlier -23 to +27 % has no file behind it and is out). Our passage is straight and hers was bent, and the two effects cannot be told apart.

### gas3d with the mended slopes, worst miss first

`python flow/published.py`, from `flow/results/gas_*.json`. State of 24 December 2026, 23:21 UTC. The slot open .1 in outward, the third mesh of the inward slots and finer ejector meshes were lost with the rented machine and not run again. A miss is solved less measured, in per cent of the measured flow coefficient; a range is over the pressures of the test.

| test | mesh | finest cell, in | cells | miss | density and pressure floor acted | most gas below the law of entropy | remark |
|---|---|---|---|---|---|---|---|
| slot opened by a sleeve (Report 717), flow outward, open .3 in | 1 | 0.024 | 152,670 | +4.3 to +13.4 % | 0 and 156 | 4e-05 | settled |
| slot opened by a sleeve (Report 717), flow outward, open .3 in | 0 | 0.033 | 81,375 | +3.1 to +11.8 % | 0 and 0 | 2e-05 | settled |
| sharp orifice (TN 1947), pressure ratio 1.6 | 2 | 0.028 | 38,631 | +10.2 % | 0 and 0 | 1e-04 | swing 63 %, second half less first +0.0 % |
| sharp orifice (TN 1947), pressure ratio 2 | 1 | 0.039 | 17,295 | +9.9 % | 0 and 0 | 3e-04 | swing 35 %, second half less first -0.0 % |
| sharp orifice (TN 1947), pressure ratio 2 | 2 | 0.028 | 38,631 | +9.8 % | 0 and 0 | 1e-04 | swing 56 %, second half less first -3.0 % |
| sharp orifice (TN 1947), pressure ratio 1.2 | 2 | 0.028 | 38,631 | +7.8 % | 0 and 0 | 3e-06 | swing 72 %, second half less first +1.2 % |
| sharp orifice (TN 1947), pressure ratio 1.6 | 1 | 0.039 | 17,295 | +7.7 % | 0 and 0 | 3e-04 | swing 9 %, second half less first +4.7 % |
| sharp orifice (TN 1947), pressure ratio 2 | 0 | 0.055 | 6,226 | +7.5 % | 0 and 0 | 0e+00 | swing 8 %, second half less first -0.1 % |
| sharp orifice (TN 1947), pressure ratio 1.6 | 0 | 0.055 | 6,226 | +7.3 % | 0 and 0 | 5e-04 | swing 12 %, second half less first -0.1 % |
| slot opened by a sleeve (Report 717), flow outward, open .3 in | 2 | 0.017 | 414,998 | -0.9 to +6.4 % | 0 and 0 | 6e-05 | settled |
| slot opened by a sleeve (Report 717), flow inward, open .1 in | 0 | 0.024 | 132,355 | +2.0 to +6.0 % | 0 and 0 | 1e-06 | 2 of 5 points not settled |
| sharp orifice (TN 1947), pressure ratio 1.2 | 1 | 0.039 | 17,295 | +5.4 % | 0 and 0 | 1e-04 | swing 18 %, second half less first +0.3 % |
| slot opened by a sleeve (Report 717), flow inward, open .2 in | 0 | 0.033 | 81,231 | -5.0 to -0.8 % | 0 and 0 | 4e-06 | settled |
| sharp orifice (TN 1947), pressure ratio 1.2 | 0 | 0.055 | 6,226 | +4.8 % | 0 and 0 | 0e+00 | swing 7 %, second half less first +0.0 % |
| sharp orifice (TN 1947), pressure ratio 3 | 0 | 0.055 | 6,226 | +4.2 % | 0 and 0 | 1e-04 | swing 1 %, second half less first +0.0 % |
| sharp orifice (TN 1947), pressure ratio 3 | 2 | 0.028 | 38,631 | +4.0 % | 0 and 0 | 1e-04 | swing 34 %, second half less first -1.0 % |
| sharp orifice (TN 1947), pressure ratio 3 | 1 | 0.039 | 17,295 | +3.2 % | 0 and 0 | 3e-04 | swing 10 %, second half less first -0.7 % |
| slot opened by a sleeve (Report 717), flow inward, open .2 in | 1 | 0.024 | 153,140 | -2.7 to +0.9 % | 0 and 0 | 2e-06 | settled |
| ejector (CR-2251), run 8, entrained air | 0 | 0.021 | 1,261,416 | -2.4 % | 0 and 0 | 0e+00 | wall pressure off by 27 % of its depth (rms) |
| ejector (CR-2251), run 11, entrained air | 0 | 0.021 | 1,261,416 | -0.9 % | 0 and 0 | 0e+00 | wall pressure off by 33 % of its depth (rms) |
| ejector (CR-2251), run 4, entrained air | 0 | 0.021 | 968,136 | -0.4 % | 0 and 0 | 0e+00 | wall pressure off by 21 % of its depth (rms) |

- **It lets too much through an opening.** Sharp orifice +3 to +10 % on all three meshes and no better on the finer ones; its flow swings by up to 72 % within the 12 ms it is averaged over, so the finest figures are uncertain by a few per cent themselves. The older figures (+8.5 to +2.5 %, falling with the cell) were made with the faulty slopes; the mended solver does not repeat that fall.
- **The slot opened by a sleeve, the nearest thing to a piston valve:** open .3 in and outward, as exhaust leaves, up to +13.4 % on the second mesh and -.9 to +6.4 % on the third; the largest miss is at the smallest pressure drop. Open .2 in and inward, as steam enters, -5.0 to -.8 % on the first mesh, -2.7 to +.9 % on the second.
- **The pressure floor acted 156 times in one cell** of one run (slot .3 in outward, second mesh; 4e-10 of all looks at cells, at x .40, y -.45, z 2.32 in). That run stands with this remark. In all others both floors are zero.
- **Ejector, first mesh:** air drawn in -.4 to -2.4 %, but the pressure along the wall is off by 21 to 33 % of its depth: the right flow with too deep a suction. A good figure for the air alone would hide that.

## Open codes looked at before writing gas3d

Read in their documentation and source, not built or run.

- MFC: compressible, on graphics cards, moving bodies from STL. Its bodies gain or lose gas mass, which it pays back over some steps. A port that must shut tight cannot be tested with that.
- JAX-Fluids 2: moving solids by level set. No way in for our solids was found, and several of its moving options are marked not implemented.
- PeleC / AMReX: the published moving cut-cell work is not in the released code.
- m-AIA (Aachen): made for engine cylinders. Its host was not reachable from here and it asks for registration.

## What the port's cells do to the beats

`node flow/porterror.mjs .4 .2 .1 .05` and `node flow/porterror.mjs ends CELL`. Limit written before the port was solved: the error at the port may move unevenness and gaps by less than a fifth of the difference between wrong and right setting (38 %, 60 rpm): 9.2 points of steam and 3.1 deg.

- All four ends in error alike: at most .9 points and .3 deg, for cells of .05 to .4 in. Passes.
- Every edge in error by itself, the worst of 256 ways of high and low (thought of after the limit was written): at most 2.8 points and .9 deg at .4 in, 2.5 and 1.1 at .2, 2.0 and .7 at .1, 1.6 and .4 at .05. Passes.
- The first trial of this test failed on the gaps. The cause was the time step of the one-dimensional model, not the port.
- The error at the port is taken from steady flow through a plane section and carried by the one-dimensional model. A moving valve is checked by the window (`window.py`), not finished.
- Draught is another matter: the port alone makes it 1.4 to 6.5 % too high. Its limit is written at the head of `engine3d.py`.

## One gas for steam and flue gas

`python flow/twogas.py one|two LEVEL`, steady blast at the plant's test 4059, plane section turned round the axis. Draught with one gas 10.66 and 10.04 in on 6,737 and 13,215 cells, with two gases 11.17 and 10.51: two gases give 4.8 and 4.7 % more. The meshes differ by 5.8 and 5.9 %. One gas understates the draught by about 4.7 %, and refining does not remove it.

## Two floors in the solver, silent until 24 December 2026, 19 h

`gas3d.py` holds the density above 1e-6 kg/m3 and the pressure above 50 Pa where a cell's own amounts would give less. No mass or energy is added, but the flow from such a cell is not true. Until then nobody could see whether it happened. Now each floor is counted cell by cell; a run prints both counts and, if not zero, the share and the places. Tried on seeded faults: both are caught, a healthy run gives zero. **A published comparison counts only with both counts printed, and with zeros or the place and share named. All earlier comparisons of gas3d with experiments (`results/gas_*.json`, slot tests, `pslot*`) were made without the counters and must be run again.** `flow-gas7` was stopped for this.

## The fault in the slopes, found and mended on 24 December 2026

The window at .05 in broke down. Cause: in a cell cut by a wall the slope was divided by the gas volume left, also in the direction where only one side is open, so that a cell 48 % full got about twice its slope. From the same state before the breakdown: half the step, parts held still, low-speed correction off, cells not joined: all break at the same place; first order, or slopes mended: runs through. **Every run of gas3d before this carries the fault: port tests, slot, published experiments, coarse engine. All are open again.**
Now slopes come from least squares over the open neighbours, from middle of gas to middle of gas, joined cells as one. `slope_test.py`: a linear field on a brick cut out of the grid at an angle, two sizes of cells, with and without a flat body pushed in. The slope comes back in every cell down to .2 % full; with the old division planted the test fails (off by up to 273 %). Not covered: round surfaces of moving bodies, where the middle of the gas is estimated.
Where a step would still take a cell below the least lawful entropy and below all that stood round it, the flow through its faces in that step is taken again by first order. What leaves one cell enters the other. Counted in every run (`Gas.kept`): share of cells, of mass and of the flow through the port, cells still below, and where.

## The law of entropy, counted in every run

p / rho^gamma of the gas can rise by friction, shocks and mixing but never fall below the least value of the gases there at the start and let in since. It is a law of nature and no number of ours, so every run now counts beside the two floors where the solver breaks it by more than 1 %: share of cells and of mass, by how much, and where (`Gas.watch`, `Gas.lawful`). Heat given to the walls lowers it lawfully; a run with it says so. A boundary given by its flow (the tubes) has no pressure of its own and is left out of the least value. Tried on a seeded fault: found, with its size and place. In a plain shock tube of pressure 4 to 1 the solver itself falls 2 to 4 % below the law in two cells beside the starting jump.

**Where a floor still acts (valve window, cells of .05 in, 24 December 2026).** With the solver as it now stands the pressure floor acted twice in one cell, at x 199.2, 113.0 degrees, 4.4e-12 of the gas; the run stops there. The cell beside it had fallen to .0003 kg/m3 at ordinary pressure, that is, far too hot. The law of entropy guards only against gas that is too cold. Not cured, stated. The only whole run at .05 in is of the version before: the pressure floor acted 346 times in two cells, 6.6e-10 of the gas. At .1 and .2 in no floor acts, in either version.

## The solids of the engine's runs, and what matters in them

Every engine run after 20:40 UTC on 24 December 2026 (`geom/t7`) was cut from solids built at commit b718589, before drilling (`dense/raw`): cylinders.npz 0bb957ec302e16c7 (`dense/cylinders.py` of 4524d19), smokebox.npz bf7da8befbabd8f0, boiler.npz 832c32a6f21b674e, firebox.npz d59fcf2d4fda7fad, `dense/valve_motion.json` 7b0426785334c271.
What the gas touches, and so what may not change without a new run:
- cylinders: both castings with their ports, passages and saddle; valve bushings with their slots; chest heads and cylinder covers (their volume). `dense/passages.py` finds the spaces.
- valve gear: only through `dense/valve_motion.json`. Piston and valve are drawn in `engine3d.py` as bodies of revolution: stroke, rod, rings and edges of the valve stand there as numbers.
- smokebox: exhaust pipe, nozzle with blower ring and four internal projections, petticoat and its lip bead, stack casting, middle and front ring, liner and shell, header branches and steam pipes, diaphragm, table, damper box, apron.
- boiler and firebox: the front ring's bore and the front tube sheet, nothing else.

A file's hash also changes when a stay far from the gas is moved. So the spaces themselves are compared:

    python dense/slot.py flow python flow/same_spaces.py flow/geom/t7 dense/raw ~/scratch/spaces

On 24 December, 23:23 UTC, against the solids then in `dense/raw` (cylinders 0bb957ec, smokebox 75b22ba9, boiler 44fad12d, firebox d01db5c2): the six spaces of the cylinders the same to the last digit, valve motion the same, exhaust with smokebox and stack 12.5 of 377,741 cu in less (.003 %). It ends with an error when a space differs by more than a thousandth. **It works on raw solids only:** tried on drilled and fitted ones (build lead-whole-2, 25 December) it stopped, because there the steam space is open to the air. Which hole opens it was not looked for.

## Steam weighed at the nozzle

The run reads the flow at the nozzle in the middles of one layer of cells at z 97.03, and that comes out 11.6 % low at .4 in. Why is not known; the area of that layer is right (46.28 sq in by either way of choosing its cells). That the bore narrows there is our guess, not tried. Weighed against the steam that has left the valves (what came in less what the chests, passages and cylinders gained), the shortfall is the same for each of the eight beats of both settings: ratio .882 to .886 for beats of .82 to 1.38 lb. So `turns.py` multiplies a turn's reading by one factor, that what leaves the valves in a turn leaves the nozzle, and prints it. Shares, gaps and unevenness do not depend on it.

## Which solids a run was cut from

Until 24 December 2026, 19 h, `engine_geom.py` took the front end from the folder it was told, but the cylinders always from the shared working folder. So `geom/t3` (window test, old engine trial) is not from commit 2ae23a7 as written before: its cylinders have the hash 8d6d, that commit's ebc6. They serve for tests of the grid only. `geom/t4` (coarse engine) was checked: its cylinders are those of 8bfa189, built from the commit and equal byte for byte. Now all solids come from one named folder, the script refuses to run without it, and the hash of each file goes into `engine.json`.

## A port that opened late: a fault, mended

In `gas3d_test.py crack` one grid of seven bent by 45 %. Where the edge of a slot left a sliver of less than a quarter of a cell, `movers.py` moved both planes of the sliver to the edge; its opening went to the next cell, which the valve still covered, and nothing flowed until the valve had cleared a tenth of a cell. It hung on the place of the edge in the grid, not on the size of the cells: 5 mm at an ill place did it too. Now only the end of the slot is moved. Nine places (`python flow/crack_grid.py`): flow begins within .003 in, bend 2.4 % at most; the seven grids of the test: .006 in and 2.8 %. Engine runs before 24 December 2026, 18 h, are void for this too.

## The four beats by the one-dimensional model

`node flow/beats4.mjs 1` (all cases), `node flow/pulses1d.mjs` (60 rpm, into `flow/page/beats_1d.json`). Quasi-steady network, handbook coefficients, openings read on the solids. Not the solved flow; the faults of the wrong setting are assumed.

- **All figures from this model made before 17 h on 24 December 2026 are void.** Its step was .7 ms at 60 rpm; the nozzle flow jumped between 0 and 4 lb/s from step to step. The step is now 50 microseconds or less. Halving it again changes power by .1 % (valves wrong, 38 %, 60 rpm). Wall heat, clearance and tube walls were repeated with the new step.
- **Two ways of parting the beats.** First: at the troughs of the flow at the nozzle. Second: the steam of each cylinder end is followed through its passage and the exhaust pipe, both taken as well mixed. At 60 rpm they agree within 2 degrees in every gap, and on the unevenness except at 25 % wrong, where they give 72 and 63 %.
- **At 240 rpm single beats are not given.** With the valves wrong at 38 and 25 % one beat runs into the next and the first way has nothing to part. By the second way the steam of an end leaves the nozzle a quarter turn or more after its valve edge opens, so it gives no time for a beat either.

| 60 rpm | steam apart, first / second way | gaps, first way |
|---|---|---|
| full gear, wrong | 13.1 / 12.3 % | 80 to 95 deg |
| full gear, right | 5.4 / 5.3 % | 89 to 91 |
| 38 %, wrong | 48 / 45 % | 78 to 102 |
| 38 %, right | .6 / .7 %, say "within a few per cent": the L1s's clearances give 3.0 | 86 to 94 |
| 25 %, wrong | 72 / 63 % | 77 to 104 |
| 25 %, right | 4.6 / 5.3 % | 83 to 98 |

## Why the boiler model's firebox draught is 24 to 34 % too high

Firebox draught divided by the square of the gas flow (in of water per (lb/sq ft h)^2, x 1e6), group means from `validation/vincent.json`:

| group | runs | plant, mean (range) | model |
|---|---|---|---|
| B, K4s | 4 | 2.32 (2.12-2.58) | 2.50 |
| B1, K4s | 6 | 1.60 (1.44-1.75) | 2.45 |
| B2, K4s | 8 | 1.65 (1.15-2.04) | 2.44 |
| B3, K4s | 9 | 1.95 (1.30-2.60) | 2.55 |
| B4, L1s | 8 | 2.05 (1.61-2.99) | 2.50 |

- **The fit.** It was made on the L1s curves of Bulletin 28. At 120 to 170 lb of coal per sq ft the model passes 6 to 10 % less gas there than the plant's own line, and the fit made the grate stiffer to reach the printed draught. With the plant's gas the same curves give 1.8 to 2.0.
- **The plant.** The K4s groups differ among themselves by 45 %, and single runs inside B3 by a factor of two. One constant cannot follow that. The cause is not in the paper; that the depth of the fire does it is our guess, not tested.
- **Not the ash pan opening.** Boilermaker measured 7.6 sq ft free on our K4s solids with the doors shut. With an assumed slot coefficient of .62 that takes .91 to 1.02 in of water at 140 to 170 lb of coal; the L1s curves print .92 to .95. (K4s pan against L1s curve: we have no print of the L1s pan.)
- Nothing was changed: no constant was added to hide it.

## The unprinted walls of the tubes and flues

- **Size of the effect** (`node flow/tubewalls.mjs`, nothing fitted again): one wire gauge thinner or thicker, .109 to .150 in for the tubes and .134 to .165 for the flues, changes the smokebox draught by -3 to +4 %, the drop through the tubes by -3 to +5 %, the firebox draught by 1.4 % at most, coal by .2 %, superheat by 2 %. Repeated with the mended step, same figures. Power and steam used do not move. All of it is less than the model misses.
- **What the sister boiler prints.** Table I of Bulletin 30 gives the L1s's tubes and flues on both sides: 3,713.79 sq ft in the water, 3,372.0 in the fire. With flue walls of .148 in that makes the tube walls .121 in; with .125 in tubes it makes the flues .127. Our .125 and .148 give .25 % less inside surface than printed.
- **The K4s's printed 3,746.8 sq ft is the outside.** 237 tubes of 2 1/4 in and 40 flues of 5 1/2 in, 228 in long, have 3,746.8 sq ft outside and 3,393 inside. It says nothing about the wall.
- **The printed gas area is most likely the narrowest place, the ends drawn down at the back tube sheet.** For the K4s, Engineering (1916) prints both: 8.34 sq ft at that sheet, 9.1 behind it, a ratio of .92. The L1s's 8.41 and the E3sd's 4.64 are .92 of their own full bores less the superheater pipes (9.09 and 5.04). The two bulletins do not say so. That the shortfall is the same 9.5 sq in per flue in both follows from this too, if it is a share of the area.
- **Taken as extra blockage along the whole flue instead** (four pipes of 1.742 in, on a copy, nothing fitted again), the firebox draught miss of the groups B1 to B4 goes from +24..+34 % to +19..+29 %, but the smokebox draught miss from 0..+21 % to +12..+32 %. It does not explain the firebox draught, and it makes the rest worse. Our model has the drawn-down ends in already.
