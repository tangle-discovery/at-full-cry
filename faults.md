# Faults
What somebody who did not write the part found when told to refute it.

## Fixed
- **Exhaust clearance had the wrong sign.** Found by the independent valve gear solver (`analysis/valvegear_check.py`), 2026-12-24.
  The printed valve gives a 5/16 in exhaust *clearance* (3 in face, less 1 5/16 in lap, less the 2 in port). `physics/valvegear.mjs` and `physics/engine.mjs`
  both used it as a *lap*. At 25 % cutoff this put release at 76 % of the stroke instead of 58 %, and compression at 41 % instead of 25 %.
  The cutoffs were right, so nothing that looked only at cutoff could have caught it. Both files corrected; the two solvers now agree within 0.1 % of stroke
  (`python analysis/valvegear_compare.py`). Still open: the 2 in port is read from the L1s cylinder print, and the clearance is only as good as that reading.
- **E6s trunnion height used with the K4s link.** Same check. 16.5 in is the E6s dimension; the K4s link foot radius is 18.25 in, which puts the trunnion 18.11 in above the axle (computed). Moved cutoffs by about 1 % of stroke.

## Open, from the strength work (`analysis/results.json`)
- **Main wheel hammer blow passes the 30 % rule if the main rod is balanced to its weighed back end.** The rod, 911 lb by the solid model, acts as about 497 lb revolving, not the 565 lb on the scale. That leaves the main wheel at 35.5 % of static load at 70 mph, against 28.4 % for the plain sum. The print does not say which the railroad used.
- **Side rod eye tension misses.** We get 6,667 psi, the 1915 paper prints 9,400. Not explained. The other nine published rod stresses and pin pressures come out within 2 %.
- **Low-water clock is a floor.** From dry metal the crown leaves its stays in about 80 s at full fire. The 1912 Coatesville boiler took 17.5 min from the gauge glass reading crown level, because boiling water stands higher than the glass. Swell must be in any live low-water event.
- **Crown stay size and the longitudinal seam are not printed.** Stay 1 in and seam 85 % are assumed; stay pitch is scaled from the print.
- **The K4s port width decides release and compression, and our two figures for it disagree.** 2 in was scaled from the L1s cylinder print; the plant measured 2 1/4 in on an L1s, and `physics/params.mjs` uses that for the L1s only. With the same 3 in valve face, 2 1/4 in on the K4s would raise exhaust clearance from 5/16 to 9/16 in, and at 25 % cutoff move release from 58 to 51 % and compression from 25 to 19 % of stroke (computed).
- **`machine.json` still gives the K4s clearance as 0.104; `physics/params.mjs` uses 0.083.** The strength scripts take the engine's figure.

## Open, from listing every part and putting it together (`parts.csv`, `fit_check.py`)
`python fit_check.py` places all 1,543 solids where the page draws them, finds what touches nothing and what shares space with something else, and writes `fit_check.json`.
Touching means within 0.03 in, at one crank position. Smokebox bolts, tubes and staybolts are sampled, not all tried. Shared volume is in cubic inches.

**The print and `machine.json` disagree**
- ~~**The boiler sits too low.** `boiler_K4s.centre_above_rail` is 117 in, 9 ft 9 in. That is the L1s. The K4s table in the July 1914 article, p. 348, prints 10 ft 1 in, 121 in (https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n9, last line under Boiler, read by eye).~~
  ~~As drawn, boiler, frame and running gear share 335.5 in3. Raised so that the dome course axis is at 121 in, they share 101.2, all of it the rear tyres in the firebox side. Raised 7.31 in, so that the smokebox axis is at 121 in, they share none (`fit_check.py --boiler-up`).~~
  ~~The table does not say which axis it means. The clearances favour the smokebox. A dimensioned elevation would settle it.~~
  Fixed in 083554e: 121 in to the dome-course axis. The L1s figure in the same table, 9 ft 9 in, is drawn on p. 344 to that axis. With the throat sheet put back on its printed slope, boiler and drivers share nothing.
- ~~**Driver tyres are 3 1/2 in thick here; the same table prints 4 in.** 3 1/2 is the L1s figure.~~ Fixed in 083554e.
- **Which crank leads.** *Now: the left, since 15c9299.* Machinery's account of the Juniata shop in 1911 says "Engines are now made with the left side leading as standard practice" (https://archive.org/details/locomotivebuildi00flanrich/page/n60). It was written before the K4s, and goes on that some older designs lead on the right. A photograph of both sides at one stop would settle it.
- **What the valve gear is made of.** The April 1915 print letters the rods and levers "W.I."; the March 1915 text, p. 111, gives heat treated silico-manganese steel for pins and valve motion parts. `parts.csv` follows the print.
- **Reciprocating parts come out heavy by volume.** Piston, rings, rod, nuts and key 530 lb a side in `parts.csv` against 520 printed; crosshead, lining and pin 522 against 480; main rod complete 949 against 930 (996 until the holes for its key and bolt were cut). The physics uses the printed weights, so only the solids are wrong.

**Nothing holds them: parts that touch nothing, or only one another**
Fixed in 0e19977 and 79a0bb4: `fit_check.py` now finds no solid loose and none held only by a moving part, at one crank position. How each is held is mostly our own form, not a print.
- ~~**The link brackets do not reach the frame.** The flange stops 3.4 in short of it on both sides, so nothing fixes the pivot of the valve gear. The left one only seems held because the misplaced air reservoir runs through it.~~
- ~~**The trailer truck frame is joined to nothing but its own axle.** No hinge, no pin; the engine frame is 2.4 in away.~~
- ~~*Held only by something that moves:* piston rod and tail rod glands, 0.10 in off the heads with only the rod through them; tail rod guard, which touches only its gland; all six brake heads and shoes, 0.10 in off their hangers.~~
  The first version of `fit_check.py` counted a running fit as a support and missed this whole group. The outsider's float test caught the tail rod gland; a second pass without the moving parts found the rest.
