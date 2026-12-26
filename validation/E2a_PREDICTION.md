# No. 5266, class E2a: a prediction filed before its results were opened

Saturated steam, double-ported slide valves, Stephenson gear, Altoona 1906-07. Nine runs are open (`data/E2a_runs.csv`), nine are sealed (`data/E2a_heldback.csv`). Of the sealed nine this prediction used only speed, actual cut-off, nominal cut-off, throttle and boiler pressure. Actual cut-off was read off the indicator card, so it carries a little of the answer, as it did for No. 318.

Run by run: `E2a_prediction.csv`. Code: `node validation/e2a.mjs predict`. Scoring, written beforehand: `python validation/e2a_score.py`.

## What is predicted

| Nine sealed runs | Mean error, ours less measured | Scatter |
|---|---|---|
| Power | −7 %, between −9 and −4 % | 2 %, under 4 % |
| Steam | 0, between −4 and +4 % | 4 %, under 6 % |

The low power is expected. The open runs read 6.7 % low with 1.8 % scatter, and we have not found why. It is filed as the model gives it, not corrected.

## What would show the model is wrong

1. Power: a mean outside −10 to −3 %, or scatter over 5 %.
2. Steam: a mean beyond ±6 %, or scatter over 7 %.
3. The leak: with it switched off the model must fall short by about 5,700 lb/h in every run. If that shortage changes by more than 2,000 lb/h between the slow runs and the fast ones, or between short and long cut-off, it is not a steady leak and we have named it wrongly.
4. The yardstick: a fit to the open runs with no physics in it is filed in the same table. If it scatters less than the model does, the physics earned nothing here.

## What went in

**Measured, from the dimension sheet:** bore, stroke, rods, clearance (12.3 %), lap, exhaust edge, travel, full-gear lead, ports, second port, nozzle. Means of the two sides.

**Chosen on open E2a runs:**
- the leak past the two valves, one area (3.5 cm², about 5,800 lb/h), set so that mean steam error is zero over eight runs;
- the lead in mid gear, 0.46 in, from release and compression on the cards. It is −0.12 in at full gear;
- branch-pipe pressure and superheat of the sealed runs, a straight line each (four coefficients). Using them in place of the measured ones moves the open runs by less than half a per cent.

**Assumed:** main rod length (that of the E6s), iron surface of a steam passage 0.5 m², an oil and surface resistance of 1e-5 m²K/W on the cylinder wall.

**Not fitted:** how steam condenses. `hWet`, the shipped wall film, gives one coefficient while the wall is cold and forgets the water. Here the water stays on the iron, heat passes through its thickness by the conductivity of still water, and it boils off again when the pressure falls.

## What the open runs already say

| | Power | Steam |
|---|---|---|
| E2a, as filed | −6.7 %, scatter 1.8 | 0.0 %, scatter 3.9 |
| E2a, leak off | −1.6 %, scatter 3.3 | −23.8 %, scatter 5.6 |
| E2d No. 3162, the sister with piston valves, leak off, 18 runs | +5.3 %, scatter 2.8 | −9.5 %, scatter 4.0 (15 runs) |
| No physics, on the runs it was fitted to | 0.0 %, scatter 3.4 | +0.6 %, scatter 4.6 |

- With the leak off, pressures at release come within 2 lb per sq in of the cards in six runs of nine. So the cylinder holds about the right steam, and the missing 5,000 lb/h goes round it.
- A badly leaking piston valve on an H6b wasted about 5,000 lb/h more than a sound one (Bulletin 7). A leak of this size is possible. Nobody measured this one.
- "Leak" is our name for a steady loss. Steam lost anywhere between the boiler meter and the nozzle at a steady rate would look the same.

## Tried on the open runs and dropped

- A plain gap under the valve, and a gap that leaks less as the overlap grows. Both cost power and fitted no better.
- Film four and twenty times as conductive, dry film twice as strong, passages of 0.25, 1.0 and 1.5 m².
- Clearance of 14.5 and 16.5 %. The larger figure brings the mean power right, but the sheet says 12.3 %.
- Exhaust opening doubled like the admission. Power hardly moved.
- Many of these were first tried with a solver that had not settled: water left from the cold start was still boiling off after 16 turns, and condensation came out twice too large. The figures on this page are from the settled one, 45 turns.

## What came out

Opened once, after commit f95ec3f. Everything above this heading is as filed. Run by run: `E2a_score.json`.

| Nine sealed runs | Filed | Came out | |
|---|---|---|---|
| Power, mean | −7 %, between −9 and −4 | −7.3 % | inside |
| Power, scatter | 2 %, under 4 | 3.4 %, worst −11.0 % (run 923) | inside the limit, wider than expected |
| Steam, mean | 0, between −4 and +4 % | −0.4 % | inside |
| Steam, scatter | 4 %, under 6 | 5.1 %, worst +10.6 % (run 914) | inside the limit, wider than expected |
| Shortage with the leak off | about 5,700 lb/h in every run | 5,520 on average; 5,200 to 6,550 in eight runs, 3,200 in run 914 | missed in one run |
| Scatter against the fit with no physics | smaller | power 3.4 against 4.4 %; steam 5.1 against 4.5 % | won on power, lost on steam |

**The misses.** The power is 7 % low, as we said it would be, and we still cannot say why. The fit with no physics has a better mean power, −1.5 %. On steam it also scatters less, so by our own test the physics earned nothing there beyond that straight line. In run 914 we give 10.6 % too much steam.

**The leak held.** Slow runs fall short by 5,480 lb/h with the leak off, fast ones by 6,000. Short and long cut-offs differ by less than 100 (run 914 is at neither end). That is what a steady loss looks like. It does not prove the steam went under the valve.

**Condensation.** In the settled model 7 to 14 % of the steam admitted condenses on the walls and boils off again. Iron that must give back in each turn all the heat it takes cannot condense more than that here. The 5,500 lb/h that is missing, a fifth to a third of the steam in all but run 914, is not on the cylinder walls: the pressures on the cards leave no room for it. The wall shipped in `params.mjs` (`hWet` 8) says the same, 5,300 to 7,700 lb/h short on the open runs. Two things are left out: heat lost through the outside of the cylinder, and water thrown out with the exhaust.

### Found afterwards

- Run 914 made 4 % less power and used 6 % less steam than a line between its neighbours, runs 913 and 916 at the same speed. We found nothing on the sheet to explain it. Without it the steam would be 1.8 % low with 3.4 % scatter.
- Given the measured pipe pressure and superheat of each sealed run, the model does no better: power −7.4 %, scatter 3.1; steam −0.4 %, scatter 4.9.
- On the sealed cards, as on the open ones, our pressure where compression begins is too high, by 1.5 to 6 lb per sq in, and most at speed. That costs power. With 16.5 % clearance in place of the printed 12.3 the open runs come to −0.8 %, scatter 2.0, and the steam to 8 % too much. We do not know that the printed clearance is wrong.
