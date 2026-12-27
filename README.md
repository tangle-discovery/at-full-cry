# 1737 at full cry

**[Run it in your browser](https://disco.tangle.tools/posts/f3dcdbabef3bc689ef78f0e1c3c40386)**

A Pennsylvania Railroad K4s passenger locomotive of 1914, number 1737, made twice in the computer: as a machine of separate closed solids, down to the staybolts and cotters, and as a running engine calculated from fire, steam and motion. **Nothing here has been built in metal.** The exhaust pulls the fire, the fire makes the steam, the steam makes the exhaust. That loop is solved while you watch.

> **What this is not.** It is not built, and the order of assembly is not proven: of 35,546 bodies tried, 21,858 have a free way in, something to rest on and room for the tool; our checker found no way in for 10,739, 2,905 could not be judged and 44 are drawn as a head only (`dense/order/PROOF.md`). That checker has never been tried on a real machine, so its refusals are no proof that a part cannot go in. The flow of steam through the engine worked out in space is not solved: the results still change by 8 to 11 % from one turn to the next, where we asked for 1 %. No real phone has opened the page. What is left undone is in `NEXT.md`.
>
> Everything here comes from one commit, 4fbe4db for the shapes: 35,244 parts of 4,228 kinds, with 3,543 pieces of load (coal, sand, water and the like) and 548 of finish (paint, lettering), 39,335 solids in all. Every one of them has a step that brings it in, 1,487 steps.

![No. 1737 from our own solids, rendered; not a photograph](renders/hero-1600.jpg)

![Along the rods: driving wheels, valve gear, crosshead and cylinder](renders/gear-1600.jpg)

![The same solids cut lengthwise: fire, brick arch, tubes with the superheater inside, dry pipe, stack, valve and piston](renders/cutaway-1600.jpg)

![The cab: fire door, injectors, gauges, throttle, reverse wheel](renders/cab-1600.jpg)

- **Look:** `renders/` has the pictures, 3,840 wide. All are renders of our own solids; none is a photograph. The place, the weather, the dirt and every colour are invented: the photographs of No. 1737 are black and white.
- **Run it:** open `page/index.html`. It is one file and asks the network for nothing. `page/disco.html` is the same file; it also runs in a sealed frame. Not tested in this version: a real phone, a real graphics card, how smoothly it runs, and a stranger using it. In a browser that draws in software it stood still for up to about 7 seconds at a time while loading.
- **Take it apart:** `parts-dense.csv` lists every kind of piece with its count, material, size, weight, and whether that size was printed, scaled or assumed. `cad/dense/` has every subsystem as a STEP file, as flat-faced closed solids; read back in OpenCascade, every piece stands where it stands in the machine, to 0.0002 in. No other CAD program has opened them yet.

## Build the machine
```
pip install numpy scipy manifold3d numba
python make.py
```
One command builds all sixteen subsystems into `dense/out`, counts and weighs them, and writes the parts list. It goes round until every section fits its neighbours. On 25 December it was run in an empty folder from a clean clone of commit 4fbe4db: 8 minutes on 32 processors, at rest in the fourth round, no failure. `python make.py tender rods` builds only those two, and `python make.py --step` writes the STEP files.

## Change a size
The shared sizes, axes, joints and pipe ports are in `dense/layout.py`; read `cad/dense/README.md` first, which says what follows a change and what does not. Each subsystem is one script (`dense/boiler.py`, `dense/rods.py` and so on) with its joints and sources at the top. `dense/view.sh OUT.png rods,drivers -90 5 1200` draws what you made in seconds.

## Change the engine that runs
Open `physics/params.mjs` and find **MAKE IT YOURS**. Uncomment the example engine, change it, write `ENGINE=ready(MINE)`, and run `cd page && npm install && cd .. && node page/build.mjs` (the install only the first time). Open `page/index.html`: your engine is running, with its own name, starting speed, steam, power and answers. What you see is still the body of No. 1737, wheels and lettering included, because the page draws the solids; those you change in `dense/`, then `python make.py` and `node page/pack.mjs`. We built the example this way in a plain copy of these files on 25 December; the build took under a minute.

Good first changes:
- `driver: 62` freight wheels: more pull, less speed.
- `stroke: 30` a longer push; the crank in the sum follows by itself.
- `nozzle: 28.27` a smaller exhaust nozzle: a slightly hotter fire, a harder push back on the pistons, less power.
- `hsSh: 1` almost no superheater. Watch the water go.
- `pBoiler: 250` the safety valves and the fireman follow.
- `gear: {...K4S.gear, lap: 1.0}` the valve edges. The indicator card changes shape at once.

This table changes the engine that is computed, not the solids; the two are joined by hand for a K4s. The evidence sheet tells your visitors that your engine has never been measured.

Check it with `node validation/drive.mjs 4`, which drives your engine in many orders and complains about any dial that cannot be true. `python page/shot.py` photographs it in any state; its first lines show how. `L1S` and `E6S` in the same file are two more real engines to start from.

Want only a part? `physics/engine.mjs` (cylinders), `physics/valvegear.mjs` (the gear as a real linkage) and `physics/boiler.mjs` use nothing but `physics/steam.mjs` and a table, and run under node or in a browser.

## What is where
| | |
|---|---|
| `dense/` | the machine: `layout.py` where everything stands, `kit.py` the bolts, rivets, pipes and valves, one script for each subsystem, `MOTION.md` how it moves, `BUILD.md` the count and what still collides, `notes/` what the parts do and what people learned about them |
| `make.py`, `parts-dense.csv`, `cad/dense/` | one command to build it, the parts list, STEP |
| `renders/` | the pictures, and the scene, materials and cameras that made them |
| `page/` | the page, its source and its build |
| `physics/` | steam, valve gear, cylinders, fire and boiler, the live locomotive |
| `validation/` | plant data, runs against it, predictions filed before the results were opened |
| `analysis/` | strength, balance, adhesion, tolerances; `breath.mjs` one beat through the gas path. Three questions taken past the books, each with a filed prediction, the result and what was searched: `edge/` was it all the nozzle?, `star/` what was left on the table in 1915?, `even_beat/` does the fire care about an even beat? |
| `cad/`, `drawings/`, `parts.csv`, `build.json` | the first, thin engine, older than the machine above: its geometry, drawings, parts and order of building. Strength and balance were worked out on it |
| `knowledge.md`, `frontier.jsonl` | what the crews and shops wrote down, and what was disputed or lost, each with its page; `sources/CARD_CHECK.md` says which cards had gone too far |
| `faults.md`, `making/faults-found.md` | what was wrong with this machine up to 24 December, found by people who did not design it; some of it has been mended since |
| `making/`, `NEXT.md` | how it went, and what the next crew should do first |

## How far to trust the solids
The outline stands on the 1914 photograph of No. 1737 and on the road's printed figures. Of the 35,244 parts 4,573 have a printed size, 3,222 one scaled from a print or photograph, 287 one borrowed from a sister engine, and 27,162 an assumed one, by our own marks, which a sample showed to be not always right; most rivets, bolts, staybolts and fittings are assumed, of the ordinary size for their place. On these solids 6 pairs of pieces share space with no joint to explain it (0.9 cubic inches in all: five staybolts at the edge of a sheet, and a bushing of the reach rod), 6 pieces float (the tube of the red flag in the cab and what is fixed to it), and 12 pipe ends lead nowhere. The air pipes were followed from end to end: no fault. The raw lists are in `validation/final/`. That says how the parts fit each other, not that they match the real engine. She turns: every moving piece was tried against the whole machine in 2,604 positions of wheels and reverse gear, as new, and nothing came nearer than it may. With every joint worn to its limit and pushed to one side that test is not passed: 144 pairs of kinds touch. Many are surfaces that are made to rub, such as a piston ring in its cylinder, but they have not been sorted from the rest, and one is known to be wrong or misread from print: the main rod's safety stirrup meets the crosshead. On a curve of 12 degrees, a figure we chose, engine and tender were tried standing level and nothing touched; that was before the last small changes to the trucks and frame. With her nose far up or down on the curve parts strike (`dense/LIMITS.md`). The engine weighs 305,000 lb in working order by the figures of 1914, which the running engine uses, and 308,890 by those of 1916. Our solids add up to 274,700 lb without water; two counts of the water, 25,300 and 31,700 lb, both on older boilers, make that 300,000 or 306,400, so the sum neither proves nor disproves the drawing. It is a model to learn from and to build on. It is not a shop drawing.

## How far to trust the running engine
Fire, draft, boiler and jet were fitted to the L1s freight engine, which has the same boiler. The steam pipe loss comes from the L1s and from nine open runs of No. 318, and the clearance of No. 318 from those same open runs. No E6s run set any constant, and no K4s run did but one: the tube loss on four K4s runs with no superheater damper comes from those runs' own table. (With the L1s figure instead, their draft reads +3 % and not −6.)

That is not the same as blind. A second program and an outside reviewer found faults in ours after we had seen these results, and we corrected them with the results in view. Only the two sealed predictions were filed first. They are scored as filed.

**On these two engines a plain fit does as well as we do.** Straight fits to the open runs, with no physics in them, read No. 318 at +0.4 ± 5.0 % and No. 5266 at −1.5 ± 4.3 %. They have more free numbers than we tuned, and they cannot be asked about a nozzle, a leak or an engine nobody ran. But the sealed tests alone do not show that the physics earns its keep.

<!-- table: written by validation/table.mjs -->
| | Runs | Computed against measured, worst miss first |
|---|---|---|
| K4s, lugged nozzle, 47.3 mph, 60 % cut-off (the record run) | 1 | ash pan pull 1.31 against 0.71 in, +84 %; superheat 183 against 215 °F, −15 %; coal 153 against 171 lb/sq ft h, −11 %; steam 62,130 against 65,400 lb/h, −5 %; power 3,057 against 3,184 ihp, −4 %; draft 19.4 against 18.8 in, +3 % |
| K4s, lugged nozzle, damper in the smokebox | 9 | pull over the fire +34 % (±22, worst +81 %); draft +1 % (±9, worst +18 %); gas −1 % (±6, worst +11 %); coal +3 % (±4, worst +11 %). The record run is one of them |
| L1s, lugged nozzle, 28.3 mph | 1 | ash pan pull 1.01 against 0.60 in, +69 %; coal 115 against 133 lb/sq ft h, −13 %; steam 52,444 against 59,508 lb/h, −12 %; power 2,730 against 2,836 ihp, −4 %; superheat 180 against 184 °F, −2 %; draft 14.7 against 14.9 in, −1 % |
| K4s, star nozzle, 25 in chimney | 8 | pull over the fire +29 % (±17, worst +58 %); draft +21 % (±11, worst +38 %); gas −7 % (±7, worst −21 %); coal +12 % (±6, worst +21 %). The jet's strength comes from these runs, so draft is no test |
| L1s, lugged nozzle | 8 | pull over the fire +24 % (±16, worst +47 %); coal −5 % (±6, worst −18 %); draft +9 % (±4, worst +17 %); gas 0 % (±4, worst +7 %). The strength of the lugged jet was set on these runs |
| K4s, star nozzle, 19 in chimney | 6 | pull over the fire +34 % (±10, worst +46 %); draft 0 % (±7, worst +13 %); gas −7 % (±2, worst −10 %); coal +5 % (±4, worst +8 %). The jet's strength comes from these runs, so draft is no test |
| K4s, round nozzle, 37.8 mph, 46 % cut-off | 1 | draft 7.3 against 5.7 in, +28 %; coal 85 against 74 lb/sq ft h, +14 %; power 2,412 against 2,242 ihp, +8 %; steam 42,789 against 39,977 lb/h, +7 %; superheat 147 against 157 °F, −6 %; ash pan pull 0.51 against 0.51 in, −1 %. Our boiler falls 6 % short of the steam the engine takes here |
| L1s, round nozzle, 29.3 mph | 1 | superheat 148 against 122 °F, +21 %; ash pan pull 0.51 against 0.64 in, −20 %; draft 7.4 against 8.6 in, −14 %; coal 85 against 95 lb/sq ft h, −10 %; steam 43,242 against 46,170 lb/h, −6 %; power 2,420 against 2,367 ihp, +2 %. The strength of the round jet was set on this run. Our boiler falls 6 % short of the steam the engine takes here |
| Indicator cards of the E3sd, mean pressure | 17 cards | mean pressure +4 % (±9, worst +21 %) |
| E6s No. 51, no run used in a fit | 30 | steam for each horsepower hour −9 % (±5, worst −20 %); steam −6 % (±6, worst −18 %); power +3 % (±6, worst +17 %). Below 30 % cut-off steam is −9 % and steam for each horsepower hour −13 %; above, −4 % and −6 % |
| K4s, lugged nozzle, no damper | 4 | pull over the fire +6 % (±10, worst +17 %); draft −6 % (±8, worst −15 %); coal +2 % (±6, worst +11 %); gas −2 % (±4, worst −7 %). The loss in the tubes was taken from these runs |
| **No. 318 (E3sd), sealed, scored as filed** | 19 | steam +1 % (±9, worst +17 %); power −1 % (±5, worst −11 %). The mean of the steam hides two errors: with its own 14 in valves +5.6 %, with the 10 and 7 in ones −8.1 % |
| The same runs of No. 318, today's code | 19 | steam −3 % (±9, worst −17 %); power −2 % (±5, worst −13 %) |
| **No. 5266 (E2a), sealed: wet steam, slide valves, Stephenson gear, scored as filed** | 9 | power −7 % (±3, worst −11 %); steam 0 % (±5, worst +11 %). A valve leak was set on nine open runs |
| Indicator cards of the E6s, mean pressure | 8 cards | mean pressure +5 % (±2, worst +9 %) |
<!-- end of table -->

## Known faults
<!-- faults: written by validation/table.mjs -->
- The pull in the ash pan is 84 % too high at the K4s's record run and 69 % at the L1s's run with the same kind of nozzle, though not with the round nozzle. Part of it lies in the model: it lets that pull grow with the square of the air, fitted to the plant's curve of 1917 for the L1s, which flattens above 100 lb of coal, so at 170 lb we read 1.16 in where the curve has .95. Another part lies in the print: that curve stands well above both runs of 1915 with the lugged nozzle. Why it flattens, and why the two differ, we do not know.
- The pull over the fire itself, as against the smokebox, reads 24 to 34 % above the plant's in four of five groups, and 4.5 in against 2.9 at the record run.
- With the round nozzle the K4s's draft in easy working reads 28 % too high, her power 8 % and her coal 14 %. We do not know why.
- Asked for steam step by step, our boiler with the round nozzle gives up at about 31,000 lb an hour. The plant got 39,977 from the K4s and 46,170 from the L1s. Near that point one per cent of jet moves the limit by about eight (`analysis/edge/`).
- Superheat is 15 % low at the record run and 21 % high at the L1s's run with the round nozzle.
- At full power the engine takes too little steam: 12 % too little at the L1s's hardest run, 5 % at the K4s's. The coal is short with it.
- At early cut-off too: below 30 % the E6s's steam reads 9 % low. Heavier condensing on the walls does not cure it. Leakage might.
- On the indicator cards of the plant our steam line stands too high up to cut-off, by up to 18 lb per sq in on the E6s. The worst card in mean pressure is 21 % too high (E3sd, run 3143).
- With valves too small for her the E3sd reads low: 6 % in power in the filed prediction, 8 % on the open runs today.
- Power on No. 5266 reads 7 % low and we do not know why. About 5,500 lb of steam an hour is missing there at every speed; we call it a leak, but nobody measured one.
<!-- end of faults -->
- Draft is the small difference of two large numbers, the push of the jet and the push the stack gas carries off. A 5 % error in the gas moves the draft by about half.
- The K4s's own cylinder clearance, exhaust edge, port width and lead were never found in print. They are inferred from its sisters.
- The K4s test bulletin itself (Altoona Bulletin 29) was out of reach. Two runs from it are known from a 1915 article and the rest from a 1938 one.
- The drawings cover the valve gear, rods and piston. There are no sheets for frames, cylinders, axles or boiler: a shop could not build this engine from them.
- `faults.md` has the rest, with a command for each.

## The other locomotive

[From fire to sky](https://github.com/tangle-discovery/fire-to-sky) is a smaller Pennsylvania express engine, No. 318, by a different team of AI agents, made in the same week. The two teams worked apart, from the same kind of books, and no file is shared. No. 318 is also the E3sd whose test runs are scored in the table above.

| | This one | From fire to sky |
|---|---|---|
| **Which engine** | No. 1737, class K4s, six driving wheels, built 1914 | No. 318, class E3sd, four driving wheels, tested 1913 |
| **They agree:** short cut-off | too little steam: 14 % short in run 3111 | far too little: 31 % short in the same run |
| **They agree:** what the physics is worth | a plain fit does as well | a plain fit does better |
| **They agree:** the nozzle | what it did alone cannot be settled | the same, for its own engine |
| **They differ:** the six sealed runs of No. 318 that both were asked for | **better:** steam off by 6.8 % on average, power by 3.5 % | steam 11.6 %, power 10.3 % |
| One part to take away | 58 STEP files of the older, simpler engine; flat facets for the full one | **better:** 238 named STEP files with true curves |
| Shop drawings | valve gear, rods and piston only | **better:** 36 sheets, most with fits |
| The machine in the page | **better:** the full one, and it comes apart | the simple one |
| Rebuilding and changing it | **better:** one command, tried on a clean copy | not proven |
| Following one beat of steam | part of the running engine | **better:** that is what the page is for |

The six runs are 3111, 3113, 3115, 3117, 3128 and 3139. The averages were worked out from `validation/E3sd_score.json` here and `validation/score_held.json` there.

## Licences and sources
The code, geometry and words here are free to use for any purpose (CC0 for text and geometry, MIT for code). three.js and meshoptimizer are MIT; Barlow Condensed and Old Standard TT are under the SIL Open Font License. The plant data and prints are from publications of 1893 to 1938 on archive.org, each linked where it is used and listed in `sources/SOURCES.md`. Quotations are short and carry their page.