- ~~*No support within an inch:* the four arch tubes and the brick on them; air pump with bracket and steam pipe; both trailer springs with their bands; water scoop; upper fire door rail; front grab irons; the 72 nuts at the back cylinder and chest heads; one injector valve wheel.~~
- ~~*A visible gap:* cab handrails 0.96 in; front deck plate 0.90; whistle 0.69 above the dome jacket; cab seats 0.42; tender trucks 0.40 from their springs; keystone 0.30 off the smokebox door; smokebox braces 0.25.~~
- ~~*A small gap where there should be a joint:* engine truck frame 0.10 from its boxes; tender tank and its ladder 0.10 above the frame; throttle quadrant 0.08; one injector valve wheel 0.06; side rod knuckle grease cup 0.05.~~
- ~~*The whole pilot, with buffer beam and coupler, is not joined to the engine.*~~

**Not in the model at all, though the engine cannot run without them:** 31 rows of `parts.csv` begin `missing/`. Five of them now have solids, with an assumed form: engine truck centre casting, trailer spring hangers, drawbar, ashpan, brake beams. The other 26 are still not drawn. The ones that locate or hold something else:
driving box brasses, cellars, shoes, wedges and hub liners; axle, eccentric crank and valve crosshead keys; tyre plates; every cylinder stud, frame bolt and saddle bolt; expansion pads and waist sheet; engine truck centre pin and springs; brake levers; draft gear.
- **Second air reservoir on the left side.** Taken out in 0e19977. It was our own addition, and it ran through the valve gear. We do not know that the K4s had none there: the July 1914 photograph, p. 343, shows the right side, with one reservoir. We draw one a side, and the left one is assumed. A left-side photograph or the air brake drawing would settle it.

**Two things in one place**
Fixed in 083554e and 0e19977, except as said below. `cad/check_motion.py` also turns both sides through 24 crank angles in four gear settings.
- ~~Cylinder saddle and frame 864 a side; brake cylinders in a cross-tie 455 and in the frame 199 each; spring equalizers in the frame 229 and 135 a side.~~
- ~~**The left front air reservoir (`details/paint#9`) swallows the left valve gear's lifting arm**, 264, and cuts the reverse shaft 140, link 65, link bracket 48 and lift link 20. The rear pair cut the firebox side, 116 each.~~
- ~~**The lifting arms cut the links, 17 a side.** It matters to anyone who builds the gear from our files.~~
- ~~Crosshead collar through the piston rod gland and back head at front dead centre, 190, so the crosshead cannot reach the end of its stroke.~~
- ~~Trailer cross bar through the rear drivers, 114 in one balance weight and 54 in each centre. Guide yoke in the front drivers, 56 in the centre and 49 in the tyre. Brake hangers in the tyres behind them, 29 each. Sand pipes in the front tyres, 12 each.~~
- ~~Steam pipes and casings through a smokebox shell with no holes cut, 202 and 163 a side. Reverse shaft through lagging, jacket and barrel plate, 116, 10 and 9 (cured by the boiler height).~~
- ~~Journals not bored into their boxes: tender 99, trailer 52, truck 49 each. Lubricator 143 into the back head. Sand box 630 and bell stand 255 into the lagging.~~
- **The valve crosshead ran 1.5 in into the back chest head part of the way round.** `fit_check.py` could not see it: it looks at one crank position. Found by turning the gear. The head is now dished for it, in our own form. Fixed in 0e19977.
- ~~**In full back gear the die runs past the end of its link slot,** 1.7 in3 a side.~~ Cured by a stop on the lever, not by changing a part. The slot is printed. **The length of the die is not printed; our 4.6 in is chosen.** As the wheels turn the die slips up as much as 1.3 in, so in back gear the lever may set it no more than 6.77 in above the trunnion (`stops` in `cad/src/gear.py`). The page stops at 74 per cent cutoff, 6.74 in (`physics/loco.mjs`). Before that the page could send it to 9 in, out of the end of the slot. A longer die would need an earlier stop.
- ~~**The trailer hinge pin stands in an unbored bar,** 59 in3.~~ The bar was bored, 3 in away from the pin. Form still assumed.
- ~~**Small overlaps:** headlight bracket and case 63 in the smokebox front; reach rod 10 and injector pipe 14 in the reverse stand in the cab; big-end brass, key and bolt in the main rod, 48, 28 and 33 a side.~~
- ~~**The taper pins of the valve gear were in backwards.** The print draws the large end, and a keyseat, in the inboard cheek of all five parts (nos. 1, 3, 4, 7, 8). We had the large end outboard and no keyseats, and our own drawings said so. The web of the union link was not to the print either.~~ Found on 2026-12-24 by reading the print again for a shop drawing. What stops those pins from backing out is not printed; on the union link the washer and nut are ours.
- **Open until the page model is rebuilt:** the four faults struck out just above are cured in `cad/src`, `volumes.json`, `parts.csv` and the drawings. `page/assets/k4s.glb`, `cad/step`, `cad/print` and `cad/dxf` still show the engine before.
- 890 pairs share some volume, most of it pins, rivets and castings drawn as separate solids that belong together (`fit_check.json`).

## Found by an outsider, first pass
2026-12-24. The tree moved under this review. Numbers and line numbers are for commit `e0b2fbe` (`8c49977` changes no physics or page file) unless marked: (a) `da09c75`, (d) `d6cb7d0`. Scripts are in `validation/outsider/`; run them from the repo root after `. ~/shop/env.sh`. Worst first. **W** wrong answer, **M** misleading, **C** cosmetic.

