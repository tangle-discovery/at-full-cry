# What the crews knew

45 things that people learned on engines like this one, set where a visitor would meet them on a run. Each has the words it rests on and a link to the page. `knowledge.json` holds the same rows for the page to load; `sources/check_quotes.py` looks up every quotation again.

These are what the sources say, not results of our model. Most are practice from 1903 to 1944, on many roads; a book giving advice is not a test. Every page was opened again on 24 December 2026 and the cards that went further than their page were cut back: `sources/CARD_CHECK.md` says what changed. "Our reasoning" marks what the page does not say. "Our model" gives a number of ours beside it, and the script that prints it.

## Starting away

Trigger: `starting`

**If she will not move on a little steam, something is wrong. Never force her. One man did, and a hammer left in the cylinder went out through the cover.**

Said of an engine leaving the shed with enough pressure in the boiler; the story is on p. 41. The commonest cause there, the book says, is a piston set so that it touches the cylinder head. Open the cylinder cocks first and let the water out.

> "Never force an engine."

[Sinclair, Locomotive Engine Running and Management, 1908, p. 40](https://archive.org/details/locomotiveengin03sincgoog/page/n90) (`never-force`)

**To find a knock, block the wheels, crack the throttle and swing the reverse. Watch each joint until one jumps.**

The source first puts one crank straight up or down. The steam then pushes and pulls the crosshead by turns. Our reasoning: standing still, the joints can be watched one at a time.

> "have the fireman open the throttle a little, and reverse the engine with the steam on"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 155](https://archive.org/details/locomotiveengin03sincgoog/page/n205) (`reverse-pound`)

**Lean out and watch the crank. On a slow, heavy pull, the place in the turn where steam blows tells you whether to suspect the right piston or the left.**

A leak shows most just after a stroke begins, when the steam presses hardest. So a blow as the right crank passes its front or back point is likely the right piston; past the top or bottom, the left. The source puts the four beats "a few inches" before those points.

Our model: At 80 per cent cut-off our four exhausts open about 35 degrees before those points; at 25 per cent, about 80 degrees before. The rule for the beats is for slow work with the lever well over (`analysis/card_checks.mjs beats`).

> "the chances will be that the right-hand piston needs to be examined"

[Sinclair, Locomotive Engine Running and Management, 1908, pp. 127-128](https://archive.org/details/locomotiveengin03sincgoog/page/n178) (`four-beats`)

**Almost every railroad, one writer said in 1914, had an engine that sounded lame with its valves set by the book. One end was often doing up to a fifth more work.**

Hal R. Stafford's view; he prints no test. His reason: setters made the cut-off equal at both ends and let the port openings differ. He would do the opposite. A difference of 1/32 inch in opening, he held, shows more than 2 inches of cut-off, in the sound and on the indicator card.

Our model: He could be right. At 60 mph and 25 per cent cut-off our K4s, valves true, does 21 per cent more work in one end than the other. Move the valve 1/32 inch and it is 10 (`analysis/card_checks.mjs square`).

> "sounds lame even when the valve setting report is perfect"

[Railway Age Gazette, Mechanical Edition, September 1914, p. 462](https://archive.org/details/sim_railway-locomotives-and-cars_1914-09_88_9/page/n13) (`square-lame`)

**Running forward, the driving box whose crank follows usually knocks harder. On most engines that was the left one. Where the left crank leads, it is the right.**

The source's reason: the leading box has already been eased across by the other cylinder when its own steam arrives; the following one is thrown across. The Pennsylvania's Juniata shop said in 1911 that it made engines with the left side leading "as standard practice" (`faults.md`), so ours is drawn that way and it should be the right box. We have found no K4s print that says so.

Our model: At 20 mph and 60 per cent cut-off the push on our following box reverses about five times as sharply as on the leading one, whichever side leads (`analysis/card_checks.mjs box`).

> "These conditions are reversed when the engine is running backward and the left is the leading crank"

[Fowler, Locomotive Breakdowns, 1903, pp. 87-88](https://archive.org/details/locomotivebreakd00fowl/page/n93) (`left-pound`)

## Putting coal on

Trigger: `shovel`

**Scatter the coal. Under a heap the ash soon fuses into clinker, and between the heaps cold air rushes straight for the tubes.**

The source's reason for the second half: that air never mixes with the burning gas. Our reasoning for the first: a heap chokes off its own air, and ash short of air melts more easily (see `clinker-air`).

> "Under these heaps, clinkers are prematurely formed"

[Sinclair, Locomotive Engine Running and Management, 1908, pp. 50-51](https://archive.org/details/locomotiveengin03sincgoog/page/n100) (`fire-heaps`)

**Hard firing wastes coal. On the test plant, engine No. 51 at her hardest sent up to a tenth of the coal's heat away as half-burned gas.**

Carbon monoxide, from coal burned with too little air. No. 51 was a class E6s. In the same thirty runs the boiler turned 90 per cent of the heat into steam at 39 lb of coal per square foot of grate an hour, and 49 at 148 (`validation/data/E6s_bulletin27_runs.csv`). The page does not say where the rest of the loss went.

> "the heat in the coal lost by the presence of CO increased to 10.4 per cent"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 210](https://archive.org/details/reportproceedin32unkngoog/page/n256) (`coal-lost-co`)

## A thick fire

Trigger: `thick fire`

**One fireman argued for a high bank of coal at the door. After a railroad test in 1908 showed him the figures, he changed to a low one.**

The high bank was tried once, on freight engine No. 2860: 6.9 lb of steam per pound of coal, where the other ten runs at that speed made 7.4 to 8.6. A low bank and a level fire came out the same. The report says this probably does not hold for deep, narrow fireboxes, or for every coal.

> "who formerly advocated this method of firing, changed to the small form of bank after seeing the results"

[PRR Test Department Bulletin 12, Bank versus Level Firing, 1912, p. 19](https://archive.org/details/locomotivetestin00penn_0/page/n740) (`bank-convert`)

**Why pile the coal high at the door? The test men thought it was to shield the fireman from the heat. But it hid the fire he was feeding.**

The report's own guess ("seems to be"), and its own reason: once the bank stands above the door, the surface cannot be seen. Its thermometer by the door read 116 F with a level fire and 99 F with a low bank. The high bank was not measured.

> "the firing must of necessity be performed in a haphazard manner, as the surface cannot be seen"

[PRR Test Department Bulletin 12, Bank versus Level Firing, 1912, p. 20](https://archive.org/details/locomotivetestin00penn_0/page/n741) (`bank-heat`)

**On a stoker-fired engine, keep the fire ten inches deep or less. Too deep? Rock the front grates, wait a little, rock the back, then feed less coal.**

The source's reason for the wait: not to disturb the whole fire at once. The course was written with the New York Central, for engines fed by machine. Ours is fed by hand.

> "The fire should be ten inches or less in depth."

[Course in Locomotive Firing, New York State, 1944, p. 106](https://www.railarchive.net/firing/p106.htm) (`depth-ten`)

## A thin fire

Trigger: `thin fire`

**On a sloping grate, vibration walks the fire forward and the back often goes bare. Look there when she rides rough or the speed changes.**

From pp. 100, 101 and 105. The source blames a change of speed, or the engine "riding rigid at high speed in short-running cut-off".

> "the vibration of the locomotive causes the fire to creep ahead on the grates"

[Course in Locomotive Firing, New York State, 1944, p. 105](https://www.railarchive.net/firing/p105.htm) (`creep`)

**A very bright fire with the pressure dropping can mean a thin spot beside it. On stoker engines that was how men found one they could not see.**

The spot is under the plate that spreads the stoker's coal, and the bright fire just ahead of it. The source gives no cause. Our reasoning: air rushing through the thin place fans the coal next to it.

> "If the boiler pressure drops and the fire directly ahead of the distributing table has an especially bright appearance"

[Course in Locomotive Firing, New York State, 1944, p. 104](https://www.railarchive.net/firing/p104.htm) (`bright-spot`)

**Before patching a hole in the fire, ask the engineer to ease off. Otherwise the blast can carry coal forward and plug the spark netting in the smokebox.**

The source's reason, on p. 105. Page 100 says what does the plugging: cinders and unburned coal carried over.

> "or, if necessary, close the throttle so that the pull on the fire will be decreased"

[Course in Locomotive Firing, New York State, 1944, p. 105](https://www.railarchive.net/firing/p105.htm) (`ease-before-patch`)

## Clinker

Trigger: `clinker`

**Clinker is ash melted into slabs. Too little air helps to make it, and railroad men reported curing many bad cases by opening up the ash pan.**

The reason given by S. W. Parr: iron in the coal melts easily when it is only half burned; with enough air it burns on to an oxide that does not. Members added that sulphur, ash and a dirty boiler were not the sole causes.

> "Many cases of bad clinkering and honeycombing have been eliminated by giving the ash pan more opening."

[Railway Age Gazette, Mechanical Edition, June 1914, p. 284](https://archive.org/details/sim_railway-locomotives-and-cars_1914-06_88_6/page/n7) (`clinker-air`)

**Look for the dark patch. Rock the grate: the part of the fire that moves with it shows how big the clinker is.**

The source: open the grates under it to break it and let air through; the rake is a last resort. Where coal tends to clinker, p. 108 says to keep the rake for emergencies, and p. 104 warns that it can mix unburned coal with the ash.

> "by the area of the fire which moves when the grates are rocked"

[Course in Locomotive Firing, New York State, 1944, pp. 106-107](https://www.railarchive.net/firing/p107.htm) (`clinker-dark`)

## Pressure falling, even while coal is added

Trigger: `pressure falling`

**Good fire, no steam? Look for air leaking into the smokebox, above all around the steam pipes. That air never went through the fire.**

The writer ran the government's fuel saving office. He calls a smaller nozzle, the usual false cure, crippling the engine. Our reasoning: air that leaks in uses up the pull of the exhaust without burning any coal.

> "A locomotive suffering from front end leaks invariably fails unless her guardians have compromised with her cost of keep and earning power by choking the nozzle."

[Railway Mechanical Engineer, October 1919, p. 584](https://archive.org/details/sim_railway-locomotives-and-cars_1919-10_93_10/page/n19) (`front-end-leak`)

**Little of the pull reaches the coal. On No. 51 at her hardest, a fifth drew air through the fire, 40 per cent went on the tubes, 37 on the smokebox plates.**

One run at 15 inches of water, class E6s. A sister with shorter tubes, No. 89, split it 18, 30 and 51.

Our model: Our gas path, fitted to another class, gives 21, 43 and 36 for the same run, and 22, 45 and 33 for the K4s at its record (`analysis/card_checks.mjs draft`).

> "37 per cent in drawing the gases from the back to the front of diaphragm"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 210](https://archive.org/details/reportproceedin32unkngoog/page/n256) (`draft-budget`)

**Shut the injector a while and the pressure climbs. The cold water was taking about a third of the fire.**

The book means an injector feeding as fast as the engine uses water. It calls the hot water in the boiler a store of heat, to be spent on the hard work and put back when the pressure has recovered. Our reasoning: never spend what covers the firebox roof.

Our model: Warming water from 70 F to boiling at 205 lb takes 28 per cent of the heat in the steam it becomes (`analysis/card_checks.mjs feed`).

> "a third less heat is required from the fire than would be needed were the injector feeding"

[Prior, Twenty Lessons in Locomotive Fuel Economy, 1918, p. 58](https://archive.org/details/twentylessonsinl00prio/page/n61) (`injector-third`)

## Safety valves lifting

Trigger: `safety valves lifting`

**A roaring safety valve is coal thrown away. One 2½ inch valve blows off 100 pounds of steam a minute, the work of 15 pounds of coal.**

The source blames a carelessly managed fire, mostly on a side track or downhill, and says the injectors, dampers and fire door can prevent it all. Ten minutes a day on each of 1,000 engines, it reckons, is 75 tons of coal a day.

Our model: One of our 3 1/2 inch valves passes 146 lb of steam a minute, about 19 lb of coal. Its lift is assumed (`analysis/card_checks.mjs pop`).

> "represents the evaporation caused by burning 15 pounds of coal"

[Henderson, Locomotive Operation, 1904, p. 439](https://archive.org/details/locomotiveopera00hendgoog/page/n451) (`pops`)

**Inspectors watched through windows in a steaming boiler. When the safety valves lifted, the water rose an inch or two around the edges of the firebox.**

A small switching engine, standing, tested for the federal Bureau of Locomotive Inspection. Our reasoning: a test tap in the back of the boiler, tried at that moment, reads too high.

> "When the safety valves lifted, the water rose with fountain effect"

[Railway Mechanical Engineer, October 1920, p. 631](https://archive.org/details/sim_railway-locomotives-and-cars_1920-10_94_10/page/n14) (`pops-lift-water`)

## Water over the top of the glass

Trigger: `priming`

**Open a gauge cock, the test tap on the boiler, and listen. Steam whistles, water rushes, and foam makes a choked flutter.**

Our reasoning: foam can fill the glass and look like water, so the ear helps where the eye is fooled.

> "It does not make the clear whistling noise of steam nor the rushing noise of water, but a choked flutter"

[Fowler, Locomotive Breakdowns, 1903, p. 109](https://archive.org/details/locomotivebreakd00fowl/page/n114) (`flutter`)

**The steam thermometer is a finer warning than the pressure gauge. A sudden drop, or a needle that wavers, means water is being carried into the superheater.**

The source adds that a slow drop means a bad fire or a poor draft. Not everyone wanted one: of fifteen who told the Master Mechanics in 1915 that they had tried it, nine were against it except for tests or teaching (Proceedings, p. 268).

> "indicates that water is being carried over into the superheater units"

[Course in Locomotive Firing, New York State, 1944, pp. 126-127](https://www.railarchive.net/firing/p127.htm) (`pyrometer-first`)

**Water carried over into the superheater washes the oil off the valves and cylinders. It can end in broken pistons, broken cylinder heads and bent rods.**

The committee's rules 38 and 51. The cure, from the New York State course of 1944, p. 120: ease the throttle and open the cylinder cocks.

> "thus washing off the lubricant from the valves and cylinders"

[American Railway Master Mechanics' Association, Proceedings, 1915, pp. 278 and 280](https://archive.org/details/reportproceedin32unkngoog/page/n326) (`washes-oil`)

## The crown sheet uncovered

Trigger: `crown bare`

**Men were taught to trust the test taps on the boiler over the glass. Windows in a steaming boiler showed those taps could read 4 inches high.**

The source: water climbs the hot back wall of the firebox, where the taps are screwed in, while the glass shows the level further ahead. This was a small switching engine. On two road engines the rise was put at 9 inches and at 12 to 13 (pp. 630 and 631).

> "practically all enginemen have been taught to rely on the gage cocks in preference to the water glass"

[Railway Mechanical Engineer, October 1920, p. 632](https://archive.org/details/sim_railway-locomotives-and-cars_1920-10_94_10/page/n15) (`fountain`)

**An open throttle makes water stand taller, because it is full of bubbles. Shut it slowly and see what you really have.**

The source's reason: with steam rushing out, the water bubbles freely; shut the throttle and it turns "solid". Watched through windows in 1920, the water in a small engine rose 1 to 1 1/2 inches as the throttle opened (Railway Mechanical Engineer, October 1920, pp. 631-632). Our reasoning: the trap is the top of a hill, where the throttle closes and the front end tips down.

> "The true water level is indicated when the throttle is closed"

[Course in Locomotive Firing, New York State, 1944, p. 119](https://www.railarchive.net/firing/p119.htm) (`light-water`)

**Kill the fire before the water falls below the firebox roof. Drop it; or, where stirring it is a danger, smother it with wet earth or wet fine coal.**

The source ranks them. Knocking the fire out works best. If the burst of heat from that is a danger, smothering is safest. Drenching it with water is the last resort, because cold water on hot steel sheets can crack them.

> "quench the fire before the water gets below the crown-sheet"

[Sinclair, Locomotive Engine Running and Management, 1908, pp. 94-95](https://archive.org/details/locomotiveengin03sincgoog/page/n144) (`quench`)

**Six times, different engineers reported this boiler foaming. It was not washed. Then the crown sheet, the roof of the firebox, overheated and failed.**

One line from the federal boiler inspector's accident reports; it says no more than this. Our reasoning: foam makes the water look higher than it is, so nobody sees the roof go bare.

> "reported six times by different engineers prior to accident, but boiler not washed"

[Railway Mechanical Engineer, August 1919, p. 461](https://archive.org/details/sim_railway-locomotives-and-cars_1919-08_93_8/page/n6) (`six-reports`)

**From 1916 to 1922 welded seams figured in 22 per cent of crown sheet failures but 44 per cent of the fatal accidents. A tearing seam makes the explosion worse.**

A. G. Pack, the chief federal inspector, to the boiler makers. Low water was said to be the first cause; the failing seams, he held, greatly increased the violence. In 63 of 81 such failures the weld gave way.

> "these seams have been involved in 22.1 per cent of the crown sheet failures"

[Railway Mechanical Engineer, July 1922, p. 414](https://archive.org/details/sim_railway-locomotives-and-cars_1922-07_96_7/page/n37) (`welded-seam`)

## The wheels slip

Trigger: `slip`

**Do not sand slipping wheels with the steam on. Shut off, sand, then open again. Stop the main wheels suddenly and the momentum of the others can bend the rods.**

The source's own reason. Our reasoning: the same energy, taken up slowly by the rail, does no harm.

> "the trailing wheels may bend the side rods"

[Fowler, Locomotive Breakdowns, 1903, pp. 168-169](https://archive.org/details/locomotivebreakd00fowl/page/n174) (`sand-catch`)

**After a bad slip, look at the fire. Slipping wheels can tear holes in it, and the holes must be filled by hand.**

The source gives no reason. Our reasoning: the exhausts come faster and the pull on the fire jumps.

Our model: At full throttle and 75 per cent cut-off, the jet up the stack is five times stronger with the wheels spinning at 40 mph than at 8 (`analysis/card_checks.mjs slip`).

> "Holes may be torn in the fire if the wheels of the locomotive slip"

[Course in Locomotive Firing, New York State, 1944, p. 101](https://www.railarchive.net/firing/p101.htm) (`slip-fire`)

**Look for your own leaks first. Engines have stalled on hills on rail wetted by their own dripping pipes and cocks.**

The source: driving wheels hold less on half-wet rails than on clean, dry ones, and the drip lands just ahead of them. "Hundreds of engines", it says, have stalled this way.

> "every engineer should endeavor to prevent the wetting of the rails by leaks from his engine"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 61](https://archive.org/details/locomotiveengin03sincgoog/page/n111) (`own-drip`)

**A light sprinkle of sand often stops a slip as well as a heavy coat. The heavy coat drags on every wheel of the train and grinds into the bearings.**

The source likes it to pulling a wagon through gravel. It speaks of plain hand-worked sand boxes; newer engines, it says on p. 63, already measured the sand out.

> "every wheel on the train gets clogged with the powdered silica"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 62](https://archive.org/details/locomotiveengin03sincgoog/page/n112) (`sand-light`)

## A slip that runs away

Trigger: `fast slip`

**If one side rod breaks, take down the good one on the other side too. Alone, it has no leverage at dead centre and may break too.**

The source: at dead centre one rod alone cannot turn the wheels. Start there, above all if the main wheels slip, and the strain can break it; with a little slack it may even roll the rear wheels backwards. Our reasoning: two rods a quarter turn apart cover for each other.

> "the side rods on both sides of the engine are to be taken down"

[Fowler, Locomotive Breakdowns, 1903, pp. 72-73](https://archive.org/details/locomotivebreakd00fowl/page/n77) (`both-rods`)

## Long cut-off at speed

Trigger: `cut-off long at speed`

**At speed, open the throttle wide and cut the steam off early in each stroke. At 1,500 horsepower on class E6s that saved a fifth of the coal.**

2.52 lb of coal per horsepower hour at 40 per cent cut-off and part throttle, 2.02 at 20 per cent and full throttle, read from the plant's curves of 1913. The committee excepts starting, drifting, and running fast on very little steam.

Our model: Of the steam alone the plant saved 16 per cent. Our E6s saves 9 at 47 mph and 14 at 66 (`analysis/card_checks.mjs throttle`).

> "operating with a full throttle opening and a short cut-off than with a partial throttle opening and a longer cut-off"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 267](https://archive.org/details/reportproceedin32unkngoog/page/n313) (`full-throttle`)

**Making the draft costs power. One huge Santa Fe engine at 25 mph spent as much power pushing out its exhaust as it had left to pull the train.**

A Mallet, two engines under one boiler: 950 horsepower each way, winter of 1909. The speaker, who wanted fans instead, called it a defect of the type. On an ordinary freight engine tested beside it the loss was "not appreciable except at high speed".

Our model: Our K4s spends 6 per cent of its cylinder power this way at 25 mph and 17 at its record run (`analysis/card_checks.mjs back`).

> "an equal power was required to draft the boiler"

[Railway Age Gazette, Mechanical Edition, January 1915, p. 6](https://archive.org/details/sim_railway-locomotives-and-cars_1915-01_89_1/page/n5) (`exhaust-eats`)

## Fast running: the wheel on the rail

Trigger: `hammer blow`

**Goss fed wire under wheels on a test stand to see if they ever lifted. One with too heavy a counterweight did, near 60 mph. One weighted by the usual rules never did.**

The wheel that lifted carried about half as much counterweight again as the usual rules gave; Goss thought such wheels not rare on the road. At 59 mph it barely touched the wire, at 63 it left it for 40 inches. It rose slowly and came down fast.

Our model: Our K4s would lift its main wheel first, at about 108 mph (`analysis/hammer.py`).

> "the wheel parted contact with this wire, and did not again touch it"

[Goss, Locomotive Performance, 1907, pp. 328-331](https://archive.org/details/cu31924004619502/page/n352) (`wheel-lift`)

**Even where it presses hardest, a fast wheel is not in steady contact with the track. It lands in a run of tiny blows.**

Goss's evidence, from a test stand: at high speed one chisel nick on the tyre printed twice on the wire, about an eighth of an inch apart. He put it down to the spring of the metal at the point of contact, not to the whole wheel bouncing.

> "is a rapid succession of impacts"

[Goss, Locomotive Performance, 1907, pp. 331-332](https://archive.org/details/cu31924004619502/page/n355) (`wheel-chatter`)

**Do not throw water on a hot crank pin that runs in grease. The grease is made with lye, which dissolves in water, and the pin is left with none.**

The source's reason. On a pin that runs in oil with soft-metal bearings, it says, off-and-on water can clog the oil feed and shrink the pin unevenly; steady water, begun before the metal starts to melt, does no harm.

> "the application of water to a pin will remove the "grease" and destroy lubrication"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 374](https://archive.org/details/locomotiveengin03sincgoog/page/n426) (`grease-pin`)

## Throttle shut at speed

Trigger: `throttle shut at speed`

**With water in the superheater, shutting the throttle does not stop the steam. It goes on boiling there and pushing.**

The committee's reason for its rule that a superheated engine must not be moved without air pressure and working brakes: she "is not under control". Our reasoning: men were used to a throttle that meant stop.

> "will flash into steam, even after the throttle is closed"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 280](https://archive.org/details/reportproceedin32unkngoog/page/n326) (`valve-ghost`)

**Leave the throttle just cracked while drifting. Shut tight, the pistons become pumps and suck smokebox gas into the cylinders.**

The committee's reason. It adds: close the throttle completely just before the full stop. What the gas does to the oil is not on this page; see `carbon-from-smokebox` in `frontier.jsonl`.

Our model: At 60 mph and 25 per cent cut-off our cylinders draw in 37 lb of smokebox gas a mile with the throttle shut. A crack of 2 per cent brings it to 24, not to nothing (`analysis/frontier_checks.mjs drift`).

> "keep the throttle slightly open when drifting or making stops"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 281](https://archive.org/details/reportproceedin32unkngoog/page/n327) (`drift-suck`)

**Do not climb on low water and then flood the boiler at the top. With steam shut off, cold feed chills the flues and firebox.**

The source: a boiler low in water is easily cooled, and with steam shut off little heat comes through the tubes to meet the chill. If you must feed, keep the blower going.

> "plunge cold water into the hot boiler"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 65](https://archive.org/details/locomotiveengin03sincgoog/page/n115) (`chill-flues`)

**Coasting with the feed on, the gauge can flatter you. The water may cool by many degrees while the gauge still shows full pressure.**

The source: with the throttle shut the water hardly circulates. It adds that the textbooks say this cannot happen and that every engineer on a hilly road has seen it. The Master Mechanics' rules of 1915, p. 278, say the rest: open the throttle, the cool water starts to move, and the pressure drops.

Our model: Our boiler is one well-stirred pot, so it cannot show this.

> "the temperature of the water may be reduced many degrees, while the steam continues to show its highest pressure"

[Sinclair, Locomotive Engine Running and Management, 1908, p. 66](https://archive.org/details/locomotiveengin03sincgoog/page/n116) (`gauge-lies`)

**When the throttle shuts for a station, put the blower on lightly and open the fire door half an inch. It stops a great cloud of black smoke.**

The source: this lets a little air in above the fire. Our reasoning: fresh coal goes on giving off gas after the exhaust stops pulling, and the gas needs air to burn.

> "put on the blower lightly and open the fire door"

[Swingle, Cyclopedia of Locomotive Engineering, 1919, p. 15](https://archive.org/details/cyclopedialocom00swingoog/page/n14) (`door-crack`)

**Blower on, throttle shut: check that the superheater damper has closed. With no steam flowing through them, the superheater tubes can burn out.**

The source's reason. The damper keeps the fire's gas off those tubes. A counterweight on the right side of the smokebox shows it: up is open, down is closed.

> "the superheater tubes are apt to be burned out, due to no steam circulating"

[American Railway Master Mechanics' Association, Proceedings, 1915, p. 282](https://archive.org/details/reportproceedin32unkngoog/page/n328) (`damper-units`)

## Something breaks

Trigger: `broken`

**Tap each of the bolts that tie the firebox walls together. A sound one rings solid, a cracked one hollow. No book can teach it; only practice can.**

The source: they are most apt to break in the upper rows at the front, where the hot inner sheet and the cooler outer one move most against each other and bend the bolt each time.

> "If a hollow sound is given out, the staybolt will undoubtedly be found to be cracked"

[Fowler, Locomotive Breakdowns, 1903, p. 122](https://archive.org/details/locomotivebreakd00fowl/page/n127) (`stay-ring`)
