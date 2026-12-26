# How the moving nodes move

Nothing here has been built in metal. Rest and photo pose of every node: `pose.json` (x forward, y left, z up in inches, angle in radians; a node's angle turns x toward z). The linkage is solved in `../physics/valvegear.mjs`; `turn.mjs` gives every node for a crank angle and a setting of the reverse, and the page uses the same formulas (`../page/tests/motion_unit.mjs` compares them).

**Where the sizes come from**
- Rods and link: Railway Age Gazette, Mech. Ed., April 1915, p. 164, fig. 16. Return crank circle 15 in, trunnions 55 ahead of the main axle and 18 1/4 above it, reverse shaft 50 and 33, lifting arm 18 7/16, reach arm 22: Engineering, 29 Sept. 1916, plate XXVI.
- The travel of 7 in is printed and is **our input** for full gear: the block stands 8.27 in below the trunnion there because that gives 7 in. Read on the poses it is 6.995.
- The **independent check** is another figure. The middle of the valve crosshead's travel comes out 40.97 in behind the middle of the cylinder (41.1 in full gear); the print says 41. No size was changed to get it.

**Reversing gear**, a = angle of the reverse shaft; 0 = lifting arms level. Full forward -.377, photo pose -.228, full back +.307.
- `reverse_shaft` turns at (50, 73). The pin of the reach arm is at (50 - 22 sin a, 73 + 22 cos a). `reach_rod` hangs on it and runs 282.755 in back to the pin of the nut at z 109.5; `reverse_nut` slides at that height.
- `spring_rod` hangs from the pin of the spring arm, (-3.64, -1.4) from the shaft with the arms level, turned by a. The rod leans so that its follower, 34.5 in below the pin, stays under the seat at x 46.4.
- `counter_spring` does not move, it changes length. Its top is the seat, z 57.4; its length over the photo length 19.44 is given as `spring_k`, .942 to 1.096. `RIG` in valvegear.mjs has the numbers.

**Lead, read on the solids** (`python valve_setting.py`, writes `valve_setting.json`)

| in | front, ahead | front, back gear | back, ahead | back, back gear |
|---|---|---|---|---|
| gear exactly as drawn (`--drawn`) | .288 | .355 | .282 | .267 |
| right side as put up wrong | .643 | .411 | .133 | .044 |
| right side set | .298 | .293 | .304 | .303 |
| left side as put up wrong | .025 | .315 | .391 | .431 |
| left side set | .296 | .303 | .300 | .297 |

- In back gear the drawn leads differ by .09 in front to back. What decides it: the eccentric rod of 53 in, the trunnion at 55 in and the link foot 18 1/4 in long, all printed, and how far the foot stands behind the line of the slot, which is **not** printed. The leaf gives 6 1/2 in from the foot to the curve of the slot. Read as a chord that makes 4.61, read square to the slot 4.88. We use 4.86, because the chord would make the leads in back gear .518 and .057 with the printed rod. So this .09 rests on a reading. A tenth of an inch in the rod, the trunnion or the offset of the foot moves that difference by about .145. The one assumed size that could matter, how far the block goes up in back gear, moves it by less than .01 over an inch. A rod 1/16 in longer takes out about two thirds of it, and the setting ends .05 to .06 longer on both sides. So the shop's adjustment does what it is for.
- "All four leads equal" is the target of the setting, and it is **inferred**: the shop text of 1911-12 wants it so on another class (Machinery No. 84, p. 23, leaf n224). No printed K4s lead was found. The four rows above and the beats below are written by the script from `valve_setting.json`; the page reads the same file.
- **Beats**, degrees between them, even = 90. Full gear 94.9, 92.3, 80.2, 92.6 before and 89.9, 91.1, 90.0, 89.0 after. Half cut-off 99.5, 91.2, 79.0, 90.4 before and 89.9, 92.8, 90.1, 87.3 after. A quarter 93.9, 78.2, 85.6, 102.3 before and 89.9, 97.3, 90.1, 82.7 after.
- **The limp that stays at a quarter.** The front end lets its steam go 92.4 degrees after its dead centre, the back end 99.8. In parts of the stroke they are almost the same, 55 and 56 per cent. The main rod slants, so the piston has done the same part of its stroke sooner after the front dead centre than after the back one: at 55.8 per cent that alone is 6.2 of the 7.4 degrees. Equal steam and even beats cannot both be had there. At half cut-off the rod's part is 5.6, but there the front end lets go 2.2 per cent of the stroke later, and that leaves 2.7.
- Left out: play and spring of the valve gear.
- `valve_replay.json`: every act of the setting in order, each with the places of the moving nodes at that moment, the gear being as wrong as it then was. For page and film.
- `valve_motion.json`: valve, port openings to steam and to exhaust, and crosshead, for all four cylinder ends, every 2 degrees, wrong and right, at full forward, 50, 38 and 25 % cut-off and full back. `how` in the file says for each number where the ray was cast. The angle is set, the distances are read on the solids, the linkage between is computed.

**Weights, pounds on one side, against the road's own table** (Railway Age Gazette, Mech. Ed., March 1915, p. 111). Our solids, steel .2836 lb per cu in, nothing moved to meet them.

| | printed | ours |
|---|---|---|
| crosshead and wrist pin | 480 | 456 |
| piston, rod, tail rod, key | 520 | 565; 524 without the rings and the shoe, which the table does not name |
| main rod, front end and back end | 365 and 565 | 361 and 564 |
| side rods: on the main pin, on the front pin, on the rear pin | 534, 136 and 162 | 520, 134 and 160 |

The piston valve by itself weighs 118 lb by the railroad's figure (February 1914, p. 67, for the sister class E6s; the same valve served 14 classes). Ours comes to 132 lb: followers 43.8, bull rings 38.6, flanges 21.7, tube 11.5, packing rings 11.3, through rods and nuts 5.1, spindle not counted. The reason is not known; the report does not say what it counts, and without the packing rings ours would be 121. Neither figure goes into any sum of ours: the forces in the valve gear were not computed.

The rods were weighed again (`balancecheck.py`) after both sheets had been read figure by figure in December. Nothing was shaped toward the weights. Before that reading the side rods stood at 804 against 833, now 814; the main rod's ends at 353 and 573, now 361 and 564.

These light parts of heat-treated steel, with bored pins and rods, were what the railroad was proud of in 1914.

**Printed sizes looked up again**, 24 December 2026, on large scans of the leaves named above: 131 figures of cylinders, rods and valve gear. 17 fell. Mended in the solids: knuckle eyes 13 in (had 12 1/2) and bush 8 1/2 (8 3/4); crosshead shoe 1 3/8 over its block tin, so 1 1/8 of steel (1 3/8); cheeks 1 5/8 and only 1 1/8 in front of the pin (1 3/4 throughout), hole in the neck 2 3/8 (1.6); space between the guides 1 3/8 with its floor 9 1/8 above the cylinder's middle (1.66 and 9.0); cover studs on 30 1/4 (30 1/2), astride the middle line; shoe of the tail rod 4 1/4 by 6 (5 3/8 by 4 3/4) on its printed track; key of the valve crosshead 5 1/4 (5 3/4), scaled; run-out of the side rods' flutes 3 1/4 (3 3/4); the whole return crank, which had been assumed although plate XXVII prints it; the bore of the piston rod behind the key, which had opened to 3.2 where the print goes from 1 1/2 smoothly to 2 1/2. Wrong only in lists: tail rod 3 1/2 (3 3/4), hub bore of the valve 2 1/64 (2 41/64). Called printed and not so: the link foot's 4.86, the cylinder wall 1 3/8 (scales 1.45), the face of the cylinder 20 from its middle (21 on the L1s, shortened by us), the tail tube (photograph). What matters most: the link foot, for the leads; the tail rod, for the steam's push on the front of the piston, .25 per cent.

## Shapes changed to pass a check, and whether they were printed

Looked through on 24 December 2026, all changes since midday, each held against its print again. A printed shape stands; only an assumed or inferred one may give way.

| Shape | What was done to pass | Source of the shape | Now |
|---|---|---|---|
| Stirrup round the guides | widened from 14 1/2 to 15.1 over all | **printed**, K4s: Engineering, 1 Sept 1916, plate XXII | back at the print; the worn touch is a known finding |
| Combination lever | narrowed to 2 3/4 at the valve's pin and over the fork | **printed**, Pacific: April 1915, p. 164, fig. 16: 3 and 3 1/2 | back at the print; the mouth of the guide gives way |
| Hole for the piston rod, back cover | widened from 5.36 to 5.72 | printed for the L1s, 5 5/16 (fig. 126); **inferred** for the K4s, because one drawing of the rod serves both classes | 5 5/16; boxes 6 3/8 and 7 as fig. 126 |
| Hole for the tail rod, front cover | drawn 3.6, widened to 3.8 | **printed**, both classes: 4 9/32 (fig. 123). Never read before | at the print, with the packing bores 5 1/8 and 5 1/2 (the last blurred, scaled 5.47) |
| Head of the valve chest, both ends | stood .9 further back than printed; the front one had no nose at all | **printed**, figs 147 to 150: inner end 7 5/8 from the joint; the K4s's own section (Engineering, 29 September 1916, plate XXVI, fig. 168) measures 18.9 from the middle and 26.65 to the end of the chest, ours 26.62 | at the print, inner end 19.0. We had taken the chest for 1 in shorter at each end with the stroke. That was wrong: the chest follows the valve, and one valve is given for both classes. The spindle nuts, assumed, gave way: valve to head .59 at the back, .86 in front. The front head has the bush, packing and gland of that section, scaled |
| Pocket of the crosshead in front of the wrist pin | square corners and a step at 6.2 | **printed** round, no figure: March 1915, p. 114, fig. 10 | at the print, radius 1/2 **scaled**; the main rod clears it by .43 |
| Seat of the saddle under the smokebox | flange to 24 from the centre line, 60 bolts, 28 of them with nuts in the closed box of the saddle, three hand holes a side; walls 2.1 thick at 16 | **printed** for the L1s: Engineering, 15 Sept 1916, plate XXIV, figs. 119, 120, 122; same boiler (18 Aug 1916); same flange in the K4s's plan (29 Sept 1916, plate XXVI, fig. 169) | at the print: 22 before and behind, 29 1/2 out, 3 thick, walls 3 thick at 18, 40 bolts 4 5/8 apart, all outside the walls; centre joint 3 thick, its bolts 4 apart at 20. Rows, corners and relief **scaled**. The scallops of the rim are left out |
| Crown of the side rod eyes | round to the top, cup 3 1/2 outside and 3 inside, hole of 1/4 in the crown: the sheet misread, 3 is the outside and 3 1/2 the flat it stands on | **printed**: Railway Age Gazette, Mech. Ed., March 1915, p. 115, fig. 12 | flat of 3 1/2 at 5 1/2 and 7 3/8 from the pin, cup 3 outside, hole 1 5/32 **worked back** from the printed stresses 9,400 and 7,500, a hollow plug in it. Bore of the cup, head and lower end of the plug **scaled** |
| Outline of side rods and main rod | flutes ended .1 to .8 off, tongue 1/16 too thick, key of the wrist pin 1/8 too long, end of the main rod up to .1 off its round | **printed**, figs 11 and 12 | at the print, see "The rods against their sheets" |
| Cup of the main rod | 4 outside, the oil cup's figure | **printed** both: 4 oil, 3 grease | 3, because the brasses are drawn with grease grooves |
| Eyes of the side rods, front end of the main rod | crossed grooves up to .2 deep at the tip, a fault of the drawing method | **printed** round: Railway Age Gazette, Mech. Ed., March 1915, p. 115, fig. 12 | round; the rods weigh .5 to .6 lb more |
| Last rest of the reach rod | at x -191, the socket of the pipe ran .17 cu in into it in full forward gear | **assumed** place | at -187 |
| Cock air cylinder, saddle drain | bolted to a wall at 16 behind the middle | **assumed** places | follow the printed wall to 18; the cylinder's bracket is .9 shorter |
| Bushes of the side rods | a 3/4 in set screw, then a 3/8 in dowel, both ours. We wrote that the 1915 print draws no means against turning. That was wrong | fig. 12 draws a hollow plug that reaches from the eye into the bush | the plug. That it keeps the bush from turning is our reading; how it is held is not on the sheet, ours lies loose under the grease |
| Rivets of the reach rod casings | 200 heads without shank | **assumed** | whole; the end frame has eight down its sides, because above the opening its plate is 1/4 in wide |
| Hub, arm and key on the reverse shaft | bores met the shaft by .02, the keyway was closed at the end | drawing fault | bore 3.02 on 3.00, keyway open at the end, so that all three go on |
| Lower strips of the guide, back end | a square end block was struck by the crosshead near the back dead centre, about .05 deep; our gear check had not looked at this pair | bevel **scaled**, end **assumed** | the bevel runs through to the end, .084 clear all round the turn; the pair is now in the gear check |
| Lever of the cylinder cocks | ran through the split pin of its own joint | **assumed** | comes down more steeply, with a seat faced for the end of the pin |
| Copper joint of the back chest head | .02 thicker | assumed | it had stood .02 short of the head all round, a leak. The old test could not see it: a bar stood for the valve and hid both ends of the chest. The test now looks at the ends too |
| Fillet behind the collar of the piston rod | ran 1.4 in back | **printed**, March 1915, p. 113, fig. 9: collar 3/8, then 1/2 down to 4 1/2 | at the print; to the back cover .305 new, .110 worn (was .117 and 0) |
| Hole in the gland of the tail rod | 3.8, now 4.0 | assumed | stays; .248 new, .087 worn |
| Nut on the front pin of the radius bar | .10 lower | assumed | stays; .152 new, .126 worn |
| Bulge of the back cover | 1/4 in shorter | printed for the L1s only | stays, assumed |
| Mouth of the valve crosshead's guide | lips 1.88 from the middle, print 1.39; liners 1.65 | printed, no class named; its crosshead is captioned L1s | **inferred** |
| Cup and ball ring of the packing | .06 of room made .28 | assumed | stays |
| Heads of the side bar bolts, liner bolts and front guide bolts | sunk or lower | assumed | stays |
| Seat, coil and rod of the counterbalance spring | lower, thicker seat | place scaled, sizes assumed | stays |
| Key of the return crank, oil hole of the valve guide, gauge places of the cock gear | moved | assumed | stays |
| Outer collar on the bush of the eccentric rod | taken off | assumed | stays |

The packing box of the front cover now ends 7 1/4 past the floor, as fig. 123 prints it. The gland and the tube of the tail rod moved 1.55 in forward with it.

In the worn gear check the tail rod is held by the piston and by its shoe: the piston at the end of its play in a cylinder worn 1/8 across, the shoe worn 1/8 (both **assumed**; the rules of 1916 name neither). The check prints at what wear of the shoe the rod would touch its gland. Before, it let the front of the rod swing .46 in, as if the engine had no shoe. All other pairs of the rod still lean from the crosshead. The packing in the front box still closes with the rod .20 out of line there: ball ring on gland .32 in wide new, .27 worn.

**Wear.** The limits are the federal ones of 1916 (Locomotive Dictionary 1916, pp. 71 and 72): rule 25, wheels 3/4 in sideways in all; rule 28, crosshead 5/16 sideways and 1/4 up and down; rule 40, rods 1/4 sideways on their pins, and the lost motion. `python gearcheck.py --worn` lets crosshead and rods go the whole of it to one side, because wear can lie all on one face. She runs clear new; worn to the limit with all the play on one face, the crosshead reaches the printed stirrup: 12 in of shoe in 12 1/2 of stirrup. Shared evenly, 5/32 to a side, .104 is left. That check does not pass, and the pair has its own line in it.

**Rod packing.** `python passages.py` moves rod, rings, cup and ball ring out of line and measures the width of the closed ring where the faces lie on each other. At the worn limit the rod stands .247 out of line at the back gland. Ball ring on gland .361 wide in the middle, .313 worn; cup on ball ring .240 both times. A gland bored too wide and a scratch 1/32 across the ring are planted and found. The running fit between rings and rod is not tested.

## Running clearances, over a whole turn

Solids against solids, 360 crank positions, five settings of the reverse from full forward to full back, both sides; the smaller side is given. "Worn" has every joint at the end of its play, all ways together, by the federal limits of 1916 (rules 25, 28 and 40, pp. 71 and 72 of the Locomotive Dictionary), in 72 positions. Farm run motion-gear-14, `python gearcheck.py --n 360` and `--n 72 --worn`; six planted faults found. Inches.

| pair | new | worn | nearest pieces |
|---|---|---|---|
| combination lever between the liners of the guide | 0.150 | 0.066 | combination lever to liner of the valve crosshead guide |
| valve crosshead to its guide and gland | 0.151 | 0.126 | radius bar front pin castle nut to back valve chest cover |
| radius bar and lifting gear | 0.153 | 0.153 | radius bar to inner link bearing oil feed pipe |
| reach arm and reach rod | 0.174 | 0.174 | reach rod pipe, middle length to casing end frame rivet |
| tail rod to its hole in the front cover | 0.248 | 0.047 | piston rod to tail rod gland |
| piston to the front cover | 0.249 | 0.080 | piston head to front cylinder cover |
| crosshead to the stirrup | 0.260 | 0.000 | crosshead body to main rod safety stirrup |
| piston to the back cover | 0.276 | 0.097 | piston head to back cylinder cover |
| crank clamp bolt to the main rod brass | 0.297 | 0.236 | return crank clamp bolt to main rod back brass |
| piston rod to its hole in the back cover | 0.305 | 0.110 | piston rod to back cylinder cover |
| rods and cranks to all that stands beside the wheels | 0.315 | 0.177 | main rod to rod guard foot |
| counterbalance spring and its rod to deck and brake gear | 0.372 | 0.372 | counterbalance spring to brake cylinder barrel |
| combination lever and union link | 0.400 | 0.209 | combination lever to upper guide bar |
| piston rod to its gland | 0.407 | 0.158 | piston rod to piston rod gland |
| arm of the counterbalance spring to the boiler | 0.424 | 0.424 | reverse shaft to jacket sheet, barrel, left |
| crosshead to yoke and bolts | 0.541 | 0.155 | crosshead body to side bar bolt |
| valve to the back stuffing box head | 0.584 | 0.584 | valve spindle lock nut to stuffing box head of the valve |
| main rod to guides, stirrup, yoke and bracket | 0.610 | 0.397 | main rod to main rod safety stirrup |
| crosshead to the cylinder | 0.803 | 0.505 | crosshead body to gland stud |
| valve to the front chest cover | 0.854 | 0.854 | valve spindle lock nut to front valve chest cover |
| link to its bracket and the main rod | 0.894 | 0.894 | link body to link bearing foot bolt |
| return crank to main rod | 1.000 | 0.718 | return crank to main rod |
| main rod to the side rods | 2.000 | 1.431 | main rod to front side rod |
| eccentric rod to main rod, brackets and stirrup | 2.938 | 2.538 | eccentric rod to main rod |

Hot boiler: the arm of the counterbalance spring stands .424 from the jacket cold. A sum by hand, not a run of the solids, takes about .1 off when the boiler is hot and leaves about .32.

Least working clearance asked, **assumed**: 1/8 in, 1/4 between piston or valve and a cover, 1/16 where a rod runs in its hole or a piece stands behind a face; worn, 1/32 must be left. New engine: every pair passes. Worn: the crosshead reaches the stirrup, printed against printed, and that one stays red. The front head of the chest got its bush and gland after this run; they lie round the valve rod and are in the leak test.

## The rods against their sheets

Railway Age Gazette, Mech. Ed., March 1915, p. 114, fig. 11 (main rod) and p. 115, fig. 12 (side rods). Every figure once. "Ours" is measured on the solids by `python rodsheet.py`, which fails when a figure is off by more than 1/64 without a reason beside it. Not in the table, but drawn as the sheet has them: taper pin No. 8, key of 1/2 with its 1/8 step, corners of 7/8 and 3/8 in the bore of the knuckle pin. Not in the table and not as printed: the thread of 10 to the inch, which we draw plain; the 1/8 in edges, drawn .11 to .12; and the flank between flat and round of each eye, straight and tangent in ours, while the sheet shows a slight corner about .05 to .1 further out.

| fig. | what | printed | ours | difference | why |
|---|---|---|---|---|---|
| 12 | metal at the tip of the front eye | 1.5 | 1.501 | 0.001 |  |
| 12 | radius of the end eyes | 5.5 | 5.5 | 0 |  |
| 12 | pin to the flat of the crown, end eyes | 5.5 | 5.5 | 0 |  |
| 12 | cup, height over the flat | 2.375 | 2.375 | 0 |  |
| 12 | cup, outside | 3 | 3 | 0 |  |
| 12 | flat of the crown, length | 3.5 | 3.5 | 0 |  |
| 12 | eye thickness | 4 | 4 | 0 |  |
| 12 | bush, end eyes, outside | 8 | 7.998 | -0.002 | our hole and bush are both 8 |
| 12 | bush, end eyes, length | 4.7188 | 4.719 | 0 |  |
| 12 | its collar stands out inside | 0.5 | 0.5 | 0 |  |
| 12 | and outside | 0.2188 | 0.219 | 0 |  |
| 12 | collar, end eyes | 8.25 | 8.248 | -0.002 |  |
| 12 | bore, end eyes | 6 | 6.035 | 0.035 | running room .04, assumed |
| 12 | shank depth | 7 | 7 | 0 |  |
| 12 | shank width | 3.5 | 3.5 | 0 |  |
| 12 | web | 0.375 | 0.375 | 0 |  |
| 12 | flange | 0.75 | 0.75 | 0 |  |
| 12 | between the flanges | 5.5 | 5.5 | 0 |  |
| 12 | end of the flutes from the front pin | 5 | 5.001 | 0.001 |  |
| 12 | end of the flutes from the main pin | 6.5 | 6.501 | 0.001 |  |
| 12 | end of the flutes from the rear pin | 5 | 5.001 | 0.001 |  |
| 12 | end of the flutes from the knuckle | 8.375 | 8.376 | 0.001 |  |
| 12 | flute run out | 3.25 | 3.248 | -0.002 | one of eight reads 3 1/2 on the scan; the same place on the other face reads 3 1/4 |
| 12 | flank from 4 to 3 1/2 thick | 3.25 | 3.238 | -0.012 |  |
| 12 | fillet eye to shank, end eyes | 7.5 | 7.496 | -0.004 |  |
| 12 | the same, main eye | 12 | 11.992 | -0.008 |  |
| 12 | the same, knuckle eye | 12 | 11.992 | -0.008 |  |
| 12 | radius of the main eye | 7.375 | 7.375 | 0 |  |
| 12 | pin to the flat of the crown, main eye | 7.375 | 7.375 | 0 |  |
| 12 | flat of the main eye behind the pin | 7.125 | 7.125 | 0 |  |
| 12 | corner between tongue and that flat | 0.75 | 0.755 | 0.005 |  |
| 12 | main bush, length | 5.9688 | 5.969 | 0 |  |
| 12 | its collar stands out inside | 1 | 1 | 0 |  |
| 12 | and outside (the sheet writes 1; length and collar leave 31/32) | 0.9688 | 0.969 | 0 |  |
| 12 | main bush, outside | 11 | 10.998 | -0.002 |  |
| 12 | collar of the main bush | 12.25 | 12.248 | -0.002 |  |
| 12 | bore, main eye | 9 | 9.031 | 0.031 | running room .04, assumed |
| 12 | knuckle behind the main pin | 14.5 | 14.5 | 0 |  |
| 12 | metal round the knuckle bush | 2.25 | 2.251 | 0.001 |  |
| 12 | radius of the tongue | 6.5 | 6.5 | 0 |  |
| 12 | radius of the fork | 6.5 | 6.5 | 0 |  |
| 12 | neck behind the main eye | 9 | 9 | 0 |  |
| 12 | its radius | 5.5 | 5.5 | 0 |  |
| 12 | tongue at the knuckle | 2 | 1.98 | -0.02 | running room .01 a side, assumed |
| 12 | tongue at its end | 1.9375 | 1.92 | -0.017 | measured .3 in from the end, before the round corner; running room .01 a side, assumed |
| 12 | slot at the knuckle | 2 | 2 | 0 |  |
| 12 | slot at the open end | 2.0625 | 2.062 | 0 |  |
| 12 | cheeks of the fork | 0.9688 | 0.969 | 0 |  |
| 12 | bottom of the slot from the knuckle | 7.5 | 7.5 | 0 |  |
| 12 | knuckle pin stands above the fork | 0.0625 | 0.062 | 0 |  |
| 12 | its large end | 7.3438 | 7.332 | -0.012 |  |
| 12 | knuckle pin, middle | 7 | 6.99 | -0.01 |  |
| 12 | its bore | 5 | 4.998 | -0.002 |  |
| 12 | thread | 3.5 | 3.498 | -0.002 |  |
| 12 | small bore | 2 | 1.998 | -0.002 |  |
| 12 | tail behind the thread | 3.25 | 3.249 | -0.001 |  |
| 12 | washer | 9 | 8.998 | -0.002 |  |
| 12 | washer, thick | 0.5 | 0.5 | 0 |  |
| 12 | nut, thick | 1 | 0.98 | -0.02 | .02 left between the two nuts, assumed |
| 12 | knuckle bush, bore (pin 7 x 2) | 7 | 7.008 | 0.008 | running room .01, assumed |
| 12 | oil cup on the knuckle, square | 2 | 2 | 0 |  |
| 12 | oil cup, high | 0.5 | 0.51 | 0.01 | its foot lies .01 on the round |
| 12 | oil hole at the knuckle | 0.25 | 0.249 | -0.001 | ten sides, measured across two flats |
| 11 | length between pins | 129 | 129 | 0 |  |
| 11 | back end behind the pin | 12 | 12.003 | 0.003 |  |
| 11 | round of the back end | 2.5 | 2.498 | -0.002 |  |
| 11 | stub, wide | 5 | 5 | 0 |  |
| 11 | stub, deep | 12.75 | 12.75 | 0 |  |
| 11 | jaws, deep | 15.5 | 15.5 | 0 |  |
| 11 | one jaw | 3.25 | 3.25 | 0 |  |
| 11 | step of the jaws behind the pin | 4.625 | 4.629 | 0.004 |  |
| 11 | its radius | 1.25 | 1.244 | -0.006 |  |
| 11 | opening for the brass, high | 8.75 | 8.75 | 0 |  |
| 11 | pin to the front of the opening | 5 | 5 | 0 |  |
| 11 | pin to the filler | 5.125 | 5.125 | 0 |  |
| 11 | metal over the opening | 2 | 2 | 0 |  |
| 11 | wedge in front of its slot | 6.125 | 6.125 | 0 |  |
| 11 | bolt behind the pin | 9.375 | 9.375 | 0 |  |
| 11 | cup, outside (3 for grease, 4 for oil) | 3 | 3 | 0 |  |
| 11 | cup, high | 2.375 | 2.375 | 0 |  |
| 11 | end of the flutes, back | 6.6875 | 6.688 | 0.001 |  |
| 11 | end of the flutes, front | 10.625 | 10.625 | 0 |  |
| 11 | radius down from the stub | 3.5 | 3.497 | -0.003 |  |
| 11 | radius into the shank | 6 | 5.996 | -0.004 |  |
| 11 | shank, deep at the back | 8.25 | 8.248 | -0.002 |  |
| 11 | shank, deep at the front | 7.75 | 7.759 | 0.009 |  |
| 11 | shank, wide | 3.625 | 3.625 | 0 |  |
| 11 | web | 0.4375 | 0.438 | 0 |  |
| 11 | between the flanges | 5.5 | 5.5 | 0 |  |
| 11 | flange at the back | 1.375 | 1.374 | -0.001 |  |
| 11 | flange at the front | 1.125 | 1.132 | 0.007 |  |
| 11 | front end before the pin | 5.875 | 5.874 | -0.001 |  |
| 11 | front end, wide | 5.4688 | 5.469 | 0 |  |
| 11 | front end, deep | 8.75 | 8.75 | 0 |  |
| 11 | round of its end | 8 | 7.993 | -0.007 |  |
| 11 | opening for the brasses, long | 7 | 7 | 0 |  |
| 11 | opening, high | 6 | 6 | 0 |  |
| 11 | corner of the opening | 0.5 | 0.496 | -0.004 |  |
| 11 | metal over the opening | 1.375 | 1.375 | 0 |  |
| 11 | slot of the wedge block, long | 3.375 | 3.375 | 0 |  |
| 11 | slot, high | 4 | 4 | 0 |  |
| 11 | lips, high on both sides together | 1 | 1 | 0 |  |
| 11 | lips, deep | 0.375 | 0.374 | -0.001 |  |
| 11 | key behind the pin | 8.25 | 8.25 | 0 |  |
| 11 | key back face behind its middle | 1 | 1 | 0 |  |
| 11 | key, high | 3 | 3 | 0 |  |
| 11 | step below, behind the key | 1 | 1.004 | 0.004 |  |
| 11 | radius of the steps | 2.5 | 2.498 | -0.002 |  |
| 11 | oil hole, front end | 0.25 | 0.249 | -0.001 | twelve sides |
| 11 | hole of the key's set screw, last 1 1/4 | 0.8125 | 0.812 | 0 |  |
| 11 | brass, length on the pin | 6.9688 | 6.969 | 0 |  |
| 11 | collar of the brass | 10.75 | 10.746 | -0.004 |  |
| 11 | flange, half length | 6.625 | 6.626 | 0.001 |  |
| 11 | flange, cut back | 0.375 | 0.375 | 0 |  |
| 11 | flange, thick | 0.5 | 0.5 | 0 |  |
| 11 | hole in the crown of the brass | 0.875 | 0.875 | 0 |  |
| 11 | grease grooves, wide | 0.625 | 0.625 | 0 |  |
| 11 | grease grooves, deep | 0.5 | 0.495 | -0.005 | corner of the groove rounded .05 |
| 11 | groove ends short of the face | 0.375 | 0.375 | 0 |  |

## Strength of the rods, crosshead and yoke

Calculated on our solids (`analysis/motion/fe.py`), elastic, second order, two meshes each: coarse / fine, lb/sq in. "Reached" is the tension that .1 cu in of the metal passes. "Highest point" sits at sharp corners and mouths of holes; where it changes with the mesh it has no value as a stress. The loads are the side rod's printed 80,000 lb, and for main rod and crosshead 114,113 lb, the piston under 205 lb/sq in.

| body and load | place | reached | highest point | printed for the K4s | elastic limit |
|---|---|---|---|---|---|
| crosshead, round corner, 114,113 lb | where cheeks meet the neck | 27,221 / 28,156 | 76,510 / 93,156 | - | 31,500 assumed |
| crosshead, round corner, 114,113 lb | neck | 23,744 / 23,509 | 33,151 / 32,071 | 3,550 | as above |
| crosshead, round corner, 114,113 lb | cheeks and bosses | 23,022 / 23,201 | 87,764 / 83,758 | - | as above |
| crosshead, round corner, 114,113 lb | web and shoe | 10,377 / 10,363 | 16,074 / 17,526 | - | as above |
| main rod, 114,113 lb, pull, bolt holds | front stub at the crown | 26,472 / 29,650 | 55,505 / 53,551 | - | 50,000 printed |
| main rod, pull, bolt holds | jaws of the open end | 30,024 / 28,353 | 50,377 / 44,421 | 5,900 | as above |
| main rod, pull, wedge holds | jaws of the open end | 33,535 / 34,349 | 46,815 / 47,438 | 5,900 | as above |
| main rod, pull | shank | 11,233 / 10,671 | 11,678 / 11,688 | 10,500 | as above |
| front side rod, 80,000 lb | front eye, crown | 35,891 / 36,530 | 74,199 / 76,374 | - | as above |
| front side rod, 80,000 lb | main eye, crown | 31,279 / 31,360 | 64,043 / 63,250 | - | as above |
| front side rod, 80,000 lb | shank | 15,475 / 15,196 | 16,526 / 16,856 | 10,600 | as above |
| guide yoke | foot | 13,514 / 13,338 | 245,610 / 321,717 | - | 20,000 assumed |
| guide yoke | arm, outer part | 12,975 / 12,201 | 17,376 / 17,304 | - | as above |
| guide yoke | between the frames | 10,527 / 10,642 | 74,825 / 92,483 | - | as above |

- Printed stresses: table VIII, Railway Age Gazette, Mech. Ed., March 1915. They are sums by the designers' formulas, ours are stresses in a solid; the two are not the same quantity.
- Limit 50,000 for rods and pins is **printed** (same, p. 111). 31,500 for the crosshead (medium steel castings, A.S.T.M. 1905) and 20,000 for the yoke (the frame's castings, Engineering, 1 September 1916, p. 196) are **assumed** for these parts.
- Test of the method: a plate with a hole gives 22,650 / 23,080 where 21,600 is known.
- Rods: shapes after figs 11 and 12, meshes with edges of .7 and .45 in (`out11`). The whole side rod is pulled by a load spread over the bore by rule; the eyes with pin and play stand in the table below.
- The main rod's highest pull sits at the mouths of the two oil holes, where its .1 cu in stays below 32,000. Printed for this rod: jaws 5,900 and thinnest section 10,500, plain pull over the area; the same sums on our solids give 5,898 and 10,520 (`analysis/motion/hand.json`).

### The eyes of the side rods, as drawn after fig. 12

One eye by itself with bush, pin and the hollow plug's hole, pulled at the printed 80,000 lb, pin .04 loose in its bush, elastic (`analysis/motion/eye_drawn.py`), lb/sq in. Two meshes each, edge .4 / .3 in.

| place | front eye | main eye | printed, table VIII |
|---|---|---|---|
| tip, tension passed by .1 cu in | 32,408 / 31,692 | 11,172 / 11,735 | 31,700, the arrow points here |
| tip, highest point | 33,092 / 32,980 | 12,098 / 12,879 | the same |
| crown beside the hole, mean over the section | 11,600 / 11,606 | 8,904 / 8,874 | 9,400 and 7,500 |
| crown, tension passed by .1 cu in | 40,651 / 40,120 | 33,105 / 33,421 | - |
| edge of the hole at the bore, highest point | 72,335 / 72,142 | 58,063 / 58,788 | - |
| metal over 50,000, cu in | .027 / .024 | .008 / .009 | - |

- The same front eye with an empty bore, the load spread by rule: tip 29,027, crown 38,634, edge of the hole 68,672 (edge .4).
- 9,400 and 7,500 are half the load over the bare section beside the hole: 40,000 / ((4 - 1 5/32) x 1 1/2) = 9,377, and with 1 7/8 in of metal 7,502. That is how we found the hole's size, so these two do not test it.
- The sheet gives no sum for 31,700. Ours comes near it with an assumed play of .04; without holes and without play the same place carried 7,000, at 3/16 of play about 40,000. So the agreement proves nothing.
- 50,000 is the **printed** elastic limit. At the printed load a spot at the hole's edge, a few hundredths of a cubic inch and at most .34 in deep, goes past it: it would yield once and then carry on.
- Loads in our own simulation (`analysis/motion/rod_load.py`), if both side rods share: 43,200 lb pull and 48,100 push at 5 mph in full gear, 13,400 and 13,900 at 70 mph. If one rod carries alone: at most 77,200 and 23,500. How they share is not known.
- In proportion, 43,200 lb gives about 39,000 at the hole's edge, once in each turn; 13,400 lb about 12,000. A formula of 1915 (Moore and Seely, "The Failure of Materials under Repeated Stress", A.S.T.M., June 1915) lets 17,500 pass 100 million times from nothing to full, for steel of .45 per cent carbon; its authors call the values tentative. For the K4s's own rod steel no endurance figure is known. How long the hole's edge lasts is therefore not known.

## Cylinders, covers and piston redrawn from the 1916 prints

Nothing here has been built in metal. Prints: Engineering (London), 4 August 1916, pp. 98 and 99, and 15 September 1916, plate XXIV. The casting and the back cover are printed for the L1s, same bore, stroke 30.

- Planes: cylinder 44 1/2 from the middle, valve 6 further out. The seat on the frame is at z 47.
- **Drawing fault found and mended:** our steam port reached only 8.0 in round the valve. Section C-C of fig. 119 gives 12.8 inboard and 9.5 outboard, fig. 122 gives 9.07 above. With the wall of 1 3/8 printed beside the port the casting now comes out 61 3/8 from the middle, which is the width printed for the engine (4 August, fig. 4). The exhaust passage goes round the larger port as printed.
- Front cover after figs. 123 and 124. Its nose goes inside the front rim of the piston, 6.03 in from the joint.
- Back cover after fig. 126 (L1s) and the K4s section of fig. 168. Below, its rim stands further in than at the port, as printed. **Assumed:** its bulge stops 1/4 in shorter than the L1s's; the full length would leave about .1 in to our piston.
- Ports 2 1/8 and 2 1/16 are printed. Which end has which is not: the wider one in front is **assumed**.

Clearance volume, read on the solids by `python passages.py`, cu in:

| | front | back |
|---|---|---|
| slots of the valve bushing | 39 | 38 |
| passage in the casting, above z 57 | 687 | 687 |
| passage below, holes for cock and plugs | 182 | 182 |
| slots of the cylinder bushing | 93 | 84 |
| beside the piston rim | 27 | 71 |
| between piston and cover | 229 | 149 |
| **together** | **1258** | **1210** |
| of the swept volume, rod not taken off | 7.85 % | 7.55 % |
| not in the sum: round the rod behind the test's plug, to the vibrating cup | 28 | 51 |
| L1s No. 1165, right and left (Altoona Bulletin 30, p. 30) | 8.30, 8.56 % | 6.89, 7.15 % |

Before the port was mended the two ends had 5.61 and 6.20 %. The L1s figures are for its longer stroke: about 1,430 to 1,470 cu in at the head end, 1,180 to 1,230 at the crank end. The bulletin prints them without saying how they were measured. Our front end is still about 190 cu in below; that is not explained, and nothing was moved to make it smaller.

- Piston to cover at the dead centres, all parts new and central: front .249 in, back .26 in. Wear and the taking up of the rod by its keys are not in these figures.
- Every passage is a space by itself on both sides, and all planted 1/32 in holes were found.
- Least metal. The .295 in between live steam and the open air is not the casting: it is the wall of the brass oil plug on the chest (1 in outside, 3/8 bore; the plug is assumed; it is the fitting through which the valve gets its oil). It stays: 205 lb/sq in on a hole of .38 pulls its wall by about 140 lb/sq in. The least iron round live steam is .84 beside that hole and 1.15 elsewhere. The .84 stays too: it is a spot an inch across in a wall three times thicker than the pressure asks for (205 on 6 in of radius at .84 in is 1,460 lb/sq in, cast iron breaks at some 20,000, both figures rough); the printed wall there scales about 1.2. Front cover .78, back cover .82, exhaust 1.10.
