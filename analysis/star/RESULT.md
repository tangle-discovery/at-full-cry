# Was it the star, or the chimney? And what was left on the table in 1915?

**By our sum the star earned what it was given, about 11 per cent more gas, and our prediction failed.** The sum is loose: it allows 3 to 16. And the star was the smaller part of the story. By our engine the whole 1930s front end was worth about 275 horsepower to No. 1737 at 47 mph, 9 per cent, and the star at most 90 of them. At 70 mph the whole is 415. The rest came from a wider chimney, an unobstructed smokebox and leaving out a damper.

## 1. The star
H. S. Vincent compared one K4s boiler with a lugged nozzle (his "B") and with a six-point star ("B1"). "Both locomotives have exactly the same smokebox arrangement", he wrote, and at a pressure drop of 10 lb he gave 4.2 per cent of the extra gas to the larger opening and 12.1 per cent to "nozzle contour" ([Railway Mechanical Engineer, February 1938, p. 53](https://archive.org/details/sim_railway-locomotives-and-cars_1938-02_112_2)).

By that he means the plates and netting. His drawing shows that the chimney changed too, which he does not mention ([January 1938, p. 5, Fig. 1](https://archive.org/details/sim_railway-locomotives-and-cars_1938-01_112_1/page/n6)). Over the star it is 19 in at the waist. Over the lugs it measures about 17½ on the same drawing. We thought the chimney had earned half the star's credit, wrote that down (`PREDICTION.md`, 1cc4c54) and ran the sum.

| At a drop of 10 lb, extra gas | Predicted | Came out | When the unknowns are shaken |
|---|---|---|---|
| Larger opening | 3 to 6 % | 1.4 % | 0.6 to 2.1 |
| Wider chimney | 4 to 9 % | 0.3 % | −1.8 to 5.9 |
| Easier path through smokebox and fire | 3 to 8 % | 3.9 % | 3.0 to 4.6 |
| **The star's shape** | **3 to 8 %** | **10.8 %** | **3.0 to 15.9** |
| All of it (Vincent 16.3) | 13 to 19 % | 16.4 % | 12.4 to 21.0 |

We had said that if the shape still earned 10 per cent in every order of making the changes, Vincent was right. It earned 10.6 to 11.0. The wider waist did nothing for him because the new chimney also flared less: 19 to 23¼ in, where the old one went from 17½ to 24. Our hand sum had left the flare out.

It is not a tight answer. The chimney bores are read off a drawing to about a third of an inch, and what a flare gives back is assumed. Together they let the shape earn anything from 3 to 16.

**A model says the opposite.** E. G. Young put a star on a quarter-size smokebox in 1935, with one chimney for every nozzle. Read off his chart, it moved 0 to 9 per cent *less* air than a plain round hole passing the same steam. So on the model the shape earned nothing, and on the engine 11 per cent. His star was slots in a flat plate, and its steam was estimated; Altoona's was a long casting, wider for its chimney. Sources and searches: `SEARCH.md`.

**We tried a reason, and it failed.** A better shape can only win back what the old one wastes. If a plain hole on the model already gave the air nearly all of its jet's push, a star had nothing to win there. We filed that (8a4e6ad: a share of 0.95, and wrong if the 1½ in round hole came under 0.88) and ran Young's own readings through the same sum. The first run said 0.96 and we wrote "held". Then the reader who had found the bulletins checked our inputs against the page. Two were misread: the steam reached the nozzle superheated, not wet, and the chimney is 4⅞ in at the top, not 4⅝. Put right (`model.mjs`):

| | Exhaust pressure | Share of the jet's push that reaches the gas, if the flare gives back 0.96 | if 0.6 |
|---|---|---|---|
| Model, round hole 1¾ in | 2 lb | 0.96 | 1.04 |
| 1⅝ | 2.8 | 0.92 | 0.99 |
| **1½, his standard** | 3.8 | **0.87** | 0.94 |
| 1⅜ | 5.6 | 0.85 | 0.92 |
| 1¼ | 8 | 0.77 | 0.83 |
| Model, four lugs; four holes; bar | 4 to 4½ | 0.84; 0.90; 0.94 | 0.91; 0.98; 1.01 |
| Engine, lugs, three groups | 2 to 19 | 0.80, 0.82, 0.89 | 0.93, 0.95, 1.03 |
| Engine, star B1 | 3 to 22 | 1.03 | 1.14 |

**A share above 1 cannot be.** The star's says that the sum is off by at least 3 per cent there, and by 14 if flares give back little. What a flare gives back matters more than most of the differences in this table, and nobody measured it.

As filed, the idea fails. The evidence against it is weak, not strong: with a poor flare the 1½ in hole reads 0.94 and would have passed. On either reading the model wasted about as much as the engine, so why the star won on one (11 per cent, or anything from 3 to 16) and not on the other is open. The share also falls as the hole gets smaller or the pressure higher, on the model and on two of the engine groups, so shapes can only be compared at like size and like pressure.

The nearest anybody came to our idea, as far as we found, is Gustav Flügel on jet pumps in 1939: a split jet pays where the mixing tube is too short for a single one. All these chimneys are short, about four widths, on the model and on the engine. It does not separate them (`SEARCH.md`, section 7).

## 2. What was left on the table
Altoona also tried this boiler with a star of 48 sq in, a chimney 25¼ in at the waist and no baffle plate across the smokebox ("B2"). We put each front end on No. 1737 in the model and lengthened the cut-off until the fire could do no more.

| 47.3 mph | Most power | Gain |
|---|---|---|
| 1915: lugs, 17 in chimney, baffle plate, damper | 3,131 ihp | |
| The superheater damper taken out | 3,159 | +28 |
| Star, 19 in chimney | 3,247 | +88 |
| Star, 25 in chimney, open smokebox | 3,407 | +160 |

"No more" means the boiler falls short, or the coal passes 200 lb per sq ft of grate an hour. The hardest run printed is 186, so the last two rows are limited by coal, not by air.

**The filed prediction** (8013a01): 3,350 to 3,650 ihp for the last row, 72,000 to 82,000 lb of steam. It came out at 3,402 ihp and 71,300 lb: the power inside, the steam just under. We had also said a draft or gas error above 15 per cent would show us wrong. The gas was 11 per cent low. **The draft was 33 per cent high, so by our own test we were wrong.** Afterwards we found one reason: Vincent says the engines of B3 and B4 had a damper in the superheater, and B, B1 and B2 had none. With that taken out the draft is 21 per cent high and the gas 7 per cent low. The table above is that second run.

## 3. And after the 1930s?
There is a best chimney. A jet pushes on the gas with a force J. Spread over a chimney of area A it pulls J/A, less what the mixed stream M carries away. With a perfect flare the best area is M²/ρJ and the best pull ρJ²/2M². With no flare the best area is twice that and the best pull half. (Our sum, from the momentum law; `limit.mjs`.)

| At more than 40,000 lb of steam an hour | Pull made | Best with a perfect flare | Its waist | Best with no flare | Its waist |
|---|---|---|---|---|---|
| Lugs, 17½ in | 14.6 in water | 42 | 17½ in | 21 | 25 in |
| Star, 19 in | 16.8 | 35 | 20 | 18 | 28 |
| Star, 25¼ in, open smokebox | 9.9 | 35 | 20½ | 17 | 29 |

So 1915 had the right waist, a poor jet and a short flare. The last engine did better **not because its jet pulled harder but because its gas needed less pulling**. As a jet it was no better than 1915's: 31 per cent of the best against 34, and 49 for the first star. Its chimney is too wide for so little flare and too narrow for none.

We found no test of the star's good jet with the open smokebox and a flared chimney of the right waist. We filed a prediction (0b65263) of 100 to 250 ihp more than B2, with a best nozzle of 55 to 70 sq in, and ran it:

| Nozzle, 21 in waist flared to 27½ | Most power at 47.3 mph |
|---|---|
| 48 sq in | 3,416 ihp |
| 56 | 3,528 |
| **64** | **3,600** |
| 74 | 2,414: too little pull, the fire goes short of air |

**The prediction held: 193 ihp more than B2, 469 more than 1915.** Almost none of it is more steam. The wider nozzle lets the pistons push against less. Open the nozzle a little further and it loses a third of its power. (Until 05:00 on 24 December this line said 500 horsepower. Our star's jet had 1.049 of its push, more than there is; an outside engineer caught it. Held to 1.00 the best stays at 3,600.)

**It hangs on the jet.** At .95 of its push the 64 sq in nozzle runs out of steam at 3,471. The best is then 56 sq in with 3,527, only 120 more than B2.

This engine was never built. The jet's share comes from five runs at a smaller nozzle, and that share is the number we trust least (see below).

## No model needed
The plant's own readings on the one boiler:

| | Steam, lb/h | Back pressure, lb abs | Gas, lb/sq ft h | Coal, lb/sq ft h |
|---|---|---|---|---|
| Lugs, 1915 (4054) | 65,400 | 33.8 | 1,495 | 170.5 |
| Star, wide chimney (437A) | 64,925 | 28.9 | 1,593 | 140.6 |

For the same steam: 5 lb less against the pistons, 6½ per cent more gas, a sixth less coal. In the 1915 runs 35 per cent of the pull was spent getting the gas past the baffle plate (Table II, front less back of diaphragm). The later engine had no such plate.

## Where it is weak
- One boiler, but tests years apart. We do not know what else was changed.
- The 1915 row stops at 64,600 lb of steam an hour, close to the 65,400 the plant got. If a better fire would have taken it to the 70,000 of the later rows, the gain shrinks to the lower back pressure alone, roughly 160 of the 275.
- The star on B1 also stands 5¾ in higher than the lugs on B, which shortens its jet. By Young's model that cost it perhaps 3 per cent, so its shape may have earned a little more.
- The share of the jet's push that reaches the gas comes out above 1 for the star (1.03). That cannot be. Something is off by at least that much: the gas flow, the bore, or steam leaving the points faster than its pressure says.
- B2 has fewer readings inside the smokebox, so its easier path is known only as a whole.
- Our draft on B2 is still a fifth too high.

Run: `node analysis/star/split.mjs`, `node analysis/star/left.mjs` (about two minutes). What was searched for an earlier answer: `SEARCH.md`.
