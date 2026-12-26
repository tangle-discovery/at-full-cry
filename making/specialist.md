# The specialist's list

What an erecting-shop foreman of the Pennsylvania Railroad, 1914 to 1920, would say on walking round No. 1737. I built nothing and changed no shape. The machine exists only as solids in a computer; nothing here has been built in metal.

Each row was formed from the period books first and from our own notes afterwards. Inches: x forward from the main axle, y to the left, z up from the rail. Addresses are `subsystem/name#number`, as `dense/pick.py` takes them.

**Printed** = I read it in the source named. **Measured** = read off the solids in `dense/out`, 24 December 2026. **Judgement** = mine, from the trade, no print of the K4s seen. Sureness and weight: high, medium, low.

## Sources
| Mark | Source |
|---|---|
| J14 p | Railway Age Gazette, Mechanical Edition, July 1914, the K4s and L1s. Page 343 is [n4](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n4), 344 [n5](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n5), 346 [n7](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n7), 347 [n8](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n8), 348 [n9](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n9) |
| F14 p | The same, February 1914, the E6s, sister class. Page 66 is [n9](https://archive.org/details/sim_railway-locomotives-and-cars_1914-02_88_2/page/n9), 67 [n10](https://archive.org/details/sim_railway-locomotives-and-cars_1914-02_88_2/page/n10) |
| M15 p | The same, March 1915, p. 113 is [n8](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n8) |
| A15 p | The same, April 1915, p. 163 is [n8](https://archive.org/details/sim_railway-locomotives-and-cars_1915-04_89_4/page/n8) |
| LD p | Locomotive Dictionary 1916; page 344 (fig. 509, E6 frame) is [n351](https://archive.org/details/locomotivedictio00amer/page/n351), 402 (fig. 720, K4s gear) [n409](https://archive.org/details/locomotivedictio00amer/page/n409), 431 (fig. 849, K4s crosshead) [n438](https://archive.org/details/locomotivedictio00amer/page/n438), 440 (fig. 885, K4s side rods) [n447](https://archive.org/details/locomotivedictio00amer/page/n447), 451 (figs. 933, 934) [n458](https://archive.org/details/locomotivedictio00amer/page/n458), 468 (fig. 1000) [n475](https://archive.org/details/locomotivedictio00amer/page/n475), 473 (fig. 1022) [n480](https://archive.org/details/locomotivedictio00amer/page/n480), 573 (fig. 1410, ET brake) [n580](https://archive.org/details/locomotivedictio00amer/page/n580), 618 (fig. 1560) [n625](https://archive.org/details/locomotivedictio00amer/page/n625), 662 and 663 (figs. 1764 to 1767, P.R.R. 7,000 gal. tender) [n669](https://archive.org/details/locomotivedictio00amer/page/n669), [n670](https://archive.org/details/locomotivedictio00amer/page/n670) |
| ICC | [Locomotive inspection law, with rules, 1916](https://archive.org/details/locomotiveinspe00inspgoog) |

# Running gear
Frame, driving wheels, rods, cylinders, valve gear, both engine trucks. Worst first.

| No | Kind | Subsystem, place | What is wrong | Evidence | Sure | Weight |
|---|---|---|---|---|---|---|
| R1 | 2, 3, 4 | frame and trucks: `frame/driver and truck equaliser` (x -154 to -104, z 29 to 35), its fulcrum, `frame/cross equaliser#0` (x -150, z 19 to 29), four seats, two pairs of coil springs, `trucks/machined pad under the cross equaliser` | **The wrong spring rigging.** We have a separate lever, a bar across and coil springs behind the third driver. The railroad had none of them: the cast frame of the trailing truck is itself the equaliser. Its nose should hang in the rear spring hangers of driver 3, near x -107, both sides. Take the ten kinds out and carry the truck's two arms forward to the hangers | Printed, for this very class: "The trailing truck frame ... constitutes the trailing equalizer as well", the same truck on all three classes (J14 p 344). Shown in LD p 451 fig. 934 and p 473 fig. 1022, section C-C. The photograph (J14 p 343) shows the nose running up to driver 3. `frame.py` itself says the arrangement is assumed | high | high |
| R2 | 3, 4 | frame and trucks: hinge at x -121, `trucks/thrust washer at the hinge` z 16.9 to 17.3 and 22.6 to 23.1 | The truck eye is held between two washers with about 0.1 up and down. As the truck frame is the equaliser, it must slide on the pin: 3 in above and 3 in below. As drawn it would lift the engine's back end by the hinge pin | Printed for the E6s: "a 3 in. vertical movement top and bottom on the pin" (F14 p 66), 3 and 3 dimensioned in LD p 473. Same truck by J14 p 344. Play measured | high | high, goes with R1 |
| R3 | 3 | frame: `frame/main frame#0,#1` over the boxes, x 83, 0, -83 | The frame is 5.70 wide at every place I cut (x 0, 45, 75, 88, 100). It should be 6 wide and thicken sideways to 8 over each box. Depth of the top rail over the box, 4.5, is right: the E6 has 4 3/8. We have 25.6 sq in there, the print's sizes give about 36 | Printed for the K4s: "6 in. wide and reinforced to 8 in. over the driving boxes" (J14 p 343). That the 8 is sideways is seen in the plan of the E6 frame, 7 7/8 at the pedestal (LD p 344 fig. 509). Width measured | high | high |
| R4 | 3, 4 | drivers: `drivers/wedge bolt#0` to `#5`, x 74.8 at the front box, z 21.4 to 30.5 | **The wedge can be pulled down but not pushed up.** Nut (z 24 to 25) and lock nut are both below the binder. The hole in the binder is 1.03 across for a 0.95 bolt, so it is no thread. Nothing bears on top of the binder. The first knock lets the wedge drop. Tap the binder, or give the bolt a nut or collar above it (3.4 in are free, z 28.7 up to the wedge) | Measured. That it must work both ways is in our own note, from Fowler 1903 | high | high |
| R5 | 1 | backhead: screw reverse, bearing at x -264.7 to -268.3, y -49, z 121.5 | **No ball thrust bearings.** The whole pull of the valve gear goes into one plain screw. The E6s has a Hess-Bright ball thrust bearing on each side of the back bearing. We have a plain bush and an end collar at the front | Printed for the E6s with its drawing (F14 p 67). K4s has screw reverse too (J14 p 345); that it had the same bearing is judgement | medium high | medium |
| R6 | 3 | trucks: `trucks/engine truck axle#0,#1`, box and brass at y 16.3 to 25.5 | Journal 6.5 across but only 9.5 long, brass 8.9. Print: 6 1/2 by 12. A quarter of the bearing is missing; she would run hot | Printed for the K4s, table (J14 p 348). Measured. Listed as assumed in `trucks.py` | high | medium |
| R7 | 3 | drivers: `drivers/crown brass#*`, box y 12 to 25.6 | Driving journals are 11 by 15, our brass is 13.5 long and the box 13.6 | Diameter and length printed (J14 p 343, 348). Measured | high | medium |
| R8 | 3 | trucks: `trucks/truck brake cylinder#0`, x -240 to -254, z 6 to 17 | Trailing truck brake cylinder is 8 bore. The print of the same truck writes 12 x 10 on it. We have less than half the area | Printed LD p 473 fig. 1022; "same design of trailer truck" J14 p 344. Bore from the solid and `trucks.py` | medium high | medium |
| R9 | 1 | trucks, brakes: engine truck, x 141 to 227 | **Is there no brake on the engine truck?** The E6s has one: 8 x 12 cylinder, levers and four shoes. We have none, and no note says why. I cannot make out shoes in the photograph of No. 1737, so this is a question, not a fault | Printed for the E6s: F14 p 66, LD p 468 fig. 1000, p 618 fig. 1560. J14 names only the two 16 in driver cylinders | low that the K4s had it | medium: write the answer down |
| R10 | 3 | trucks: `trucks/trailing truck axle#0`, y 36.5 to 44 | Trailing journals 7.5 by 7.7: as short as they are thick. A trailing journal under this load is usually well longer than its diameter | Judgement; J14 prints no size. Tender journals, lighter loaded, are 5 1/2 by 10 (J14 p 348) | medium | medium |
| R11 | 3 | drivers: top of box and cellar | The box has two oilings: a grease cake pressed up from the cellar, and oil tubes with wool waste through the crown (`oil tube, copper, driven in`, `wool waste in the oil cavity`, `oil pipe to the cellar side`). A shop used one or the other; engine oil washes the grease out | Judgement. I found no printed word for the K4s boxes | medium | low to medium |
| R12 | 3 | frame: `frame/rear frame#0,#1`, x -150 to -200 | Rear bar 2.87 thick by 14. Sister engines have 3 by 15 | Printed for E6 (LD p 344) and L1s (J14 p 344), not for the K4s | medium | low |
| R13 | 3, 4 | trucks: hinge pin, x -121 | **The hinge is about 15 in too far back**: 86 in ahead of the trailing axle. On the print it stands on the line of driver 3's rear hangers, about 101 1/2 from the axle. For us that is about x -105 to -107. Goes with R1 and R2 | Hanger place printed for the E6s (LD p 473 fig. 1022); pin on that line scaled by me from its plan; same truck by J14 p 344. Ours measured | medium high | high |
| R14 | 4 | frame: `frame/driving equaliser` between drivers 1 and 2 (fulcra x 41.5) | Question. The text says the trailing springs are "equalized with that of the two rear pairs of drivers on the Mikado and Pacific types". Our chain takes in all three pairs. What then carries driver 1: springs hung to the frame, or an equaliser to the engine truck, as the L1s print shows for its leading truck? | Words printed (J14 p 344), L1s lever p 347. The photograph (p 343) does not settle it: the space between drivers 1 and 2 is dark | medium that ours is wrong | medium: decide with R1, by weights |

## Weights
**Our engine is about 21,600 lb too light, and what is missing lies at the firebox end.** No size may be changed to meet a weight. A weight only says where to look; the size needs its own source.

"E16" = Engineering, London, 1916 or 1915, listed in [sources/ENGINEERING-1916.md](../sources/ENGINEERING-1916.md). Our figures are from the solids of 13:17 on 24 December 2026. Those sections are being redrawn, so weigh again afterwards.

**What "in working order" means.** The railroad's own test plant sheets write "Weight of engine with water at 2d gage cock and normal fire" ([Locomotive Tests, 1905, n26](https://archive.org/details/locomotivetestin00penn_1/page/n26), other classes). Crew, sand and tools are not named there. The K4s pages do not define it.

| | Printed | Ours | Kind of figure |
|---|---|---|---|
| Whole engine | 308,890 | about 287,300 | printed on E16, 4 August, p. 99 |
| Engine truck | 53,640 | | same |
| Drivers 1, 2, 3 | 67,550, 67,630, 66,650 | | same |
| Trailing axle | 53,420 | | same |
| Metal and fire | | 262,000 | from the solids |
| Water, to z 147 | | 25,300 | from the solids; +1,500 to the second cock, z 148.9, is my estimate |
| Centre of gravity, x | -4.0, my working from the axle weights | about +4 | |

The missing 21,600 lb must lie on average at x -112, behind driver 3.

### Lightest first
| Part | Printed or worked | Ours | Short by | Source and sureness |
|---|---|---|---|---|
| Main frames, both sides | about 24,500 | 21,240 | 3,300 | My working from the sizes on E16, 1 September, Plate XXII. Medium high |
| Binders, six | about 3,170 | 1,082 | 2,100 | Same plate: 8 wide, 6 deep, 49 1/4 long, two of them 41. Medium high |
| Water | to the second cock | to z 147 | 1,500 | Meaning of "working order", above. Medium |
| Grate bearers | centre bearer 5 wide, four ribs, about 7 1/4 deep; doubled side bearers, carried across both ends; two cross bars | one narrow centre bearer, single side bearers | about 1,900 | The 5 is printed (E16, 18 August, p. 149), the rest scaled from Plate XVI; fewer bars, 30 for 36, taken off. Low to medium |
| Liner on the upper back plate | 3/8 thick | not found | 335 | E16, 18 August, Plate XIV. Medium |
| **Not explained** | | | **about 12,500** | Lies behind the third driver, near x -150 |

The grate, ash pan, mud ring, arch and trailing truck frame do not hold it. Ring and arch are about as deep in the prints as ours. The truck frame works out at about 5,100 lb from its printed sections (E16, 25 June 1915, figs. 55 to 62), ours is 5,765. For the pan I found no printed plate thickness; 5/16 for our 1/4 would add about 600 lb.

I found no printed weight for the bare boiler, grate, ash pan, brick arch, cab, stays or trucks, so I cannot say where the 12,500 lies. Ours, to compare when a source turns up: boiler with tubes, bare, 59,600; fire bed 3,000; grate and bearers 4,100; ash pan 2,500; arch 1,700; stays 5,900; lagging 1,800; jacket 3,700; trailing truck casting 5,800; rear deck casting 2,200.

### Moving parts, each side, lb
**Printed for the K4s itself**: [Railway Age Gazette, Mechanical Edition, March 1915, p. 111, table VI](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n6), and [p. 110, table V](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n5). Ours are from the solids at 15:20 on 24 December 2026.

| Part | Printed, K4s | Ours |
|---|---|---|
| Piston and rod, with extension and key | 520 | 551 |
| Crosshead and wrist pin | 480 | 530, look at this one |
| Lap and lead lever connector | 11 | not compared |
| Main rod: front end 365, back end 565 | 930 | 973 |
| Side rods: front pin 136, main pin 534.5, rear pin 162.5 | 833 | 802 |
| **Reciprocating, in all** (520 + 480 + 11 + 365) | **1,376** | |

For the valve gear only E6s weights are printed (E16, 29 September, p. 295): valve 119, the same on the K4s; lap and lead lever 33 1/2; radius bar 119; eccentric rod 49; return crank 44 1/2. Ours at 13:17: 111, 34, 136, 50, 57.

### Balance of the drivers
- **Printed for these engines:** 60 per cent of the reciprocating parts balanced (March 1915, p. 111). At 70 miles an hour the excess weight may press with no more than 30 per cent of the standing load (p. 110).
- **My working:** 60 per cent of 1,376 is 826 lb a side, 275 a wheel if shared equally. At 70 miles an hour that makes about 9,500 lb, 28 per cent of a standing load of 33,500. So the printed figures agree with each other, and with equal shares.
- **Equal shares** are the advice of the Master Mechanics' committee, not a printed K4s fact ([12 June 1915, p. 1292](https://archive.org/details/sim_railway-age_1915-06-12_58_24b/page/n5)). It balances in each wheel its crank pin, pin hub and share of the side rods, and in the main wheel also about half the main rod and two thirds of the eccentric arm.
- **Not found:** the weight, depth or shape of a K4s counterweight.

### Lever arms, corrected
**Drop the arm of 40 I gave from the Locomotive Dictionary.** E16, 25 June 1915, Plate XLIV, gives, forward of the trailing axle: ball of the side bearing 38, hangers at driver 3 102, driver 3 126. The frame presses with W on the ball, the hangers lift with H, the axle springs carry A. So H = 38/102 W = 0.37 W, and A = 0.63 W. The hinge pin carries no weight.

### Trailing springs, 7 in high
**Keep the print.** The height, 7 in, is printed. Sixteen leaves of 7/16 fit it. My count in LD fig. 1022 gave 19 lines, so 18 thinner leaves are possible; I am not certain. With the height fixed, more leaves would barely lower the stress.

About 100,000 lb per sq in is above what I found allowed: 80,000 with the spring solid, trailing springs reckoned with 15 per cent added (American Locomotive Company practice, [January 1909, n40](https://archive.org/details/sim_railway-locomotives-and-cars_1909-01_83_1/page/n40)). No source allows more for trailing springs. But the E6s has the same spring and almost the same load, near 97,000 by my working. So it looks like the railroad's own practice. Write the figure down as high; do not hide it.

## Lever arms and weights for proving the rigging
**First version. Where it differs from "Weights" above, the section above holds.**

**Printed for the E6s, LD p 473 fig. 1022**, inches from the trailing axle, forward unless said. J14 p 344 gives all three classes the same truck.

| What | E6s | Carried over to ours (axle x -207, driver 3 x -83) |
|---|---|---|
| Side bearing and centring slide, where the frame rests on the truck | 40; 33 each side of the middle | x -167 (ours stands near -162) |
| Driver 3's rear hangers, the nose of the truck | 102; 24 behind the driver axle; 22 each side | x -107, so arm 100 |
| Hinge pin (scaled, not written) | about 101 1/2 | x -105 to -107 (ours -121) |
| Trailing spring hangers | 22 ahead and 22 behind; 39 1/2 each side | x -185, -229 |
| Trailing axle to driver 3 | 126 | 124 |
| Hinge slide | 3 up, 3 down | the same |

**Weights.** The split between engine truck and trailing axle is not printed for the K4s.

| | Total | On drivers | Engine truck | Trailing axle | Source |
|---|---|---|---|---|---|
| K4s | 305,000 | 200,000 | together 105,000 | | J14 p 347, foot of the page |
| K4s, other book | 308,900 | 201,800 | together 107,100 | | LD fig. 66, [n179](https://archive.org/details/locomotivedictio00amer/page/n179) |
| E6s | 240,000 | 133,100 | 55,000 | 51,900 | F14 p 68 |

Limit: 65,000 lb on a pair of drivers, with 5 per cent over allowed (J14 p 343).

**Statics, my working.** The frame presses with W on the side bearing, the hangers of driver 3 hold the nose up with H, the axle springs carry A. About the axle: H x 100 = W x 40, so H = 0.40 W and A = 0.60 W, thus H = 0.67 A (E6s: 0.392, 0.608, 0.645). Test: with an assumed 44,000 lb on the trailing springs, H is 29,000 lb for both sides. Half of a driver pair's sprung load is about 26,000 to 28,000. They nearly agree, so the printed arms carry a K4s; this supports R1. The hinge pin should carry no weight.

## Decoration counted as pieces (kind 5), running gear
A mechanic counts what he can pick up. These are finish, marks or dirt. Keep the look, but as colour on the part, or count them apart. 140 pieces.

| Subsystem | Names | Pieces |
|---|---|---|
| drivers | tyre tread, polished band; outer edge; flange, rubbed face; painted line at the tyre joint; hub ring, painted line; axle end, blackened (6 each); tyre stamps; class letters | 54 |
| rods | oiled skin of the flutes 6; oil films 6; oil thrown 8; oil drops 14; stamped marks 12 | 46 |
| trucks | wheel tread run bright, turned lines, painted axle ends, date stamps, foundry and cast marks | 36 |
| trucks | `tread and flange of the rolled wheel#0..3`: a solid rolled wheel is one forging, here it is two | 4 |

Grease cakes, waste packing, babbitt, liners and tin are real material and rightly counted. The rest of the engine is counted further down.

## Followed from end to end
| Line | Result |
|---|---|
| Piston to rail | Whole. Piston, nut, rod, taper key, crosshead, wrist pin, key and wedge at both brasses, main pin, side rods with knuckle, wheels. Force reaches the rail; the only weak joint is the wedge (R4) |
| Box to frame | Broken in use at the wedge bolt (R4) |
| Frame to drawbar | Whole on the solids: frame, splice with keys, rear deck casting, pin x -275.7, drawbar, tender pin x -312.5, two safety bars |
| Springs, engine truck | Each axle gets its load: centre casting, swing links, transom, inverted leaf springs, equalisers, boxes |
| Springs, drivers 1 to 3 | Whole: front hanger to the frame, equalisers between 1 and 2, and 2 and 3 |
| Springs, driver 3 to trailing axle | A path exists, but the wrong one (R1), and the hinge is loaded by it (R2) |
| Main steam at the cylinder | Chest, ports, bushings and piston line up in the section at y -44; cocks at both ends reach the bore |

## Measured and right (do not spend time here)
Against the prints of this class: piston, a one-piece dish 26 13/16 across with two rings (M15 p 113 fig. 8); piston rod 4 1/2, bored 2 1/2, with extension shoe in its tube (figs. 9, 9A); crosshead 24 by 12 with tin faces (LD p 431); side rods 7 deep, 3 1/2 wide, knuckle 14 1/2 behind the main pin, bushes and pressed collars (LD p 440); main rod 8 1/4 to 7 3/4 deep (J14 p 343); eccentric rod 53, radius bar 88 7/8, lifted 14 ahead of the block, lifting link 13, union link 14 1/32 (LD p 402); valve crosshead (A15 p 163); axles bored 3 in.

# Brakes, boiler, cab, front end, tender
Same rules, same columns, worst first.

| No | Kind | Subsystem, place | What is wrong | Evidence | Sure | Weight |
|---|---|---|---|---|---|---|
| B1 | 1, 4 | brakes and backhead: `brakes/signal pipe` (y -17, z 26), `brakes/signal valve branch pipe` | **The train signal has no air.** Its pipe has one branch, to the whistle valve in the cab. Nothing joins it to the main reservoir, so it can never be charged and the whistle never sounds. Missing: reducing valve (about 45 lb), then strainer and check valve with its choke, then a pipe into the signal line | Supply through a reducing valve at about 45 lb: LD n137, "Train Air Signal Apparatus". Strainer and check valve: LD n15; both drawn in LD p 573 fig. 1410. On our solids I followed every tee | high | high |
| B2 | 1, 4 | backhead: `backhead/independent supply pipe`, tee at x -266.5, y -41, z 104.8 | **The independent brake valve is fed straight from the main reservoir.** A reducing valve belongs between. One valve can serve this and B1 | LD p 573 fig. 1410 draws the reducing valve; LD n110, "Reducing Valve Pipe ... connects the reducing valve with the independent brake valve" | high | high |
| B3 | 1 | brakes: `brakes/distributing valve body` (x -137 to -128, y -60, z 76 to 83) | No safety valve on the distributing valve. Without it nothing limits the engine's brake cylinders | LD n116: "attached to the distributing valve which limits locomotive brake cylinder pressure in service application to 68 lbs." | high | medium |
| B4 | 1 | tendertrucks: `hanging step tread#0..3`, x -320.7 and -658.7, z 17.7 | **Tender steps are smaller than the law allows.** Front treads 10.9 by 8.6, rear 8.9 by 8.6. The lowest tread must be at least 8 by 12 | ICC, safety appliance order of 13 March 1911, road engines, sill steps. Measured | high | medium |
| B5 | 1 | cab: inside wall or back of the boiler | No inspection report under glass. The law wants a copy of Form 1 or 3 "under glass in a conspicuous place in the cab". `backhead/number card` bears only 1737; it could become the form, 6 by 9 | ICC rule 52, size in the rule after it | high | medium |
| B6 | 1 | brakes, trucks: `brakes/trailing truck brake pipe`, x -257 to -30 | No cut-out cock, with choke, in the pipe to the truck brake. If that hose bursts, all brakes on the engine bleed off | Drawn in LD p 573 fig. 1410; reason in LD n41 | high | medium |
| B7 | 1 | boiler: `boiler/steam dome` | The boiler's number is not stamped on the dome | ICC rule 33 | high | low |
| B8 | 3 | tendertrucks: `end handhold#0,#1`, y 23 to 42, z 45 | Outer end is 16.2 in from the side of the sill (y 58), and more from the tank. 16 is the most allowed. Move both about 4 in outward, as the railroad's own print has them | ICC, rear-end handholds; LD p 662 fig. 1766. Measured | medium high | low |
| B9 | 1 | tendertrucks: brake cylinder and triple valve, x -503 to -466, y 39 to 54 | The railroad's print for this size of tender shows a high-speed reducing valve and a double check valve at the cylinder, and a third pipe, 3/4 in, "for E.T. equipment". We have none. Without the third pipe the independent valve cannot work the tender brake | LD p 662, 663 figs. 1765, 1767. Whether No. 1737 had the ET brake is not printed; the model assumes it | medium | medium: choose one system and write it down |
| B10 | 4 | backhead: `gauge steam pipe`, from the turret on the roof at y -5.4 | The steam gauge gets its steam from the turret, through a valve. The rule says its pipe "shall enter the boiler direct" | ICC rule 29. If the turret counts as boiler, it passes; the valve still lets a man shut off his gauge by mistake | medium | low to medium |
| B11 | 3 | backhead: `equalizing reservoir`, 5.1 across, 8.8 long | Looks too small beside the brake valve; the brake would grab in service | Judgement; I found no printed size | low to medium | low |
| B12 | 5 | mountings and smokebox: `pipe to the stack, right side`, `pipe behind the stack` with clips and unions | Some fifty to sixty pieces for a pipe nobody can name. It is on the photograph, so keep it, but say "use unknown" on its label | Photograph, J14 p 343. I do not know its use either | high that it is unknown | low |
| B13 | 5 | frontend: `slanting hand lever` with quadrant and latch, x -99 to -79, y -55.6 | A lever that works nothing. The photograph shows a slanting object, not a lever | `frontend.py` says its use is assumed | high | low |
| B14 | 1 | mountings, tender: marker lamp brackets | Question. Brackets and spigots, but no lamps, and nothing says why. By day in a builder's picture that is right | Judgement | low | low |
| B15 | 1 | backhead: `sight feed glass#0..4` | Question. The rule wants shields on lubricator glasses. If these are thick bull's-eyes, screwed in, say so; if tubes, shield them. The level glass has its guard | ICC rule 41; bull's-eye type in LD p 542 | low | low |

## Decoration counted as pieces, rest of the engine
4,335 pieces; with the running gear 4,475, more than a tenth of all we count. Not one is a part.

| Subsystem | What | Pieces |
|---|---|---|
| firebox | burning coal, dark coal, clinker, ash, scale | 3,113 |
| firebox | paint on the side sheets | 2 |
| tender | lumps of coal | 444 |
| tender | gold lines, letters, numbers | 252 |
| cab | raised pattern of floor, apron and step plates, each stud a piece | 349 |
| cab | gold lines, numbers, raised letters | 14 |
| tendertrucks | raised marks, painted lines, wheel treads | 116 |
| backhead | gauge figures and marks, flames, water in the glass, oil drops | 24 |
| mountings, smokebox, boiler | flame, lime, oil, sand, cinders, figures, tread ribs | 21 |

## Followed from end to end, second part
| Line | Result |
|---|---|
| Air, pump to brake valve | Whole: strainer, pump, radiating pipe, left reservoir, crossover, right reservoir, cab, feed valve |
| Brake pipe | Whole from front hose to rear hose, with dirt collector and cock to the distributing valve |
| Engine brake cylinders | Whole to both 16 in cylinders and the trailing truck; B3 and B6 missing |
| Independent brake | Unregulated (B2) |
| Signal | Broken (B1) |
| Tender brake | Whole for the train brake: strainer tee, triple valve, 14 by 33 reservoir, 12 in cylinder, rods, 8 shoes; see B9 |
| Feed water | Whole: tank valve, strainer, hose, pipe, injector, double check valve, pipe inside the boiler |
| Steam, exhaust, blower, drains | All kinds of part are there: throttle, dry pipe, header, flues, steam pipes, exhaust stand, blower ring, cocks. I judged from list and sections, not every joint |
| Oil and sand | Five feeds: two chests, two cylinders, pump. Sand to drivers 1 and 2 on both sides |

## Measured and right, second part
Front end laid out as the L1s print (J14 p 346): table plate, slanted netting, petticoat, damper with weight and cylinder, nozzle with four projections. Tell-tale holes in the staybolts; three gauge cocks, the lowest 3 in or more above the crown (small margin: 145.9 against about 142); glass with guard, lamp and drain; two safety valves; hopper doors worked from the side; uncoupling levers over 7/8 thick; two pilot steps large enough; tender wheels 36, reservoir and cylinder as LD p 663.

# State of the rows
Owners do not close their own rows. I look at the solid and close it here. All rows were gone through on 24 December 2026 on the solids of the round of 17:41 UTC (my copy of `dense/out`, 17:45), by sections, bounding boxes and touching faces. Of 29 rows: 26 closed (four of them by their note), 1 open, 2 judged otherwise.

| Row | State | What I measured |
|---|---|---|
| R1 | closed | truck frame is one casting from x -250.8 to -100.8; its hooks at x -107, y 21.5, hang in four links to driver 3; lever, cross bar and coil springs are gone |
| R2 | closed | eye with its rings z 28.12 to 31.08 between jaws at 24.85 and 34.35: 3.27 up and 3.27 down (printed 3 for the sister class) |
| R3 | closed | 8.0 wide by 5.75 deep over the three boxes, 6.0 by 6.13 between |
| R4 | closed | upper nut at z 28.6 to 29.4 bears on top of the binder (28.6), nut and lock nut below it |
| R5 | closed | 36 balls in two bearings, x -253.8 and -248.4, one each side of the bearing block at -251.1 |
| R6 | closed | journal 6.5, collar to collar 12; brass 12.0 long |
| R7 | closed | box 15.0, crown brass 14.9, axle 11.0 |
| R8 | closed | truck brake cylinder bored 12.0 |
| R9 | judged otherwise | no brake on the engine truck. Chassis decided: neither the elevation nor the text of 1916 shows one on the K4s. The reason stands in `trucks.py`. I agree |
| R10 | closed | trailing journal 6.5 across, about 11.5 between the shoulders at y 33.3 and 44.9. The brass, after the sister class, bears on 9.6 of it |
| R11 | withdrawn | I was wrong |
| R12 | closed | rear bar 3.0 by 15.0 |
| R13 | closed | hinge pin at x -107.0 |
| R14 | closed | driver 1 hangs on a cross beam at x 107 and a long equaliser to the truck centre at x 184; no fixed lug is left at x 106 |
| B1 | closed | reducing valve, cut-out cock, strainer, check valve, choke, then the signal pipe: every joint touches the next |
| B2 | closed | the independent valve is fed from the reducing valve |
| B3 | closed | safety valve stands on the distributing valve. The place of the whole valve is a new question, W1 |
| B4 | closed | treads 12.0 by 8.6 |
| B5 | closed | form with frame and glass at x -259, y 31.6, z 86.6 |
| B6 | closed | cut-out cock and choke at x -31.9, y 16.2, joined into the truck brake pipe |
| B7 | closed | no number on the dome; the note now says why, the number is not known |
| B8 | closed | outer ends at y 45.8, 12.2 from the side of the sill |
| B9 | closed | third pipe runs into the cap of the double check valve; that valve and the reducing valve both join the cylinder head |
| B10 | closed | own nipple through the back head at z 154.1, above the glass top at 152.8 |
| B11 | closed by its note | still small, and the note says so and that no size is printed |
| B12 | closed by its note | "use unknown" stands in the title |
| B13 | closed | the lever is gone |
| B14 | closed by its note | it says why no lamps are drawn |
| B15 | closed by its note | thick bull's-eyes |

# Where is the ...?
Asked on 24 December 2026, standing beside her with the plates of 1916, the Locomotive Dictionary and the piping diagram of the No. 6 ET brake. Whether No. 1737 had this very brake is not printed; the model says she has, so it must be whole. Six, gravest first.

Sources: **ET** = Westinghouse E-T Air Brake Pocket Book, 1909, fig. 1, the piping diagram ([n21](https://archive.org/details/westinghouseetai00woodrich/page/n21), [n22](https://archive.org/details/westinghouseetai00woodrich/page/n22)); its p. 21 ([n24](https://archive.org/details/westinghouseetai00woodrich/page/n24)), p. 182 ([n237](https://archive.org/details/westinghouseetai00woodrich/page/n237)). **LD** = Locomotive Dictionary 1916, brake instructions, p. 3. **P66** = the photograph of No. 1737 as LD fig. 66, p. 176 ([n179](https://archive.org/details/locomotivedictio00amer/page/n179)), the sharpest print of it I found.

| No | Where is the ... | What I see | Source | Sure | Weight | Owner |
|---|---|---|---|---|---|---|
| W1 | distributing valve on the photograph? | Ours hangs under the right board at x -137 to -121, z 73 to 85, and stands out to y -63, past the board's edge. The reservoir beside it is in full light on the photograph; at our valve's place there is nothing. So it was elsewhere on her. Where, I found nowhere | P66, and the same in the prints of 1914 and Engineering 1916; our place is called assumed in `brakes.py` | high that it was not there | high: anyone with the photograph sees it | airman |
| W2 | double-heading cock? | The brake pipe runs from the brake valve down to its tee at z 25 without a cock. The man on a second engine cannot give up the train brake. 1 in cock, directly under the brake valve | ET fig. 1 and p. 21; LD rule 10 | high | high | joints above the floor, airman below |
| W3 | cut-out cock of the driver brake cylinders? | Tender and truck have theirs, the two big cylinders none. One burst joint there and the whole engine brake is lost. 3/4 in cock in their common branch | ET fig. 1; LD rule 9 | high | high | airman |
| W4 | second head of the pump governor? | Ours has one head and one air pipe. The ET set has two: one for the greatest pressure, one for the excess over the feed valve pipe, with its own small pipes | ET fig. 1 ("SF-4 pump governor") and p. 20 | high | medium | airman |
| W5 | dead engine fixture? | None. Strainer, check valve and 3/8 in cut-out cock between brake pipe and main reservoir pipe, so that she still brakes when towed | ET fig. 1; LD rule 11 | high | medium | airman |
| W6 | black hand of the small air gauge? | It has one hand, for the brake cylinders. The second shows the brake pipe, taken from a tee below the cock of W2 | ET fig. 1 and p. 182 | high | medium | joints |

### Looked at again, 24 December, after the airman's change

Solids of 18:58 UTC. Touching faces, sections and pictures were checked. The line test had not run, so W1, W3, W4 and W5 stay open.

| No | What stands there now | What is left |
|---|---|---|
| W1 | Moved to the left, under the board behind the reservoir: x -138 to -120, z 73 to 85, out to y 63. It hangs by two brackets; all five pipes and the safety valve touch it. The right side now agrees with the photograph. The place is still assumed, and the note says so | the line test |
| W3 | 3/4 in cock at x 41.5, after the tee to truck and tender and before the tee to the two big cylinders, as printed. Its port is open and the handle lies across the pipe, which is right | the line test. My judgement: the handle stands straight up, and if shaking drops it the drivers lose their brake. It cannot hang down, the cross-tie is in the way. Better the key upright and the handle level, across the pipe |
| W4 | Second head beside the first; feed valve pipe into the spring box, brake valve pipe under the diaphragm. As printed | the line test, with the way from the second head into the governor |
| W5 | Brake pipe, cock, strainer, check valve, narrow hole, main reservoir pipe, in the printed order. The check valve opens toward the reservoir | **The cock stands open.** On an engine under steam it is kept closed, and opened only when she is towed dead (S1, S2). Turn key and handle a quarter; test the line with it open, then show it closed |
| W7, new | The two older cocks on the distributing valve's own pipes, `reservoir cut-out cock` (x -113) and `brake branch cut-out cock` (x -49), have a clear bore, but the plug is a stub in the side that never crosses it. They cannot shut. Their handles lie along the pipe, which means shut (S3, S4) | airman, medium: use the same cock as W3, handle across the pipe |

S1 = ET, text to fig. 46, p. 169 to 172: the cock "should be left closed". S2 = [The Westinghouse Air Brake System, 1915](https://archive.org/details/westinghouseairb01chic), text to fig. 92: "kept closed except under the conditions just mentioned". S3 = [Air Brake Catechism, 1910](https://archive.org/details/airbrakecatechis00cong), p. 132 and 133, question 70: all handles but those of angle cocks stand crosswise when open. S4 = [The Westinghouse Automatic and Straight Air-Brake, 1920](https://archive.org/details/westinghouseauto00deal), p. 323 or next, "Cocks": the same for cut-out cocks. S1 to S4 were read in the archive's text, not on the page image.

### Third look, 24 December, 20:03 to 21:00 UTC: W1, W3, W4, W5 and W7 closed

On the solids as drawn (`dense/raw`), before the bolt holes of the fit-up. I ran the cock test and the lines of these rows myself, without planted faults; the airman reports all 31 lines good and every planted fault seen.

| No | State | Why |
|---|---|---|
| W1 | closed | lines from the reservoir, to the brake cylinders, release and application pipe all reach the valve. Its place stays assumed |
| W3 | closed | the line goes through the cock to both big cylinders; the cock opens and shuts. The upright handle stays by decision of the lead; the worry is in the note as our judgement |
| W4 | closed | both pipes reach the second head, and the second head now reaches a piston. Form of the piston assumed, the steam valve on its rod is not drawn; the note says both |
| W5 | closed | the cock is drawn shut, handle along the pipe; with it opened the line reaches the strainer |
| W7 | closed | both cocks have a key across the bore, open and shut, handle across the pipe |
| W8, new | open, airman, medium | **The angle cocks at the two free ends stand open:** front of the engine, brake pipe and signal pipe (x 279), and rear of the tender, both (x -662). Nothing is coupled there. Air would blow out of the free hoses, and the brake pipe could not be charged |

W8, source: [Air Brakes, 1918](https://archive.org/details/airbrakesuptodat00ludy), p. 168: all angle cocks open "except the one at the rear end of the last car"; p. 170: not to be opened at the head end while the locomotive is detached. That the front cock of a leading engine must be shut follows from the same reason; that step is mine. At the tender's rear the cocks are open only with a train behind her. So: front pair shut in any case, rear pair shut as she stands alone, and the cock test should expect it. Read in the archive's text, not on the page image.

### Fourth look, 24 December, solids of 20:13 UTC: W2 and W6 closed, W3 open again, W9 new

| No | State | Why |
|---|---|---|
| W2 | closed | cock in the brake pipe under the brake valve and above the gauge tee, handle level across the pipe, as ET fig. 1 draws it. The cock test passes it: opens, shuts, stands open |
| W6 | closed | the small gauge has a black hand; its pipe runs from the tee below the W2 cock to the gauge's own stem. The way from the brake pipe through the tee into the pipe is open by section; the whole pipe has no line test |
| W3 | **open again**, airman and lead, medium | I called the upright handle my own worry. It is printed. ET fig. 1, notes on the diagram: "Position of all cut out cocks should be such as to prevent handle being jarred into a closed position". The same figure draws this cock's handle hanging down. Ours stands up and would fall to shut. Turn it so that it cannot, or say in the note that we depart from the print |
| W9, new | open, joints and airman, medium | **The red hand of the small gauge has no brake cylinder air.** Its pipe starts at the engineer's brake valve stand (x -257.4, y -30.9, z 111.8). ET fig. 1 and p. 30 take it from the brake cylinder pipe, and the brake valve has no connection to that pipe. Run a 3/8 in pipe up from the brake cylinder pipe, or state it as a limit in the note |

W8 has better proof now: ET fig. 1 draws the cock at the front of the engine with its handle along the pipe, which on a cut-out cock is shut, and the hose hung up in a dummy coupling on a chain.


### Fifth look, 24 December, solids of 20:42 and 20:44 UTC: W3, W8, W9 and B7 closed

| No | State | Why |
|---|---|---|
| W3 | closed | the cock is turned: key upright, handle level (z 62.7 to 63.0), so shaking cannot drop it to shut. The rule is printed in ET fig. 1; the note says so and says that the maker lets the handle hang |
| W8 | closed | all four angle cocks at the free ends are shut (x 279 and x -662); cock test 27 good, 0 faults, run by me without planted faults |
| W9 | closed as a stated limit | the pipe stays as it is; the note on the gauge pipes and `dense/LIMITS.md` say it. The gauge's own note does not yet: see N66 below |
| B7 | closed | the note on the dome says the number is left off because it is not known |

No row W is open now.


## Three things on the photograph
**The upright under the right board, x -114.** Seen on P66: under the board two edges spread upward like a V; below them a bright spot, a dark band, then a straight stem down to z 70. A level line comes from under the cab and ends in a square corner at the foot of the stem; about 10 in behind the corner a small knob hangs under that line. The stem looks wider than the line. In the Engineering print the background there is retouched. On sister engines: E6s No. 460 (later photograph, no jacket) has several curved arms hanging from the board to the foot of the firebox; the E6s of LD fig. 56 has a pipe on short hangers under the board; the L1s print is too dark. K4s No. 3750, in later dress, has rods or pipes there but not this piece. LD fig. 1106 shows the board of the E6 on numbered brackets with bolts in pairs, one bracket ahead of the cab and the next by the firebox front.
*My judgement:* a bracket of the running board, a flat bar with a spread palm bolted under the board, and at its foot it carries the level pipe, which turns inward behind it to the reservoir. That fits the V, the width and the knob, a drain or a clamp. About three to one against the lever of a blow-off cock; I see no pin or jaw. It is not proved. Note that we use this one line twice: for the main reservoir pipe in `brakes.py` and for the blow-off rod in `mountings.py`. It can only be one of them, and I say the pipe.

**The slanting object at x -98 to -81.** On P66 a light band with a dark wedge ahead of it. On the bare K4s No. 3750 the front edge of the firebox wrapper leans forward at just this place, with a deep recess before it. *My judgement:* it is the front edge of the firebox jacket and its shadow, not a separate piece.

**The upright box ahead of the cab.** Drawn in Engineering, 4 August 1916, p. 98, fig. 2: the front of the screw reverse stands in it. We have it.

# Print readings checked by a second pair of eyes
24 December 2026. I read the enlarged plates again, against the owners' numbers.

| Owner | Compared | Result |
|---|---|---|
| fitter | `print1916-fitter.tsv`, 28 of the rows marked "figure" | Two wrong, both on fig. 74: injector water pipes 24 1/4, not 24 3/4; injector centre 22 3/4, not 22 7/8. Rows marked "scaled" not checked |
| motion | valve gear and planes in `machine.json`, plate XXVI | All figures right. The reach rod has two printed ends: 48.625 at the arm (E16, 4 August, p. 98, fig. 4: 4 ft 0 5/8; motion found it) and 49.0 at the screw (fig. 173) |
| boilermaker | notes in `boiler.py`, `firebox.py`, `smokebox.py`, plates XIV and XVII, fig. 43 | One likely wrong: half width at the turn of the crown behind, 26 3/4, not 26 1/4 |
| chassis | frame bars in `layout.py`, plate XXII | Low bar in doubt: 34 1/4 is the top of a raised pad; the bar lies about 1/2 lower. Between the drivers the top bar is 6 1/8 deep, not 5 3/4 |
| cylinders | front head in `cylinders.py`, fig. 123 | All five figures right |
| boilermaker | grate and ash pan in `firebox.py`, E16, 18 August, p. 149 and Plate XVI | Seven wrong. Bars 17 places at 7, not 18 at 6; ten fingers an edge, not seven; drop grate about 4 ft from the front, not at the front end; centre bearer 5 wide, not 1.9; side bearers double, not single; two cross bars missing; ash pan one trough with both hoppers ahead of the trailing axle, not one behind it |
| boilermaker | brick arch, same number, p. 149, fig. 39 | In doubt, scaled: seven rows, about 71 long, not nine rows, 81 |
| boilermaker | roof at the dome course joint, E16, 18 August, Plate XIV, figs. 9 to 11, read without his numbers | The plan (fig. 11) has one more cross row of crown stays than the section (fig. 10): about 5.5 behind the front edge of the roof sheet, about 2.9 behind the rear rivets. Scaled, about 0.3 either way. The photograph (fig. 9) agrees. Ends of the crown stays: not printed |
| airman | `brakes.py`, `tendertrucks.py` against the Locomotive Dictionary 1916 and Railway Age Gazette, Mech. Ed., July 1914 | Wrong: the tender lacks the 3/4 in pipe for E-T equipment and the double check valve (LD figs. 1765, 1767); rear strap 39 7/8, not 40 3/4 (fig. 1763); two notes name their source wrongly. In doubt: place of the hand brake, size of the truck brake cock and choke, pipe sizes. All other printed sizes I compared are right |
| chassis | trailing truck brake cylinder in `trucks.py` | In doubt: 12 x 10 is printed for the E6s (LD p. 473, fig. 1022); ours is 8, assumed |

Boilermaker, chassis, motion and airman had no table of their own, so I compared the numbers in their scripts between 13:17 and 13:35. The owners may have changed them since.

## Driving wheels edge-on
Inches from the engine's centre line. "Scaled" means measured on the print; the error is my estimate.

| What | K4s | Kind | Where |
|---|---|---|---|
| Tyre with flange | 26 11/16 to 32 3/16, so 5 1/2 wide | printed: 18 + 6 + 2 11/16 + 5 1/2 | Engineering, 29 September 1916, [plate XXVI](https://archive.org/details/sim_engineering_1916-09-29_102_2648/page/n16), fig. 170 |
| Tyre of driver 1 | 26.7 to 32.2, flange to 28.0 | scaled, ±0.15; agrees with the printed sum | same, fig. 169 |
| **Tyre of the main driver** | **26.55 to 33.5, about 7 wide, no flange drawn** | scaled, ±0.15 | same, fig. 169 |
| Outermost face of the wheel, a ring about 17 across round the axle | 34.1 to 34.4 | scaled, ±0.3 | Engineering, 4 August 1916, [p. 98](https://archive.org/details/sim_engineering_1916-08-04_102_2640/page/n5), fig. 4 |
| Main crank pin, shoulder to inner end | 35.1 to 27.9, about 9.4 thick | scaled, ±0.15; thickness ±0.3 | fig. 169 |
| Front crank pin, shoulder to inner end | 35.5 to 27.7, about 6.0 thick | scaled, ±0.2 | fig. 169 |
| Side rod bearings, diameter x length | front and back 6 x 4 3/4, main 9 x 6 | printed | Railway Age Gazette, Mechanical Edition, March 1915, [p. 115](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n10), fig. 12 |

Not found for the K4s or E6s: a section through a driving wheel, the inner face of the hub, the shape of the spokes from the edge, the rear crank pin in the wheel. Fig. 170 shows a flanged wheel in outline and does not say which one. The E6s plan (February 1914, [p. 68](https://archive.org/details/sim_railway-locomotives-and-cars_1914-02_88_2/page/n11)) has flanges on both drivers.

## Steel and its strength
Pounds per square inch. All printed; I add nothing to the figures. Leaf numbers are in the links.

### Printed for the K4s
| Part | Steel | Tensile | Elastic limit | Elongation in 2 in | Source |
|---|---|---|---|---|---|
| Main and side rods, piston rod, pins, valve motion | silico-manganese carbon steel, 0.50 carbon, heat-treated | 85,000 | 50,000 | 20 % | Railway Age Gazette, Mechanical Edition, March 1915, [p. 111](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n6), text on E6s and K4s together |
| Crosshead | cast steel, electric furnace, 0.40 carbon | 70,000 to 80,000 | not printed | 12 to 25 % | same page, E6s and K4s together |
| Piston | rolled open-hearth carbon steel | not printed | not printed | not printed | same page |
| Main frame | cast steel, 0.22 to 0.35 carbon, reheated and cooled slowly | at least 50,000 | at least 0.4 of tensile, so 20,000 | at least 20 % | Engineering, 1 September 1916, [p. 196](https://archive.org/details/sim_engineering_1916-09-01_102_2644/page/n9), K4s and L1s |
| Guides | forged steel | not printed | not printed | not printed | same page |
| Guide yoke | steel casting | not printed for the yoke | not printed | not printed | same page |
| Driving axles, crank pins, piston rods | heat-treated steel | no figure here | | | July 1914, [p. 343](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n4) and the next page |
| Trailing truck frame, which is the trailing equaliser | one steel casting | not printed | not printed | not printed | July 1914, [p. 344](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n5), said of K4s and L1s |

### The road's own rules
| What | Figures | Source |
|---|---|---|
| Quenched and tempered carbon steel forgings, minimum, by outside size | to 4 in: 90,000 tensile, 55,000 elastic. Over 4 to 7 in, and over 7 to 10 in: 85,000 and 50,000 | Engineering, 29 September 1916, [p. 295](https://archive.org/details/sim_engineering_1916-09-29_102_2648/page/n4), table III. For axles, crank pins, rods, piston rods |
| Annealed carbon steel forgings, minimum, to 20 in | 80,000 tensile, yield point half of it | same page, table II |
| Three tests from a damaged E6s main crank pin | elastic limit 60,440, 66,620, 66,150; tensile 98,310, 112,470, 112,730 | same page |

Table III stops at 10 in. The K4s axle is 11 in at the journal, so the table does not cover it.

### Working stresses given by the road's engineer of tests, January 1915
General advice, no class named: [p. 13](https://archive.org/details/sim_railway-locomotives-and-cars_1915-01_89_1/page/n12). A note allows up to 20 % more.

| Part, quenched and tempered 0.52 carbon steel | Tension or compression | Bending |
|---|---|---|
| Main and side rods | 10,000 | 14,000 |
| Piston rods | 10,000 | not given |
| Driving axles, bending and torsion together in starting | | 20,000 |
| Crank pins | | 16,000 |
| Cast steel, annealed 0.28 carbon | 8,000 (tension) | not given |
| Cast steel, quenched and tempered 0.28 carbon | 10,000 (tension) | not given |

The K4s goes past these in places by her own printed stresses: side rod end eye 31,700 in bending ([p. 115](https://archive.org/details/sim_railway-locomotives-and-cars_1915-03_89_3/page/n10)).

### General specification of the time
American Society for Testing Materials, steel castings, adopted 1905 ([year-book](https://archive.org/details/yearbook03goog)): soft 60,000 tensile, 27,000 yield, 22 %; medium 70,000, 31,500, 18 %; hard 85,000, 38,250, 15 %. Read from the text file, not from the page image.

### Not found
- Equalisers other than the trailing truck frame: no material and no strength.
- Elastic limit of the crosshead; any figure for guides and yoke.
- How the K4s side rod bushing was kept from turning: no word, and nothing on fig. 12. Another road, the Great Northern at St. Paul, put "a keeper screw" in all rods for this (Railway Mechanical Engineer, July 1917).

# The notes of the parts

Read on 24 December: all 736 notes in 16 sections. `check.py`: every name of a piece has a note, 0 errors. Numbers in brackets are places in the section's file, counted from 0. The notes were being edited while I read; go by the title.

How the sources were tried: a script opened the text of every link that goes to a page, and looked there for every number of two digits or more in the note's words. Numbers given as printed were found, except in the rows below; a number found is not yet a claim proved. For about 35 notes, spread over the sections and weighted to the working parts, I read the passage itself against the note. Figures on plates have no text and were not read again; 30 links go to a whole book or to page pictures and were not tried. Whether an old way of working is told right is my judgement as a mechanic, except where a page is named.

## All owners
| No | Weight | What is wrong |
|---|---|---|
| N-A | high | **Inspection is missing.** The notes should follow the making from raw stock to inspection. By a word search, 656 of 736 notes name no test, gauge or trial of the finished part, and most tell one step only. Boiler 35 of 43, firebox 46/49, smokebox 41/42, rods 35/38, valvegear 30/34, cylinders 40/48, drivers 31/31, frame 26/26, trucks 34/34, brakes 54/62, tendertrucks 74/81, mountings 40/45, frontend 32/35, tender 40/48, cab 39/39, backhead 59/81. **Cured the same evening:** `dense/notes/inspection.json` has a line for each of the 736 notes; 120 came from the owner of rods, cylinders and valve gear, the rest are mine. Figures stand only where a source gives them, mostly the federal rules; all else is usual shop practice as I judge it, and nobody has checked my lines yet |
| N-B | medium | **The page can say "This is in print" over a size we assumed.** 98 notes have basis "published" and a size that begins "Assumed"; the basis there speaks of the words. One line in the page cures all: the basis is about the text, the size is told apart. `page/src/ui.js`, "says who" |

What printed pages give for N-A, all already cited in the notes: two test pieces from every boiler sheet; cold water test, then steam test, before the lagging goes on (Machinery No. 84, p. 13); safety valves set with two gauges that agree within 3 pounds (rule 36); a line stretched through the cylinder bore to square the frame (No. 84, p. 13); shoe faces to about .010 inch (No. 84, p. 17); crank pins tried for quarter and stroke (Railway Age Gazette, August 1915, p. 421).

## Boilermaker: boiler, firebox, smokebox
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N10 | high | boiler Safety valves [28] | "What goes wrong" gives only the coal lost. Stuck shut, the pressure climbs until the boiler gives way. That must stand there |
| N11 | high | boiler Blow-off cock [35] | **The source does not say it.** The 15 pounds of coal a minute on p. 278 are for safety valves blowing, not for this cock. Without the cock the mud stays and bakes on; stuck open, it empties the boiler |
| N12 | high | boiler Barrel courses [1] | Making tells of the test strips only. Not planed at the edges, punched, rolled, riveted, caulked, tried with water |
| N13 | medium | smokebox The four teeth [18] | "Held by studs. Assumed." is printed: "machined to size and fastened in place with studs" (April 1915, p. 198). Drop forging and welding were for "the future". Say that ours are the first kind |
| N14 | medium | smokebox Pipe behind the stack [41] | Fails says "the damper cylinder gets no steam", but the note thinks it carries used steam away and does not know its use |
| N15 | medium | boiler [22], [34]; firebox [21], [32]; smokebox [25] | Basis "measured", so the page says somebody measured it; the size says "Assumed". Make them assumed |
| N16 | medium | firebox Mud ring [8] | Fails gives a count of rivets, no fault. A leaking ring lets water and mud into the ash pan and eats the sheets thin |
| N17 | low | boiler Dome cap [7] | Fails says when it came off, not what goes wrong: its joint blows, or studs let go |
| N18 | low | boiler Rivets [3], [4], Lagging [9], [16]; smokebox Blower jets [19] | Making tells of the hole, the wires or the day, not of the part: rivet headed from bar and closed hot; magnesia blocks moulded |

## Motion: rods, valvegear, cylinders
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N20 | high | cylinders Cylinder and half saddle [0] | The biggest casting on the engine, and making tells only of chipping the seat. No pattern, mould, pouring, boring, planing or water test |
| N21 | high | rods Main rod [0] | Making is "heat-treated steel" and the weight of another engine's forging. Forging, milling the flutes, boring, slotting the open end are not told |
| N22 | medium | cylinders Cylinder cock [29] | Fails is a piece of advice. With the cock shut or choked, water is caught before the piston and breaks the head |
| N23 | medium | cylinders Lining [8], Piston [37]; valvegear Side plates [7], Pins [14] | Making gives one trait, not the way: lining cast, bored, pressed in, bored again; piston rolled, turned, bored for the rod; plates and pins not at all |
| N24 | low | rods Key for the small end [10] | Fails is advice for setting it. If the key slacks, the brasses pound |
| N25 | low | cylinders [0], [3] 117,000 lb, [12], [37] 115,000 lb; rods [0] 114,000 lb | One and the same push with three figures. My sum: 27 inch bore at 205 lb is 117,400 with no rod taken off, about 114,000 with a 4 1/2 inch rod taken off. Give one, or say why they differ |

## Chassis: drivers, frame, trucks
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N30 | medium | drivers Axle key [13] | Making tells how the wheel is pressed on, not how the key is made: planed from bar, fitted to both keyways |
| N31 | medium | trucks Trailing axle box [24] | Fails is a count of hot boxes on freight cars and their cost. Say what happens here: dry packing, hot journal, brass melts, journal can break off |
| N32 | medium | drivers Main crank pin [8] | Fails is a count of accidents. Broken, the rod comes adrift and flails |
| N33 | medium | drivers Tyre [0], Shoe [28] | Making tells of fitting only. Tyre: rolled ring, bored to its shrinkage, then heated. Shoe: cast iron, planed |
| N34 | low | drivers Cellar [24]; frame Saddle on the axle box [19] | Fails tells what else men used it for, not what goes wrong: cellar lost, journal runs dry; saddle crooked, it leans on the frame |

## Airman: brakes, tendertrucks
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N40 | medium | brakes Air pump, steam end [15] | Fails is advice on starting. Without the pump there is no air and the train may not leave |
| N41 | low | tendertrucks Tender axle box [6], Tender wheel [18] | Fails gives a story and a number, not the consequence: hot journal; cracked wheel or broken rail |
| N42 | low | brakes [15], [16], [27], [29] | Handbook of 1913 cited as "section on…" or "tables of…" without page. The 40,000 cubic inches of [29] are in it |

## Fitter: mountings, frontend, tender
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N50 | **grave** | mountings Air to the cylinder cocks [34] | **Turned round.** It says air opens the cocks and without it they stay shut. On this engine air shuts them and a spring opens them (cylinders [31], [32]; brakes [48]). A man who believes it has it wrong at the moment water breaks heads |
| N51 | medium | frontend [29], [30], [34] | No word on what goes wrong without them: angle under the board, hanger under the right board, box at the cab front |
| N52 | medium | frontend Front deck [18] | Making says how we measured its height. That belongs to the size; plate, buttons, drilling are missing |
| N53 | low | mountings Whistle bell [13] | Five chambers of different lengths, says the note; "partitions of three lengths", says the making. The drawing has five |
| N54 | low | mountings Headlight [0] | Fails tells of covering it on a siding. Out, nobody on the line sees her come |

## Joints: cab, backhead
| No | Weight | Note | What is wrong |
|---|---|---|---|
| N60 | **grave** | backhead Cylinder cock lever [77] | **Turned round**, as N50: "It sends air to open small taps". It lets the air go to open them |
| N66 | high | backhead Brake cylinder gauge [22] | Says the red hand shows how hard the engine's brakes press. On ours it does not; [25] says so, this one must too. In `dense/LIMITS.md` two lines tell it, and they disagree: "starts at the stand of the brake valve" and "has no pipe behind it" |
| N61 | medium | backhead Water gauge [30], Washout plugs [74], Arch tube plugs [75], Squirt hose [78] | Fails gives a rule or a count. Water gauge: read wrong, the crown sheet goes dry. Plugs: blown out, they scald the men in the cab |
| N62 | low | backhead Inspection form [26] | Cites "our specialist". Cite the federal rules themselves, as [27] does |
| N63 | low | backhead Reducing valve [80] | 45 pounds is right but not on the page cited. It is in the E-T Pocket Book: [link](https://archive.org/details/westinghouseetai00woodrich/page/n28) |
| N64 | low | cab Hand rails [20] | Fails tells what it is for. Loose, the man falls under the tender |

Count: 2 for all, 9 boilermaker, 6 motion, 5 chassis, 3 airman, 5 fitter, 6 joints: **36 rows**, 2 of them grave.

# Where I was wrong
- I gave the E6s weights as the only printed ones for the moving parts. The K4s has its own table, March 1915, p. 111. My first figure for our crosshead, 566, is replaced by 530.
- R6, R7 and R10 first cited J14 p 347 for the K4s journals. The wheel table on that page belongs to the H9s and L1s. The K4s table is on p 348, and I have now read it there: driving journals 11 x 15, truck journals 6 1/2 x 12, truck wheels 36, tender journals 5 1/2 x 10. The figures in the rows stand.
- I called the springs of drivers 1 to 3 "whole". Whole they are, but the text raises a doubt about driver 1 (R14).
- I wrote that the split of the K4s's weight between truck and trailing axle is not printed. It is: E16, 4 August, p. 99.
- I gave 40 as the arm of the side bearing, for the E6s and carried over. The full drawing gives 38.
- **R11 is withdrawn.** I called two oilings in one driving box a fault. LD p. 447, figs. 913 and 914, shows boxes with both.
- R3 called our top rail depth of 4 1/2 right. The K4s frame drawing gives 5 3/4 over the boxes.
