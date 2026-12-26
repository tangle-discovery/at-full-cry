# For the next version

Written 25 December 2026, when the shapes were frozen. One line for each thing left undone. How the present version stands: `README.md`; what cannot be known from here: `dense/LIMITS.md`; what is false or weak in the numbers: `validation/truth/`. Nothing here has been built in metal.

## Putting her together (`dense/order`; causes by step in `dense/order/PROOF.md`)
- The order is not proven. Cab rivets and tender rivets from inside need ways by legs; many were found but stand in no step.
- Cab: roof boards (18 of 82 go in as drawn), lining before posts, eaves strips before the roof sheets, tacks before their pads, one pin nut of the fire door; stand, deck, seats, pipes, turret, injectors and brake valves not looked at.
- Boiler: no way in found for the inner box and the back head; the cross stays (42 of about 260 tried pass) only if the box goes in after them; stay feet and roof gussets riveted on the bench; five staybolts at a sheet edge (905, 906, 594, 595, 691); superheater units catch on the last .35 in.
- Tender: swash plates riveted into their cross frames on the bench (tried, not in a step); tank sides, tank top and 141 of 242 deck rivets without a way found; the upright's angle may need a longer leg.
- Running boards: 202 edge rivets stand too near the edge angle; move the row from 1.0 to 1.06 in, and the riser's upper row by about .12 in. Rivet each length on the bench and hang the boards before the wheels (Machinery No. 84, fig. 17); in a trial 44 of 140 bracket pieces and 76 of 253 board pieces were still blocked.
- Frame nuts: what still blocks them after 1b5a119 stands in `dense/order/PROOF.md`; try a way up from below, then along the bolt.
- Waist sheets: 254 bolts and nuts blocked. The page we follow fits the guide yoke's sheet after the boiler is down; ours goes up before.
- Rear deck casting, cab brackets, expansion plate, spring links, hinge pin and drawbar pin: no way in found yet. Binder bolts: 28 blocked from above by the top rail; try from the side, then down.
- Pipes along the engine: clip feet first, each pipe dressed on the bench, then caps, nuts and bolts; some studs stand too near the metal for a spanner.
- Bumper beam, front deck, pilot, steps, headlight, hand rails, cords, truck lugs and trailing truck frame: blocked as in the last whole test, not worked on.
- How the shop locked the nuts of the frame castings is not known; plate XXII is still to be read as a picture.
- 216 pieces share metal in their seat, 56 of them ash pan rivets; 170 films thicker than .012 in need a reason or a cure.
- The prover: about 500 screwed pieces have no tool with a source; holder-up, socket, screwdriver and nail hammer are assumed; whether a man can reach the place is not tried; `order/farm.sh` has never run from start to end.
- After any change of the boiler: strict, water and leak tests before she is called tight.

## Steam and draught in space (`flow/`): not solved
- Add up the solver's own flow through the cell faces at valves, nozzle and stack: the steam read at the nozzle is 11.6 % low, cause not known.
- Then the engine at .4 in and .28 in cells, valves right and wrong, one turn a job, until a turn repeats within 1 % and both meshes agree.
- Then the plant's test 4059 for draught and steam, and the page's flow view.
- Sharp orifice: finer cells do not make the miss smaller, cause not known. The published tests lost with a rented machine: slot .1 in outward, third mesh of the inward slots, finer ejector meshes.
- In the fitted solids the steam space is open to the air somewhere (`flow/same_spaces.py`); which opening, and whether it is meant, is not known.

## Pictures
- The main picture shows a dark slit in a tree trunk at the right, where two pieces of the trunk meet (`renders/land.py`).
- In the side picture a few pale weed heads seem to float by the trailing truck; the small letters on the cab's gauges overlap the figures; the red of the cut faces is brighter than a true oxide red.
- No film of the present engine; nobody outside the crew has judged the pictures.

## Left undone on the running gear, 25 December
- All moving pairs with every joint worn: 144 touch, 82 more come nearer than 1/32 in (`validation/final/allpairs.log`); tell the surfaces made to rub from the real faults. The safety stirrup meeting the crosshead is one.
- Six undeclared overlaps (five staybolts at a sheet edge, the bushing of the reach rod), the red flag's tube floating, 12 open pipe ends (`validation/final/`).
- The curve of 12 degrees with the long equaliser's nose an inch up and an inch down has not been tried (`dense/curvecheck.py`).
- The loads by the levers must be worked out again once the leading truck's plates and pins are committed (`dense/springcheck.py`); the long equaliser's stress too.
- The main frames with their ties have no finer stress result (`analysis/frame/frames_fe.py`); wanted by name: binder hollows, lips of the cross-tie, lower wall of the fulcrum casting.
- The forces in the valve gear have not been worked out.
- The water in the boiler must be counted on the final boiler (`cad/dense/water.py`): the two old counts differ by a quarter, and the weight from the solids hangs on them.
- The pull in the ash pan is 84 per cent too high at the record run: the model lets it grow with the square of the air, the plant's curve flattens.
- The 293,300 lb in `validation/truth/README.md` are of an older version; the present solids add up to 274,714 lb dry (`parts-dense.csv`).

