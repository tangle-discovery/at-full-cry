# How much of the K4s's 942 horsepower was the nozzle?

**We cannot give one number, and we think we now see why nobody could. The loop from exhaust to fire multiplies. In our engine a jet 16 per cent stronger makes 64 per cent more steam, which is the whole step from the round nozzle to the lugs. Near the round nozzle one per cent of jet is worth eight per cent of steam, so "the most it would do" moves with anything that touches the jet.** By the railroad's own table the lugs are left with about 600 of the 942 horsepower. By our estimates it is 305 or 451. None of these rules out all of it.

## The loop multiplies (added 24 December, prediction filed first: ebc39ee)
Need and supply of air rise almost together as the engine is pushed. Where two lines nearly run together, a small push to one moves their crossing a long way. `loop.mjs`, K4s boiler, one nozzle area:

| Strength of the jet (share of its push that does work, as fitted) | Most steam, lb/h | One per cent more jet gives |
|---|---|---|
| 0.70 | 28,600 | 9 % more steam |
| 0.74 | 41,600 | 5 |
| 0.78 | 52,600 | 4 |
| 0.82 | 60,300 | 2 |
| 0.86, the lugs as fitted on the L1s | 66,200 | 2 |
| 0.90 | 71,600 | 1.6 |

| | Predicted | Came out |
|---|---|---|
| Gain at the round nozzle, per cent of steam for one of jet | 5 to 9 | 8 |
| Gain at the lugs | 2 to 4 | 1.8, just under |
| Jet needed from 39,977 to 65,400 lb | 10 to 18 % | 16.3 % |

So four small lugs could do what the railroad said. It also shows how little separates the two round-nozzle figures in the table: to go from the K4s's 39,977 lb to the L1s's 46,170 needs a jet 3 per cent better. A nozzle a little out of line would do it. And it shows why our own answers jumped about.

**A check against the plant.** At equal steam the plant read 39 per cent more pull with the lugs on the K4s (7.9 in against 5.7) and 22 per cent more on the L1s (10.5 against 8.6). Our two jets give 34 per cent at 39,977 lb. So the size of the step in the jet is about right; what multiplies it is the loop.

This rests on our boiler. The size of the multiplier would move with the way the fire takes in air at low rates, which we have checked against few runs.

## What the railroad printed
In April 1915 the railroad's journal printed "a comparison of the maximum results which were obtained" from the K4s with a round nozzle and with four lugs in it, "the only change made on the locomotives": 2,241.5 and 3,183.9 ihp. With the round nozzle, it says, "it was possible to obtain but" that much. Read so, all 942 belong to the nozzle. The same table prints the speeds, 37.8 and 47.3 mph, and the cut-offs, 46 and 60 %. Nothing was hidden: each run is offered as that nozzle's best.

We asked whether 2,241.5 was the round nozzle's best. The table itself gives a reason to doubt it. The L1s in the next column has the same boiler and the same 7 in round nozzle, and made 46,170 lb of steam an hour where the K4s made 39,977. At the K4s's own 17.8 lb of steam per horsepower hour, 46,170 lb is about 2,590 ihp. That leaves 595 for the lugs (our arithmetic, not the journal's). The two printed K4s runs use 17.8 and 20.5 lb; read between them at 46,170 lb it is 18.5, and 687 is left.

## What was done first
**Read this with care: part of the answer was put in at the start.** Each boiler was kept only if it could make 45,250 lb an hour with the round nozzle on the L1s, since the plant had. An outside engineer drew 120 fresh ones: 108 fitted the L1s curves and only 14 passed that gate. So the round nozzle's 50,000 lb below comes from the gate, not from the curves. The boiler on the page does not pass. Its round jet is about 6 per cent too weak for that run, and it stops at 31,400.

1. 50 boilers that all fit the L1s test curves, and can all make the steam the plant got from the L1s at the top. Each has slightly different fire, tube and draught constants.
2. For each one, the round and the lugged nozzle were set on L1s runs only. The K4s was not used.
3. The K4s boiler was then pushed with each nozzle until it could make no more steam.
4. That steam was turned into power at 47.3 mph by two routes that share nothing: our cylinder model, and the plant's own E6s runs at the same speed, scaled by cylinder volume.

| | low | middle | high |
|---|---|---|---|
| Most steam, lugged nozzle, lb/h | 69,639 | 72,305 | 79,668 |
| Most steam, round nozzle, lb/h | 45,518 | 49,580 | 60,371 |
| **Nozzle alone at 47.3 mph, our cylinders, ihp** | **-61** | **305** | **456** |
| **Nozzle alone at 47.3 mph, scaled from E6s runs, ihp** | **502** | **627** | **715** |

Counted against each route's own total, 2,241.5 to start, then what the round nozzle still had in it, then the lugs, the shares are 36 and 49 per cent. Low and high are the 5th and 95th of 50 (`part1.json` is empty: it starts from the page's own constants, which never pass the gate). **The 627 is read past its data:** the hardest E6s run scales to 63,304 lb/h and the lugged steam is taken at 72,305. At the 65,400 lb the plant got, that route gives 451 (128 to 594). The E6s route puts the K4s record run at 3,330 ihp where the plant measured 3,183.9, so it reads 5 % high; our cylinders put it at 3,046, 4 % low.