### Wrong answers
1. **Shut the throttle and the arithmetic dies. W.** At 47.3 mph every reading is NaN 1.38 s after the throttle closes. "Take it on the road" starts with the throttle shut and dies in 1.38 s if nobody opens it. The page then reloads itself without a word (`page/src/main.js:93`). So drifting, stopping, standing, the blower and the six "throttle shut at speed" cards cannot be reached. Cause: `physics/boiler.mjs:25-30` finds the superheater wall by four plain substitutions, and the step grows as one over the steam flow. With 7 kg/s of air it gives 477 °C at 1 kg/s of steam, -174 °C at 0.5, -6,162 °C at 0.3, then NaN. Only the top is clamped.
   `node validation/outsider/shutoff.mjs; node validation/outsider/roadwait.mjs; node validation/outsider/superheater.mjs`
   Change: bisect the wall temperature between saturation and the gas. Never reload silently.
   **Now:** Fixed, ff14ad1: bounded search; `validation/drive.mjs` now drives the engine in random orders and is part of `check.sh`.

2. **Given the gas the plant measured, the jet makes half the draught. W.** `validation/vincent.mjs` works this out, prints it as "jet alone", and no file remarks on it: L1s -52 ± 22 %, K4s -56 ± 37 % and -68 ± 31 %, star nozzles below zero. Run 3927: 3.4 in against 16.1. The draught agreement in `README.md` (-7 % on nine K4s runs) appears only when the model also picks its own gas flow, 9 % too low. Two errors cancel. `jetEff` (`physics/params.mjs:20`) was fitted to the draught with the wrong gas in it, and the nozzle answer in `analysis/edge/` stands on that jet.
   `node validation/vincent.mjs`
   Change: fit the jet with the measured gas going in, and let the gas loop miss in the open. Print "jet alone" beside every draught claim.
   **Now:** Fixed in part, ff14ad1: jet fitted with the gas the plant measured. Alone it is right on average (+1 % L1s, -7 % K4s) but scatters by 20 to 33 %, and the page says so beside the draft.

3. **As the page opens, the engine cannot hold its steam. W.** 47.3 mph, 45 % cut-off, fireman on: 201 psi at 1 min, 196 at 5, 189 at 10, 184 at 13 and still falling; 2,560 hp becomes 2,332. The plant held 201 psi at 3,184 hp. Our own steady solver says this boiler holds at the same steam and blast, with 15.3 MW to the water; the live loop finds 14.0. The live loop counts the full working bed as a thin fire (`physics/loco.mjs:16`, air 1.29 times need against 1.18 for a deep one) and docks heat for each scoop (`:20`).
   `node validation/outsider/live_vs_steady.mjs 6; node validation/outsider/drive.mjs page 13`
   Change: make the live loop settle on the steady solver's answer, and test that it does.
   **Now:** Fixed, ff14ad1: 201 psi held for 12 min at 55 % cut-off, 197 at the published 60 %.

4. **The injector is half the size the engine needs. W.** `physics/loco.mjs:25` caps the feed at 4.6 kg/s, 36,508 lb/h. The plant evaporated 65,400. At the published best run with the injector wide open the glass goes from 76 % to 28 % between minutes 1 and 12. The engine had two injectors and the plant held this run for a test.
   `node validation/outsider/drive.mjs best 12`
   Change: two injectors, together at least 75,000 lb/h, with a source.
   **Now:** Fixed, ff14ad1: two injectors, 70,000 lb/h together. The size is assumed.

5. **"The floor under our accuracy" is not a floor. W.** `making/moments.md:8`: the same boiler at 170 lb of coal made 58,860 lb of steam under the L1s and 65,400 under the K4s, so "no model of the boiler alone can match both". The same table prints the gas: 1,345 and 1,495. Steam per unit of gas is 43.8 and 43.7. The K4s drew 11 % more gas for the same coal. Over 19 runs from 19,500 to 65,400 lb/h that ratio stays between 40 and 48 in all but two. Our boiler cannot see it because coal lost depends on the coal rate alone (`physics/boiler.mjs:14`), 48 % at 170 lb. This is probably where the known coal miss comes from.
   `python validation/outsider/steam_per_gas.py`
   Change: make unburnt coal depend on air per pound of coal. Withdraw the sentence.
   **Now:** Fixed, ff14ad1: the loss now follows the rate of burning. Sentence withdrawn. This was the best catch of the review.

6. **A choked fire steams better than a good one. W.** 200 scoops at once, 3,000 lb, a bed 2.6 times the working one, which the page itself calls thick: pressure goes from 195 to 206 psi in 4 min and the pops lift. The good bed is at 198 by then and falling. No smothering, no unburnt gas, no hole. `physics/loco.mjs:16` only ever penalises a thin fire. `frontier.jsonl:12` promises the visitor the opposite: "the draught needle climbs as the steam pressure starts to fall".
   `node validation/outsider/drive.mjs thick 10`
   Change: unburnt gas when bed depth outruns the air; heat to dry and coke the green coal in proportion to it, not capped at 35 % (`:20`).
   **Now:** Fixed, ff14ad1: 3,000 lb at once now takes the pressure from 200 to 92 psi in 6 min, and clinker forms. The strength of the effect is assumed.

7. **The nozzle's share is divided by the wrong gain. W.** `analysis/edge/RESULT.md:3` now says "a third and two thirds". The second route's own figures are 2,911 hp round and 3,506 lugged. From 2,241.5 that is +670 for speed and cut-off and +595 for the nozzle, 1,265 in all, so its share is 47 %, not two thirds. The two thirds comes from dividing by 942, a gain that ends at a measured 3,184. The first route is consistent: 33 %.
   `node validation/outsider/edge_sum.mjs`
   Change: "a third by one route, about half by the other". Print the sum.
   **Now:** Fixed, 0dfc29a: 36 and 49 per cent, each against its own total.

8. **L1s exhaust edge: probably the sign error already fixed on the K4s. W.** `physics/params.mjs:10` has -0.13, a lap. The bulletin prints 0.13 with no sign. A 3 in face less 0.89 lap less the 2.25 in port leaves -0.14: no metal to lap with, so it is a clearance. `validation/data/E3sd_dimensions.json:16` settles the identical unsigned column with that very sum. `sources/PUBLIC-RECORD.md:20` says "Both are laps". Turned round, L1s power goes from -7 % and -2 % to -4 % and +2 %, steam from -14 % and -10 % to -12 % and -7 %.
   `node validation/outsider/l1s_exhaust.mjs`
   Change: use +0.13, rescore the L1s, correct the records file.
   **Now:** Fixed, ff14ad1: clearance. `sources/PUBLIC-RECORD.md` corrected too. For the I1s the 1/8 in is a true lap: the July 1917 print gives a 4 3/4 in face, 2 in steam lap and 2 5/8 in port.

