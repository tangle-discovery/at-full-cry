# Three questions this machine could decide

Nothing below has been run to an answer. One small result was already seen and is stated under question 3. Write each prediction down before the run.

## 1. How much of the K4s's 942 horsepower was the nozzle?

**The claim.** Railway Age Gazette, Mechanical Edition, April 1915, p. 199: four lugs in the nozzle, "the only change made", took the K4s from 2,241.5 to 3,183.9 ihp. The runs also differ in speed (37.8 and 47.3 mph) and cut-off (46.4 and 60.3 %).

**Runs.** K4s, 205 lb, jet constants from the L1s pair only.
1. Each nozzle at 37.8 and at 47.3 mph: lengthen the cut-off until the boiler falls short. Record ihp, steam, draught, back pressure.
2. The 1915 round-nozzle point (37.8 mph, 46.4 %) with the lugged nozzle, and the lugged point (47.3 mph, 60.3 %) with the round one.
3. The lugged nozzle's area with the round nozzle's jet constant. This separates shape from area.

The nozzle's share is the gap between the two limits at one speed. The rest is speed and cut-off.

**New evidence to test against first.** H. S. Vincent printed nine more runs of the same K4s with the same nozzle in January 1938, including the 1915 run itself (test 4054). They are in `vincent1938_altoona.csv`. Test 4059 made 37,803 lb of steam with 8.1 in of draught; the 1915 round-nozzle run made 39,977 lb with 5.7 in, at a slower speed. Vincent also gives gas flow, and there the boiler model is about a quarter low (1.20 against 1.61 lb of gas per lb of steam, L1s near 87 lb coal/sq ft h). Settle that before trusting the limits.

**Earlier answers.** None for this pair of runs. Strahl (1911) measured no gain from shape; Young (1933) a small one from the Pennsylvania's lugs; Altoona (1920) a large one in steam, at higher back pressure.

## 2. Should lead grow or shrink as the engine is hooked up?

**The claim.** Railway Mechanical Engineer. The Chicago & Alton set 1/4 in of lead in full gear falling to 1/16 in on centre (December 1928, p. 701). The Duluth, Missabe & Northern set 1/16 rising to 1/4 in (March 1929, p. 162). Each called it better. Hoecker said large lead harms starting (October 1929, p. 632).

**Runs.** Four settings of `valvegear.mjs`, made with `eccAdv` and the combination lever ratio: constant 1/4; Alton; Missabe; constant 1/16. Keep maximum travel at 7 in.
1. Starting: standing start, full gear, 48 crank positions. Least and mean starting torque.
2. Running: 30, 60 and 80 mph, cut-off adjusted so that all four burn the same steam (25,000 lb/h). Compare ihp.
3. Pound: at the same points, net force on the crank pin through 20 degrees either side of dead centre, piston inertia included. Record how sharply it reverses.

Alton is right if its setting wins 1 without losing 2, and softens 3. Missabe is right if the reverse holds. If ihp differs by less than 1 % at equal steam, both were arguing about the pound, not the power.

**Earlier answers.** Opinion only. The Alton later claimed no gain in power. No test of one setting against the other was found.

## 3. How far out must a valve be to waste a sixth of the coal, and would you hear it?

**The claim.** J. W. Hardy (Railway Mechanical Engineer, September 1919, pp. 515-516) lamed Southern Pacific engines on purpose and measured 9.1 to 18.3 % more oil, in gallons a trip. They still kept time, though they kicked and rode harder. He prints the cut-off at both ends of both cylinders for each test, at the foot of p. 516. Hal Stafford (September 1914, p. 462) says setters give up equal port opening to make the cut-off equal, and that 2 in of unequal cut-off is "usually" much less apparent, in the sound and on the indicator card, than 1/32 in of port opening. That is his opinion; he prints no test.

**Runs.** 30 and 60 mph, cut-off adjusted to hold 1,500 ihp.
1. `valveOff` from 0 to 1/2 in by sixteenths, one side and both. Then `eccSlip` from 0 to 10 degrees, one side.
2. For each: steam per horsepower-hour, work in each of the four cylinder ends, and height and spacing of the four exhaust pulses.
3. Stafford's pair: equal lead with unequal cut-off, against equal cut-off with unequal lead.

Hardy is supported if some setting costs 9 to 18 % and still makes 1,500 ihp. His warning about the ear is supported if the pulses then differ by less than about 10 %; that threshold is a guess, so print the pulses too.

**Already seen.** Off by 1/32 in at 60 mph and 25 % cut-off, steam per horsepower-hour changes by 0.1 %. Hardy's own cut-offs, run on our K4s, cost 0.2 to 5.5 % more steam, not 9 to 18 (`analysis/frontier_checks.mjs lame`). With the valves true, at 60 mph and 25 %, one end of the cylinder does 21 % more work than the other; with the valve moved 1/32 in, 10 %. So 1/32 in does show on our indicator card (`analysis/card_checks.mjs square`). The 2 in of cut-off has not been tried beside it.

**Earlier answers.** Hardy's is the only fuel test found.

## How far I looked

Text searches of Railway Mechanical Engineer and its predecessors 1914-40, Railway Age 1914-20, Master Mechanics' proceedings (about a dozen volumes, 1889-1915), Western Railway Club, ASME, Altoona bulletins 5-13, Goss, Organ 1907-12 and Illinois bulletins. The text is machine-read and some issues are poor, so a miss proves little. Not searched: British and French journals, Chapelon, the Altoona K4s bulletin, patents, and anything after 1940.