Neither part of this is firm. The 46 % more steam comes from the gate. The power is worse: At 47 mph the last 20,000 lb of steam goes in through a pipe and out through a nozzle that both push back harder than the flow grows, and the two routes disagree on how much is left for the piston.

## The prediction
Written before the first run (PREDICTION.md): nozzle 350 to 600, round-nozzle limit 2,600 to 2,850 ihp. One route came out below that, the other just above. The round-nozzle limit came out at 2,790 and 2,883.

## This is the fifth answer
1. 745: before the gas flow was corrected from Vincent's 1938 table, and with a wrong cylinder clearance.
2. About 1,200: from a spread that let in boilers unable to do what the plant did on the L1s.
3. 612 (476 to 721): with a steam pipe four times too free. A second code found that.
4. 308 and 616, with the second route added because the third answer had moved so far. It was then read as "a third and two thirds" by dividing both by 942, which mixes a computed gain with a measured one. An outsider caught that.
5. The table above, after the same outsider found the jet, the coal loss and a superheater sum at fault. The numbers hardly moved; the shares did.

Every change had a reason that did not depend on this question, but each was made after seeing a number. The lesson is in the spread: a single run of a model like this would have given any of these with a straight face.

## What does not fit, and why it matters
The K4s's own round-nozzle run made 39,977 lb of steam with only 5.7 in of draught. The round nozzle on the L1s behaves better than that. A round jet weak enough to give 5.7 in stops our boiler near 30,000 lb. Set the round jet from that run and the nozzle is worth 1,223 ihp (361 to 1,507) at 47.3 mph by our cylinders. We lean on the L1s because its round-nozzle run was not one of the two in question, but that is a preference, not a proof. Either something else also changed between the K4s runs, or our boiler asks for too much air at that rate.

## Evidence without a model
- The same boiler and nozzle made 46,170 lb under the L1s and 39,977 under the K4s. The first is no more than a lower limit: that run is also printed as a maximum.
- At equal steam the lugged nozzle pulled 7.9 in where the round one pulled 5.7 (K4s, 39,977 lb/h), and 10.5 against 8.6 (L1s, 46,170 lb/h). Lugged values are read between neighbouring runs.
- A six-point star nozzle later took the same K4s to 72,759 lb of steam an hour (Vincent 1938, test 440A). The lugged one's best printed is 65,400. The star came with a wider chimney and a clear smokebox (`../star/`).

## What would settle it
A K4s run at 47 mph with the round nozzle and cut-off lengthened until the pressure falls. Altoona Bulletin 29 may hold one. We could not reach it.

## Has anyone answered this before?
None found for this pair of runs. An independent reader who opened the source holds that the matter is settled, all of it the nozzle, because both runs are printed as maxima. That is the other side, and it is the simplest reading. Searched: the journal and its successors 1914-40, Railway Age 1914-20, a dozen volumes of Master Mechanics' proceedings, Altoona bulletins 5-13, Goss. Not searched: British and French journals, Chapelon, patents, anything after 1940. The text is machine-read, so a miss proves little.

Rebuild: `node analysis/edge/loop.mjs` (half a minute). The first study: `node analysis/edge/ensemble.mjs map`, then `run 1 10` to `run 6 10`, then `sum`. About three minutes.