9. **The work sum breaks the first law. W, small.** `physics/engine.mjs:45` adds up mean pressure times volume while the energy balance (`:30`) uses start-of-step pressure. Energy fails to close by 0.17 % of card work at 60 % cut-off, 0.60 % at 25 %, 0.77 % at 15 % (1,440 steps), and 1.56 % at 720. Before the change it closed to 0.00 %. The comment says the old sum read 1 % high. Refining the step says not: at 25 % the old sum gave 1,559 hp at both 1,440 and 5,760 steps (a); the new gives 1,571 and 1,577.
   `node validation/outsider/balance.mjs`
   Change: the same pressure in both places. Keep the balance as a test.
   **Now:** Fixed, ff14ad1: one pressure in both sums; the balance closes to 0.00 %.

10. **The E6s steam miss has a slope that its mean hides. M.** `README.md` gives steam -6.0 % for thirty runs. With the walls settled it is -9.6 ± 5.6 % below 30 % cut-off and -2.7 ± 5.3 % above. That is the shape of missing condensation at short cut-off. Forming water in the steam (`22a65f4`) did not cure it: the walls still take up heat as if dry (`hCyl` is one number for wet and dry). Road engines ran at the short end.
   `node validation/outsider/warmup.mjs 300`
   Change: a higher wall film while the surface is wet. Quote the two halves, not the mean.
   **Now:** Open. A wetter, stronger wall film did not cure it. README now quotes both halves.

### Behaviour no fireman would know
11. **The fireman shovels ten tons an hour. W.** At 70 mph and 60 % he throws a 15 lb scoop every 2.7 s without stopping, 22 a minute, 19,800 lb/h. The plant's best run was 11,813. One man on the road keeps up perhaps 5,000 (our judgement); that is why big engines got stokers. `physics/loco.mjs:49`.
   `node validation/outsider/drive.mjs long 4`
   Change: cap him at what one man can shovel. Let pressure fall and say so.
   **Now:** Fixed, ff14ad1: 4.4 s a scoop on the plant, 6.5 on the road. That is still a hard man to find: 8,300 lb an hour.
12. **A slip hurts nothing. W.** Wet rail, full throttle, 700 tons: the wheels reach 58 mph in 7 s, 82 at 35 s, and are still at 81 after a minute, with the train at 3.5. Steam 85,000 lb/h, draught 31 in. The page's own card says slips tear holes in the fire; this bed stays whole at 900 kg. A real slip like that empties the grate through the stack, burns the rail and bends rods.
   `node validation/outsider/drive.mjs wet 1`
   Change: tear the bed with gas speed. Break something if it goes on.
   **Now:** Fixed in part, ff14ad1: draft over 20 in lifts the bed. Rails and rods still take no harm.
13. **The boiler gives any steam asked of it. W.** Starting 700 tons at full gear: 75,410 lb/h and 25 in of draught at 3 min, still 188 psi. The plant's most with this nozzle was 65,400 and 18.8 in. The steady solver calls the same boiler short at 65,400. `node validation/outsider/drive.mjs startfull 3`
   Change: one boiler limit, the same in both solvers.
   **Now:** Fixed in part, ff14ad1: a full-gear start still draws 76,000 lb/h, but it now tears the bed from 900 to 306 lb in 3 min and pressure falls with it.
14. **Backing, the driving wheels turn forward. W.** In 10 s the train moves -9.5 m. The crank angle the drivers are drawn from goes +9.6 rad (`page/src/main.js:52`), and the truck wheels turn the other way. The gear stays drawn in forward position. `node validation/outsider/reverse.mjs`
   Change: let the crank angle run backwards, and put the die in the top of the link.
   **Now:** Fixed, ff14ad1.

### Claims that flatter
15. ~~**"Agrees" at 11 % against nearly 100 %. M.** `frontier.jsonl:12`: Altoona's draught nearly doubled with a thick fire. The model goes from 6.2 to 6.9 in and is marked "agrees". It agrees in sign.~~
   ~~`sed -n 12p frontier.jsonl`~~
   ~~Change: say "right sign, a tenth of the size".~~
   **Now:** Fixed, dd50df1. The row says "right sign, a tenth of the size": 7.0 to 7.8 in, 11 %, at 0a9219c.
16. ~~**Model figures in `frontier.jsonl` are from before two refits. M.** Example, line 13: coal lost 20.5 % at 63 lb and "stopped rising" at 20.8 % at 87. It is now 20 % and 27 %, and 48 % at 170. Goss measured about 14 % as sparks at the hard end.~~
   ~~`grep -n 'physics/' frontier.jsonl`~~
   ~~Change: rerun them and date each with a commit.~~
   **Now:** Fixed, dd50df1. Every model figure rerun and dated with its commit; coal lost is 20, 26 and 33 % at 63, 87 and 121 lb fired, and the row says it lumps ash and unburnt gas with the sparks.
17. **The filed test is quoted on power only. M.** No. 318: power -1.0 ± 5.4 %. Steam in the same file is +0.6 ± 9.3 %, worst +17.4 % (run 3119: 26,629 lb/h against 22,682). `README.md` and `making/moments.md` give the first and not the second.
   `node -e 'for(const r of JSON.parse(require("fs").readFileSync("validation/E3sd_score.json")))console.log(r.run,(100*(r.wC/r.w-1)).toFixed(1))'`
   Change: print steam beside power wherever the test is quoted.
   **Now:** Fixed, 0dfc29a.
