# Result: an even beat is worth almost nothing to the draught, and a gauge can test it
**At the same steam an hour through the same nozzle, four beats, six, eight and a perfectly steady stream draw the same air through a K4s fire within 0.4 per cent at 20, 47 and 80 mph. In our model that changes boiler efficiency by less than 0.1 point.** At walking pace beats draw *more* air than a steady stream, by 12 to 17 per cent. We find one real advantage of an even beat: its hardest moment pulls less on the bed at slow speed.

This is a calculation on one engine. The printed tests do not contradict it, but they would miss anything smaller than about 4 points of boiler efficiency.

## Air through the fire, steady stream at the same nozzle = 100
| mph | steam lb/h | four even | one valve 0.22 in out | six | eight | steady |
|---|---|---|---|---|---|---|
| **same nozzle** | | | | | | |
| 3 | 8,600 | 111.7 | 111.8 | 115.9 | 116.9 | 100 |
| 20 | 36,500 | 100.3 | 100.7 | 100.4 | 100.3 | 100 |
| 47.3 | 44,500 | 99.9 | 100.3 | 99.9 | 100.0 | 100 |
| 80 | 25,000 | 100.3 | 102.3 | 100.2 | 100.2 | 100 |
| **nozzle altered to four beats' mean exhaust pressure** | | | | | | |
| 3 | 8,600 | 111.7 | 111.9 | 129.1 | 140.2 | 153.5 |
| 20 | 36,500 | 100.3 | 100.3 | 104.0 | 104.6 | 104.3 |
| 47.3 | 44,500 | 99.9 | 99.4 | 100.2 | 100.2 | 100.2 |
| 80 | 25,000 | 100.3 | 98.0 | 100.8 | 100.5 | 100.6 |

The valve out of place is on the leading side. On the following side it gives the same (100.2 instead of 100.3 at 47 mph).

**Spread.** Other time steps, and smokebox and firebox 15 per cent larger or smaller, move the same-nozzle figures at 20, 47 and 80 mph by at most 0.12. At 3 mph the first step chosen was too coarse (115.5 for four beats); at half that step and finer it stays at 111.7. This is numerical spread only. The error of the jet law is not in it.

**Most steam the boiler can make at 47 mph, same nozzle** (search step 160 lb/h): four 64,700, six 64,700, eight 64,500, out of square 64,500, steady 65,100 lb an hour.

## Why it cancels
Flow goes as the root of the pull, so a jerky pull wastes some. But a jet pulls as the square of its steam, so a jerky jet pulls harder on the mean. If gas follows steam from moment to moment the two cancel exactly; our program gives 2.0000 where the hand sum gives 2. At speed the gas is too heavy to follow, but by then the exhaust passage and smokebox have smoothed the blast.

It also shows how the claim could look true. Lipetz said "at the same average vacuum". **On those terms our sum gives him his point at slow speed:** at 20 mph six beats draw nearly 4 per cent more air than four for the same mean gauge reading. But for the same steam the four-beat gauge reads higher (8.5 in against 7.9), and the two cancel.