## Shapes that differ from the prints we read (stated, not changed; from the two readers, 25 December)
- Whistle 3/4 of printed size, bell .95; stack rim solid, print hollow with twenty holes; hand rail at 135 in, measures 138; oil font shape; injector overflow outside the frame, print inside; second gold line of the cab missing; lowest cab step 18 in, print 16 1/2.
- Valve crosshead after the L1s, not the K4s print (April 1915, p. 163, fig. 14); binder bolts plain, print collar studs; main crank pin with plate and dowels; tyre clips eight with three screws, L1s four with two rivets; hub ring and bronze face both drawn; white metal strips of the crown brass; brass faces on the driving box; piston nut with pin and cotter, text a lock washer; valve 132 lb, printed 118 to 119.
- Drop grate 13.5 in, print 13 1/4; front ring lap 4 3/4, print 5 3/4; no copper ferrules on the arch tubes; damper flap 42.6, print 60; exhaust pipe foot round, print 12 1/4 x 14 1/4.
- Gauge window 7/8, print 5/8; seat box 12.65, print 14 3/4; drop seat 8.6, print 17.
- Tender back sheet 5/16, print 1/4; screen holes .55, print 5/16; wells 47, print 49; tank stops 2.7, print 5; draft gear plain springs, print friction; striking plate 18.1, print 14 1/4; scoop cylinder 7.8 bore, print 6; scoop shaft 2 3/4 with two arms, print 3 with one.
- Tyre shrink taken as 1/80 in a foot in analysis/running_gear.py and dense/joints.json; the rule for this size is 1/60.
- Notes of tender trucks, frame and front end not read to the end; their reasons are not shown.

---

# To find your way

## Start here
1. `python make.py` builds the machine; `dense/view.sh OUT.png all -70 8 1400` shows it.
2. `dense/BUILD.md` says how many pieces there are; `validation/final/` which still collide or hang free.
3. `making/faults-found.md` is the attacker's list of 24 December, beside the 1914 photograph; much of it has been mended since.

## How the dense machine is made
- `dense/layout.py`: every shared dimension, axis, joint face, pipe port and pipe lane. Read it before any part. `NEIGHBOURS.md` says who meets whom, and that a pipe runs from port to port.
- `dense/kit.py`: closed solids (manifold3d), fastenings, pipes, fittings, and the class `Sub` that writes `dense/out/<subsystem>.npz`.
- `dense/<subsystem>.py`: sixteen files, each run on its own (`python boiler.py`).
- `dense/pose.json` and `MOTION.md`: which pieces move, about what, and by which formula. The photographs and the page use the same ones.
- `dense/notes/`: what parts do, why, how they fail and what people learned, tied to the names of the pieces; `python dense/notes/check.py -u` lists pieces with no note. The page reads these.
- `dense/slot.py`: a queue, so that heavy jobs do not kill each other: two CAD jobs, one render, four previews, one browser.
- `renders/make.py`, `shot.py`, `shots.py`, `mats.py`, `land.py`: the pictures. `page/pack.mjs` packs the same solids for the browser. `page/INTERFACE.md`: how machine, experience and notes meet there.
- Tools: `. ~/shop/env.sh` on the building machine; elsewhere Python 3.10 or newer with `numpy scipy manifold3d`, node 20, and Blender 4.2 for the pictures.

## Decided on evidence, not to be undone without better evidence
- The camera of the 1914 photograph was fitted on the three driving axles and the tender. That moved the cab down 5 in, both trucks back 4.9 in, and the tender's axles up to 23 in from where they had stood. The tender's body was then raised 3 in on 24 December after five points of the same photograph (deck 41, sills 30.5 to 40.5); only the front platform keeps the height printed in 1916, 58 in.
- Round number plate, from the road's own 1916 sheet. The red keystone comes from a later engine; it is a switch in `smokebox.py` (`PLATE`).
- Injectors inside the cab. Rear reach rod low along the running board into an upright box at the cab front; what is inside that box is our guess.
- Water glass at least 3 in above the crown sheet, by federal rule 37 of 1915.

## The 1914 photograph
- **Length.** The road prints 71 ft 10 in from the first to the last axle of engine and tender, and ours is that since 24 December: the tender was moved 4.5 in forward. The drawbar and the end of the frame are the E6s's. The 1914 photograph has the tender 2.4 in further back, give or take 1.4.
- **Beside the photograph.** Tender height, lettering and cab roof now agree with it inside its own uncertainty (1 to 2 in). The coal back is still about 5 in too far forward: it would otherwise stand on the scoop bonnet. The front end stands 3 to 6 in forward (stack, headlight, coupler). `making/faults-found.md`, items marked open.
- `machine.json` (layout_K4s: truck_x 232 and 146, trailer_x -202) and `page/assets/pivots.json` still hold the truck places of the first, thin engine. The dense machine takes them from `dense/layout.py` (227, 141, -207). Bring the two together before `cad/build.py` is used again.

## What the 1914 photograph shows and we cannot name
Somebody who knew these engines could answer these in a minute.
- A pipe at the right of the stack. Built, purpose unknown.
- A dark arch at the front end of the coal space. Not built.
- A hump on the front beam above the coupler. Built as a cover over the coupler's pivot, which is a guess.
- What stood inside the upright box just ahead of the cab, whether it was round or square, and what the slanting lever on the jacket ahead of it worked (about 80 to 96 in behind the main axle). Both are built after their outline; ours is 5 in too tall and slimmer.
- The whole left side: we found no photograph of No. 1737 from the left.