18. **"Within 5 to 11 %" is a group mean. M.** `making/moments.md:7`, thirteen K4s runs. Singly, draught is as far out as -24 % (4020) and gas -15 % (4054, 415A). The other fourteen K4s runs in the table, with star nozzles, miss gas by -23 to -39 % and draught by -22 to +42 %. The sentence does not mention them.
   `node validation/vincent.mjs`
   Change: give the worst run and the star groups in the same sentence.
   **Now:** Fixed in README, 0dfc29a: worst runs and star groups given.

### Files that contradict each other or the page they cite
19. **E6s nozzle. M.** `physics/params.mjs:12` uses 28.27 sq in, from the Bulletin 27 reprint. April 1915 prints 30.86 for test 3848, the same run to the pound. It moves our back pressure from 13.9 to 11.7 psi (plant 12.7) and power by 2.5 %.
   `node validation/outsider/e6s_checks.mjs`
   Change: list it as a disagreement and score both.
   **Now:** Listed: April 1915 prints 30.86 sq in, the Bulletin 27 reprint 28.27. We use 28.27.
20. **E6s dimensions ignored. M.** `physics/params.mjs:12-13` has link foot offset 2.6, chimney choke 16.5 and, by inheritance, chimney top 24. `validation/data/E6s_dimensions.json` measured 4.1 ± 0.2, 18.5 ± 1 and 20.0.
   `grep -n -A1 '"choke"\|"stackTop"\|"footOff"' validation/data/E6s_dimensions.json`
   Change: use the measured figures or say why not.
   **Now:** Fixed, ff14ad1.
21. **Leading truck wheels. C.** `machine.json:24` has 36 in. July 1914 p347, the page it cites, prints 33. The page hard-codes 18 in radius (`page/src/main.js:52`), so the wheels turn 8 % too slowly; the CAD uses 33.
   `grep -n truck_d machine.json`
   Change: 33 everywhere.
   **Now:** Not a fault: 36 in is the K4s; the 33 in on that page belongs to another class. CAD and page now both use 36.
22. **Tail rod. C.** `machine.json` has 3.75 in at line 11 and 3.5 at line 839.
   `grep -n 'tail_rod_d\|"tail_d"' machine.json`
   Change: one figure, with its page.
23. ~~**Four links in `frontier.jsonl` open the wrong page. C.** Both in line 11 should be n45, not n46. The first in line 12 should be n316, not n317. Illinois in line 1 should be n148, not n149. All are marked as checked.~~
   ~~`sed -n '1p;11p;12p' frontier.jsonl | grep -o 'http[^"]*page/n[0-9]*'`~~
   ~~Change: correct them, and check links against the page image.~~
   **Now:** Fixed. The four were wrong as said. dd50df1 also moved two that had been right (scale-not-thickness, wheel-lifts-early), because our checker counted leaves from 0 in books that start at 1; the printed page numbers showed it, and they are back. All 33 frontier links were compared with a picture of the page. `sources/check_quotes.py` now covers the frontier rows and counts leaves properly.
24. **"Half a mile" is ours. M.** `knowledge.json:125` gives a distance over a citation. The page cited gives none.
   `sed -n 125,129p knowledge.json`
   Change: drop the distance.
   **Now:** Fixed: distance dropped.

### The page, read as code
25. **The beat captions are fixed angles. W.** "Cut off" shows at 95 degrees and "Release" at 138 whatever the lever says (`page/src/main.js:79-80`). True: 81 and 114 at 45 %, 48 and 90 at 20 %. The release caption reads out 33 lb; the pressure when the exhaust edge opens is about 52. Lead is typed in as .29 (`:77`).
   `node validation/outsider/beat.mjs`
   Change: take the angles from `Gear.events` for the lever as set.
   **Now:** Fixed, ff14ad1: angles read from the valve as set.
26. **Promised, with no control. M.** Damper, grade and eccentric slip are in the physics or in `frontier.jsonl` "meet" lines and cannot be set. There are no cylinder cocks and no grate shaking, so clinker only builds. The 7,000 gal tender never runs dry. No code calls the `clinker` (2) or `broken` (3) cards.
   `grep -n 'eccSlip\|damper\|grade' page/src/ui.js; grep -c '"trigger"' knowledge.json`
   Change: add the control or drop the promise. Fail the build if a card has no caller.
   **Now:** Fixed in part: the build now fails if a card has no caller; clinker and breakage cards are called. No damper, grade or eccentric control.
27. **Drawn, not computed. M.** The engine's nod is a fixed 1.2 mm sine (`page/src/main.js:96`). The gas streaks are said to move "at the computed gas speed" (`page/src/steamfx.js:11`); the speeds are typed constants scaled by total gas. The open safety valve passes 3.2 kg/s, 423 lb/min (`physics/loco.mjs:25`), while the card shown says about 100. After the crown sheet fails, at 1 psi, the dial still shows 2,710 hp (d).
   `sed -n 11,20p page/src/steamfx.js`
   Change: drive them from the gas path, or call them decoration.
   **Now:** Fixed in part: streak speeds, safety valves and the dial after a failure are computed. The nod of the engine is still decoration.

### Fixed while this was being written, or found by others at the same time
- **"No No. 318 run was used for tuning" was not so.** Its clearance was chosen on its open runs. With the plant's printed 7 % instead of 14.4 %, power on the 14 in open runs is -9.1 % instead of +2.0 % and steam -12.0 instead of +6.1 (d). `README.md` now says so. It should also give the score at 7 %. `for c in .07 .144; do node validation/e3sd.mjs open $c; done`
- Steam up to 49 K below its boiling point for half of each turn, with no water formed (d). Fixed in `22a65f4`.
- E6s runs were read after 6 turns from a guessed wall temperature, still moving 3.5 K a turn (a). They now get 20, which is enough. The nozzle map (`analysis/edge/ensemble.mjs`) still uses 6, worth +0.7 % on steam. `node validation/outsider/turns.mjs`
- "Follow one breath" squeezed the cylinder to 854 psi by jumping the crank (d). Fixed.
- Knowledge cards could not appear because the page looked for `on` and the cards carry `trigger` (d). Fixed.
- ~~**CAD clashes.** An independent sweep of every solid against every other gives the same list as `fit_check.py`: frame through cylinder saddle 864 cu in, trailing truck bar in the rear drivers 114, guide yoke in the front drivers 57, firebox in the rear tyres 30, lifting arms in the links 18. The drivers cannot turn in the engine as drawn. `python validation/outsider/collide.py --still`, `--moving`, `--float`~~ Fixed in 083554e and 0e19977; the sweep itself has not been run again by an outsider.
- We blamed the reverse shaft passing through the barrel on the shaft height taken from the E6s. The boiler being drawn 4 in too low, found by others, explains it better.