## Coal lifted
- **Single pieces.** A piece is lost if the gas, as it really varies, carries it 1.2 m up. At 3 mph four beats carry pieces 1.16 times as big as a steady stream does (1.5 times if 0.6 m is enough). Altoona printed the sizes of its coal in 1925: "three per cent of it will go through a screen having 1/16 round openings", about 70 per cent through 4 in ([page](https://archive.org/details/sim_railway-locomotives-and-cars_1925-07_99_7/page/n63)). By a curve through those two points the four beats can take 1.00 per cent of the coal at 3 mph and a steady stream 0.88: 1.14 times as much (1.4 if 0.6 m is enough). At 20 mph the ratio is 1.02, at 47 mph 1.00. A puff is too short: the piece falls back before the next. Real engines lost far more than 2 per cent as sparks, so most of that must be coal broken up in the fire or thrown up through thin spots, which this law does not follow.
- **The bed itself.** This was not predicted. A bed floats when the pull across it exceeds its weight. The hardest moment of four beats at 20 mph would float 3.5 in of loose coal, of six beats 2.4, of eight 2.0, a steady stream 1.8. At 3 mph: 3.0, 1.7 and 0.2. At 47 mph: 2.8, 2.4 and 2.3. So a thin fire should be safer with six beats when starting and slogging. This fits Grime's blast that "does not tear the fire so much".

## Printed tests, without our engine model
- **Fry's sentence.** 89 Altoona runs on four classes, each class, nozzle and arch with its own level: doubling the beats a minute at equal steam changes draught by -2.6 per cent (95 per cent range +-4.8) and boiler efficiency by +3.0 points (+-3.8). No effect is proved, and a gain of a few points from more beats is not excluded.
- **Six beats on the plant: cannot decide.** Missouri Pacific No. 1699 against the four-beat L1s at equal evaporation, seven tests: 6.5 points *worse* than the L1s with arch of 1916, 6.6 points *better* than the L1s of 1917, which burned better coal (standard error 2.5 each). Lipetz read this test as a win for six beats. The two L1s sets differ by more than the thing sought, and No. 1699 had a syphon in its firebox.
- **The Atlantics.** Lipetz took fuel falling more than water (19-25 per cent against 10-18) as better burning. But a boiler asked for less steam is more efficient anyway. Altoona's four-beat E6s and L1s, at 70 per cent of their top evaporation, would save 13 to 15 per cent of fuel for 10 per cent of water, and 22 to 25 for 18. That is a third to a half of the gap at the low end and most of it at the high end.

## Beside the claims
- **10 to 16 per cent from three cylinders** (Blunt, 1924): in our sum none of it comes from the evenness of the pull.
- **Hardy's lame engines, 9 to 18 per cent more oil:** his printed cut-offs put on our K4s, his right side leading, take 0.7 to 3.1 per cent more steam for the same work at 30 mph, and 4.5 for test 1 at 45. The uneven pull draws slightly *more* air. So neither accounts for his oil. He himself wrote that "these engines steamed well in both cases".
- **Nordmann, 1930:** German boilers mostly did 2 to 6 points better running than blown steadily, read by eye from his figures. Our draught sum gives nothing either way. If his gain is real it lies in the fire or in the shaking, as he suggested.
- **Southern Railway No. 865:** a second-hand figure says 5 to 7 per cent more coal with four beats than with eight. We compute none. **If the railway's own report bears that out, we are wrong.**

## What would settle it
**A pressure gauge in the firebox.** Two small electronic gauges, 0 to 5 kPa, read 1,000 times a second, with a mark on the wheel: one in the smokebox, one through a sleeve in the firehole door, each on less than a foot of pipe. On our K4s they would read, in inches of water below the air outside:

| mph | beats a second | smokebox low-high | firebox low-high | firebox low-high, six beats |
|---|---|---|---|---|
| 3 | 0.8 | -1.1 to 11.2 | 0 to 3.3 | 0 to 1.8 |
| 20 | 5.6 | 0.4 to 15.9 | 0.4 to 3.8 | 1.2 to 2.6 |
| 47.3 | 13.2 | 8.0 to 13.2 | 2.0 to 3.0 | 2.4 to 2.5 |
| 80 | 22.4 | 2.0 to 5.1 | 0.7 to 1.2 | 0.8 to 1.0 |

The test that carries to another engine: **the swing over the fire, as a share of its mean, should be nearly as large as in the smokebox**: 0.9 of it up to 20 mph, 0.8 at 47, 0.7 at 80 for a K4s. The tubes hide little of the beat. Then hold the water used an hour and the nozzle, and run once slow with long cut-off, once fast with short. The *mean* over the fire should be higher on the slow run, by about a tenth at 20 mph, and the oxygen in the smokebox gas the same.

Weighing coal will not settle it: the Altoona runs scatter by about 6 points of boiler efficiency. The cheapest step of all is to find the Southern Railway's trial reports on Nos. 449 and 865.

## The prediction, scored
| | predicted | came out |
|---|---|---|
| four beats against steady, same nozzle, 3 / 20 / 47 / 80 mph | 101 / 103 / 100.3 / 101.5 | 111.7 / 100.3 / 99.9 / 100.3. **Outside my ranges at all four speeds**, though small from 20 mph up, as expected |
| same mean pressure | half those differences | **wrong sign**: a steady stream then draws 4 per cent more at 20 mph |
| swing over the fire, four beats, % | over 300 / 170 / 40 / 50 | 658 / 163 / 38 / 58 |
| swing, six beats, % | 250 / 90 / 12 / 10 | 456 / 72 / 5 / 19 |
| mean draught, steady = 100 | 180-220 / 112 / 101 / 103 | 325 / 110 / 100 / 101 |
| steam ceiling, 47 mph | four 1 % above steady, six 1 % below four | four 0.6 % below steady, six equal to four |
| coal lifted, 3 / 20 / 47 mph, four beats | 6 / 1.6 / 1.02 times | **1.14** / 1.02 / 1.00 times |
| gas passing unburnt, 3 mph | 10 % | 0 if the firebox mixes, 9 % if it does not |
| Fry / Atlantics / No. 1699 | no effect / half the gap / within 3 points | none proved / a third to most / **-6.5 or +6.6, so no answer** |

I had written that lifting less than twice the coal at walking pace would prove me wrong. On that point it does. My hand sum forgot that a piece needs time to climb.

**Changed from the plan.** The screen sizes are those of the coal burned in 1925 under No. 1699, not the K4s's own. My first sum put No. 1699 level with the L1s (-0.2 points), because it mixed L1s runs with and without the brick arch; that was wrong and is replaced. Hardy's cut-offs were read again on the page image: 5 1/16 and 10 3/16 in, not the 5 1/8 and 10 7/8 of the prediction. That valve error is held in inches at every speed. The smokebox pressure the jet blows into was first a fixed number; after the first runs it was made to follow the beat, and the steady stream was given the same heat a pound as the beats.

## Weakest links
0. **The pull over the fire reads high.** On the 21 Altoona runs with the lugged nozzle our mean pull in the firebox is 25 per cent above the plant's (single runs from 6 below to 81 above). The swings as a share of the mean are less touched; the inches of water, and the inches of coal floated, should be read about a fifth lower. (Found 04:20, after this was written.)
1. **The jet is taken to pull at each moment as a steady jet would.** Young's model supports that to 280 pulses a minute, a K4s at 17 mph. Beyond that we have no test. NASA's pulsed ejector gained 10 to 15 per cent in thrust; anything like that would favour the hard beat.
2. The bed is a fixed resistance and coal gives off gas evenly. If pulses stir the fire, as Nordmann thought, that is outside our sum.
3. At 3 mph the chimney's own draught is left out. It would shrink the 12 per cent.

## An error found on the way
`analysis/breath.mjs` lost 29 per cent of the exhaust steam at 5 mph, let the bed resist as flow squared instead of 1.8, and measured before the engine had settled (steam 11 per cent high at 80 mph). Mended. Its 47 mph smokebox figures move by under 0.5 per cent. Checked since: gas in equals gas out to four figures from 20 mph up, and a steady pull agrees with the closed form.

## Has anyone answered this before?
In parts, yes; see [SEARCH.md](SEARCH.md), where every quotation above is linked to its page. Goss (1907) and Young (1933) for the jet, Fry (1926) for the boiler. We found no account giving the size at each speed, and no record from a gauge in a firebox.

Rebuild: `node analysis/even_beat/cases.mjs 47.3` (also 3, 20, 80), then `report.mjs`, `lift.mjs`, `limit.mjs 47.3 four`, `hardy.mjs`, `check_path.mjs`, and `python3 analysis/even_beat/altoona.py`.