### Minute by minute
On the plant at 47.3 mph unless stated. What a real one would do is a judgement from the sources in this repo and ordinary practice, not a measurement.
| Tried | What happened | A real one, and why |
|---|---|---|
| Opening scene, 45 %, fireman on | 201, 200, 199, 198, 196 psi at 1 to 5 min; 189 at 10; 184 at 13 | Holds 205 with the pops lifting. The plant ran it harder than this for a whole test. |
| Best run, 60 %, injector full | 199 psi, glass 76 % at 1 min; 196, 58 % at 5; 193, 45 % at 8; 191, 28 % at 12 | Holds 201 and a level glass. It is a printed test. |
| Start, 700 t, full gear, full throttle, dry | 2 mph at 7 s, 10 at 28 s, 22 at 1 min, 37 at 2, 46 at 3. No slip. 75,000 lb/h | Would probably slip at least once: the pull at the best crank angle is close to the grip. Pressure sags sooner. |
| Same, wet | Wheels 58 mph at 7 s, 82 at 35 s, 81 at 1 min; train 3.5 mph | The engineman shuts off within two turns, or the fire goes up the stack. |
| Throttle shut at speed | All readings NaN at 1.38 s | Pressure climbs, pops lift, the cylinders pull a vacuum and draw smokebox dirt, and she drifts for miles. |
| Standing, throttle shut, blower on (a) | NaN at about 1 s; the glass then fills to 207 % in 30 min | Pressure climbs slowly on the blower. |
| Injector off | 202 to 206 psi throughout; glass 64 % at 1 min, 33 at 4, 1 at 7; crown 737 °F at 9, fails at 9.96 | Pressure does rise when cold feed stops. But the glass bobs and surges before it empties; here it falls in a straight line. The time to failure is discussed above. |
| Injector on, light work (a) | Glass full at 12 min, water in the cylinders at 13, head off at 13.7 | Right in kind. Wet steam shows at the stack minutes before, and superheat falls first. |
| No coal (d) | 200 psi at 2 min, 193 at 5, 176 at 8, 151 at 11, 142 at 12; bed halved | Falls sooner and unevenly. Holes open first where the blast is strongest. |
| 200 scoops at once | 195 psi at 1 min, 206 at 4, then 202 to 206 to 10 | Black smoke, 30 lb down in five minutes, then clinker. |
| 60 % at 70 mph | 190 psi at 1 min, 184 at 2, 180 at 3, 176 at 4; 2,255 hp | The fall is right. But no man could feed that fire. |
| Backing (a) | -22 mph at 1 min, -36 at 2, as strong as forward | Pull about right. On the page the wheels turn the wrong way. |

### Pages opened
20 linked pages behind `validation/data`, `knowledge.json` and `machine.json` were read in full text or by eye. 30 quotations in `frontier.jsonl` were looked for by program on the page linked: 20 there, 4 one page out (fault 23), 6 not checked because the archive has no text file under that name. Every table value compared matches: L1s Table I, the April 1915 nozzle table, the June 1917 boiler maxima, the K4s and L1s rows of the 1938 table, March 1915 Table VI, July 1914 p347 except the truck wheels. The sealed E2a file and the sealed pages of Bulletin 5 were not opened.

## Second outsider
A second engineer who had no part in the work, 24 December 2026. **S** serious, **M** middling, **W** weak. "Sure" is how sure I am that it is a fault, not how much it matters. Nothing here has been mended by me. Scripts are in `validation/outsider2/`; run them from the top folder after `. ~/shop/env.sh`. Line numbers are for `af3261c` with the drawing edits then in hand; the tree moved while I read.

### Serious
1. **S. The nozzle study rests on boilers that the page's own boiler is not one of.** Each of the 50 had to make 45,250 lb of steam an hour on the L1s with the round nozzle. With the constants the page runs on (`physics/params.mjs:24-26`) ours stops at 31,394 and fails. Of 120 fresh draws 108 fitted the L1s curves and 14 passed that gate (13 %). The most steam with the round nozzle was 32,700 lb/h (middle of all that fitted) against 50,600 (middle of those kept). So the 50,000, and the "about 46 % more steam" that `analysis/edge/RESULT.md:24` calls firm, come from the gate and not from the L1s curves. The page says "we pushed the computed boiler with each nozzle ... 72,000 with the lugs, 50,000 with the round one" (`page/evidence.mjs:17`). The boiler a visitor is looking at makes 66,500 and 31,400. Put the round nozzle on it at the opening setting and it falls from 202 to 173 lb in 8 minutes.
   **Now:** mended. The page's nozzle study no longer rests on the 50 boilers. It now says what our own boiler does with the round nozzle (gives up at 31,000 lb), and why any such limit is slippery: near it, one per cent of jet moves the limit by eight (`node analysis/edge/loop.mjs`, prediction filed first). `analysis/edge/RESULT.md` says the 50,000 lb comes from the gate.
   The gate can be defended, since the plant did make that steam. But then the page's boiler is refuted by the same run, and nobody says so. `RESULT.md` comes nearest: a round jet set on the K4s run "stops our boiler near 30,000". The jet set on the L1s run does the same. `node validation/outsider2/edge_gate.mjs 2,3 60` (3 min), `edge_members.mjs`, `round_nozzle.mjs`, `live_long.mjs round 10`. Sure.
2. **S. Shop drawing PV-1 still letters "exhaust lap 5/16"** (`cad/drawings.py:107`, first line of text under the sketch). It is a clearance. This is the very fault at the top of this file, mended in the physics and left on the sheet a machinist would use. Read as lettered, release at 25 % cut-off moves from 58 to 76 % of the stroke and compression from 25 to 41 %. The sketch above the words shows a clearance, so the sheet contradicts itself. It also gives the 2 in port with no asterisk, which the sheet's own legend defines as "read from the 1914-15 prints"; this file ("Open, from the strength work") says it was scaled from the L1s print. `grep -n "exhaust lap" cad/drawings.py`. Sure.

### Middling
3. **M. Drift, and the cylinders go red hot, then melt.** Throttle shut and held at 80 mph: walls 450 °C at half a minute, 904 at 2, 1,189 at 5, steam pipe 1,371, gas up to 1,645. Coasting down from 60 mph on the road: walls 773 °C. Each cylinder end has 9,000 J/K of iron (`physics/engine.mjs:42`, no tag, no source), which is 19 kg, and no way to lose heat. `parts.csv` has 23,800 lb of cylinder castings, bushes and heads. The same pumping work put into those warms them about 20 °C in five minutes. This was hidden before by the NaN of fault 1. It mends itself within 20 s of opening the throttle, and power is not hurt. But "Follow one breath" prints the temperature of the steam in the chest (`page/src/main.js:95`), and after such a drift it would say some 2,500 °F. No check looks at a temperature. `node validation/outsider2/drift.mjs 80 5 plant`, `after_drift.mjs`. Sure.
   **Now:** mended. The thin skin is now backed by the casting, 23,800 lb for the four ends, through an inch of iron. After three minutes at 80 mph with the throttle shut the walls stand at 223 °C. Test-plant figures do not move, since they are taken in balance.
4. **M. The two sealed predictions do not show that the physics adds anything.** A plain fit to the open runs, no physics, does as well on No. 318: power +0.4 ± 5.0 % against our -1.0 ± 5.4, steam -0.6 ± 9.2 against +0.6 ± 9.3. On No. 5266 the yardstick was filed beforehand and won: power -1.5 ± 4.3 against -7.3 ± 3.4. `validation/E2a_PREDICTION.md` admits that; `README.md:49` leaves it out. In fairness the model had one or two tuned numbers where the fit has three to a group, and it predicts things a fit cannot. `python3 validation/outsider2/scores.py`. Sure of the figures.
   **Now:** said, in the README and on the page.
5. **M. The mean on No. 318 hides two opposite errors** (`README.md:48`). Steam "+0.6 %" is +5.6 % on the engine as built (14 in valves, 12 runs) and -8.1 % with the 10 and 7 in valves (7 runs). At 240 rpm and over with its own valves it is +10.7 %, worst +17.4. Power splits +2.1 and -6.2. Same command. Sure.
   **Now:** said in the README, with both halves.
6. **M. Our cylinders are too thrifty at every cut-off, not only early.** `README.md:62` owns to "about a tenth" of steam missing at early cut-off. Steam per horsepower hour, which nobody prints, is 8.8 % low over all 30 E6s runs: 13.2 under 30 % cut-off, 5.8 above. The power is 17 and 15 % high on tests 3832 and 3836. And the README's "-3 % above" 30 % cut-off is -4.4 by its own `validation/e6s_engine.json`. Anyone using the model for water or coal per horsepower should add that much. `node validation/outsider2/e6s_rate.mjs`. Sure.
   **Now:** said in the README: 9 % low, 13 below 30 % cut-off. Not mended.
7. **M. Draft in the firebox is 24 to 43 % too high in four of five groups.** L1s +24 ± 16 %, K4s +34 ± 22, star nozzles +43 and +29; only group B is near (+6). Record run: 4.5 in against 2.9 measured. Until `d289dfd`, made while I was writing this, nobody mentioned it; README and `analysis/even_beat/RESULT.md` now own to 25 % on the lugged runs, but not to the star runs or the record run. It matters most to the even beat, which asks someone to put a gauge in a firebox and promises 2.0 to 3.0 in at 47 mph, mean 2.5. The plant read 2.1 at that steam (test 4013). `node validation/vincent.mjs`. Sure.
   **Now:** said in the README: 24 to 43 % high, and 4.5 in against 2.9 at the record run. Not mended.
8. **M. The E6s route to "627 horsepower" is read past its data in all 50 boilers.** The hardest E6s run scales to 63,304 lb/h; the lugged steam is taken at 72,305 (`analysis/edge/ensemble.mjs`, sum). At the plant's own 65,400 the same route gives 451 (128 to 594). With coal held to the 170.6 lb of the record it gives 439 (178 to 611). The study lets the fire go to 400 lb/sq ft h; the star study stops at 200. The two studies give the same 1915 engine 72,300 and 64,600 lb of steam. `node validation/outsider2/edge_members.mjs`. Sure.
   **Now:** said in `analysis/edge/RESULT.md`: 451 (128 to 594) at the plant's own steam. The page uses 450.
9. **M. "Low and high are the 5th and 95th of 100"** (`analysis/edge/RESULT.md:22`) are of 50. `part1.json` is empty: seed 1 starts from the page's constants, which never pass (fault 1). Sure.
   **Now:** mended.
10. **M. The K4s round-nozzle row leaves out its own warning.** `README.md:54` prints power +7 %, draft +24 %. The script prints `SHORT -0.05` beside it: the boiler could not make the steam. `node validation/fit_jet.mjs`. Sure.
   **Now:** mended in the README.
11. **M. "No K4s or E6s run set any constant" (`README.md:42`) is not so for 4 of the 13 K4s runs.** Group B runs with tube loss x .735, taken from those runs' own Table II (`validation/vincent.mjs:8`). With L1s constants alone draft is +2.9 ± 9.6 % instead of -5.6 ± 8.4, gas -3.5 instead of -1.8. Neither better nor worse, but the sentence is false. `node validation/outsider2/constants_from_k4s.mjs`. Sure.
   **Now:** mended in the README; the sentence is gone from the page.
12. **M. The drawings and `parts.csv` order different parts.** Found by tracing ten parts through `machine.json`, CAD, sheets, `parts.csv` and `build.json`:

   | Part | Sheet | `parts.csv` or `build.json` |
   |---|---|---|
   | Valve gear bushes | phosphor bronze (ER-1, UL-1, `drawings.py:172`) | case-hardened steel or iron (lines 40, 44, 48, 50, 59) |
   | Crosshead shoe | 1/8 block tin (CH-1, `:65`) | lead base babbitt (line 25) |
   | Piston nut lock | two 3/8 pins, "printed" (PN-1, `:78`) | bent plate washer from the E6s (lines 18, 21) |
   | Piston on rod | shrunk at 400 °F, .004 to .005 (PN-1) | "press and nut" (`build.json:1375`) |
   | Valve rings | turned 1/16 large (PV-1, `:108`) | 3/32 large (line 33) |
   | Main rod | - | 730.55 lb computed, "finished to 690 1/2 lb" in the same row (line 2) |

   The main dimensions agree wherever I followed them: rod centres 129 and 83, piston 26 13/16, the centre lengths of the gear rods and levers, nozzle 38.19 sq in. The exceptions are 2, 18 and 19 here. Sure.
13. **M. A shop could not build from this, and three things stop it first.** The knuckle joint: SR-1 bores rod and fork a plain 7 in, then calls for a pin tapered 1 in 6, with no taper sizes, no pin sheet and no bush (`parts.csv:310` says the CAD has none). The link cannot be put in its bracket, because no arm unbolts (`parts.csv:136`, said only there). And there are no sheets for frames, cylinders, axles, boxes or boiler: 14 part sheets for the 331 rows of `parts.csv`. PV-1 has no sizes for the bull ring seat, follower or hubs. The README should say "valve gear, rods and piston only". Sure.
14. **M/W. The best star engine leans on a jet that gives more push than it has.** Its share is 1.049. At 1.00 the gain holds (3,568 ihp by my coarser run). At .95 the 64 sq in nozzle runs short of steam at 3,427, only 51 over the engine that was built, and 56 sq in becomes the best, +119. `RESULT.md` calls the share its least trusted number but does not show this. `node validation/outsider2/star_caps.mjs`. Fairly sure.
   **Now:** mended. No jet gives more push than it has: the share is held to 1. The gain stays (3,600 ihp at 64 sq in) and the cliff beyond it gets steeper (2,414 at 74). At .95 the best is 56 sq in, +120 (`node analysis/star/left.mjs best cap=.95`).

### Weak
15. **W. "595, the railroad's own figures"** uses the short run's 17.8 lb per horsepower hour. The two printed runs go from 17.8 to 20.5 as steam rises; read between them it is 18.5, and 687 is left for the nozzle. The choice leans toward the study's own thesis. Sure of the sum.
   **Now:** said: 687 is given beside 595.
16. **W. Jet alone** (measured gas put in) is right on average and wild run by run: ±20 % on the L1s, ±33 and ±35 on the K4s, group B -16 % on the mean. Fault 2's "Now:" line quotes only the -7 %.
   **Now:** said here, no more.
17. **W. The two adhesion models differ.** Dry .27 on the page, .30 in `analysis/adhesion.py:33`; wet about .12 against .20.
18. **W. Tail rod** 3 1/2 in drawn (`machine.json:878`, PR-1), 3 3/4 in the physics (`machine.json:11`, `params.mjs:7`). Fault 22, no "Now:" line, still open. About a quarter of one per cent of piston area.
19. **W. Link block** half length 2.3 in `machine.json:148`, 2.5 in `physics/valvegear.mjs:10`. The solids stood 9.2 in below the trunnion where the physics stops at 9.0; that part is being mended as I write.
20. **W. `tolerances/stack.py`** works with rod lengths to 1/32 in; the drawings ask .005. It describes a worn back shop, not the parts drawn.
21. **W. Port length.** The drawn valve bush has 34.2 in of port round it; the physics uses 29.9. `python validation/outsider2/cad_clearance.py`
22. **W. `CONTRACT.md:4`** says the right crank leads. The left does.
   **Now:** mended.

### The first list, checked again
Mended as claimed: 1 (90 s with the throttle shut, no NaN; but see 3 above), 3 (45 %: 202 lb for 5 min; 60.3 %: 197 lb for 11 min, 2,970 ihp), 4 (injector 70,000 lb/h), 7 (36 and 49 %), 8 (L1s clearance), 9 (cylinder heat and mass close to 0.00 % at three step sizes). Mended in part, as it says: 2 (jet) and 13 (starting in full gear still asks 76,700 lb/h). For 5 I read the new coal loss but did not run it again. 6 is mended: 200 scoops at once now take the boiler from 200 to 87 lb in 6 min. 11, 12 and 14 to 25, except 22, I did not check.

### What held
- Water and heat over a 110 s drive with throttle, notching up and a drift: water closes to 0.00 kg, boiler heat to 0.1 %. Gas side to 0.9 %. The superheater does not: gas gave it 86 MJ, the steam carried off 80, stored or lost I did not trace.
- Every README row I recomputed came out as printed, but for the -3 % in 6 above. The git history has both sealed predictions, and those of the star study, in before their results.
- Starting pull 44,700 lb mean at 5 mph; the railroad printed 41,845 and 44,460. 90 mph, back gear, every setting in the shop (3 min each, one by one and the bad ones together) and the MAKE IT YOURS example all stay finite and go the right way.
- Clearance volume of the cylinder as drawn: 8.7 % front, 8.1 back. The physics uses 8.3.
- The star study's 1915-to-1930s gain stands whatever the coal limit: 232 to 274 ihp. Its misses are owned up to.
- Even beat: its 47 mph row repeats (steady 100, four beats 99.9). It is honest that the jet law is assumed.
- Piston rod stress, 114,000 lb on 11.0 sq in = 10,370 psi against 10,400 printed.
