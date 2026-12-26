# Ten headline figures by another route: inputs and methods, written before opening `physics/`

What I had already seen when this was written: the page's own table of test runs (theirs and measured), `dense/LIMITS.md`, and, while looking for data, the note in `validation/data/E6s_dimensions.json` that the E6s lead was scaled from a drawing. I had not opened `physics/`, `validation/*.mjs` or `page/src/main.js`. I had measured the combination lever for figure 7 before seeing that note.

## Inputs (all printed unless marked)
- K4s, Engineering, 4 Aug. 1916, p. 99: cylinders 27 x 28 in; drivers 80 in; pressure 205 lb; piston valve 12 in, travel 7 in, lap 1 5/16; grate 70 sq ft; axle loads 53,640 / 67,550 / 67,630 / 66,650 / 53,420 lb; pull 44,460 lb at 85 per cent of the pressure.
- K4s full-power run, RAG April 1915 p. 199: 47.3 mph, 60.3 per cent cut-off, 201.3 lb.
- Piston rod 4 1/2 in, July 1914 p. 344. Tail rod 4 in: ASSUMED.
- Combination lever, Engineering, 29 Sept. 1916, plate XXVI fig. 168, measured by me on the scan: radius-rod pin to valve pin 40.0 px, valve pin to union pin 295.7 px, each +/- 1.5 px. No print gives the short arm.
- E6s No. 51 (cylinders 23.5 x 26, clearance 10.4 per cent, grate 55.13): thirty runs, Bulletin 27. A sister engine, not this one.

## Methods. None simulates anything
Regressions are least squares over the E6s runs with all needed values printed. Test 3833 and 3834 use the MEP from their printed power.
1. **Power, 47.3 mph.** Ideal card: admission at boiler pressure to cut-off, expansion p v^1.2, exhaust at atmosphere, clearance 10.4 per cent. Card factor (measured MEP / ideal MEP) = a + b cut-off + c rpm on the E6s; applied to the K4s. Then P L A N.
2. **Steam an hour, same run.** Filling factor (steam per stroke / (swept volume x density at branch pipe pressure and superheat)) = a + b cut-off + c rpm on the E6s; K4s volume and density, superheat from 5. Branch pressure: boiler less 4 per cent, ASSUMED.
3. **Draught, same run.** ln(draught at front diaphragm) against ln(coal per sq ft of grate) on the E6s. Assumes the two engines have the same ratio of gas passage to grate.
4. **Coal per sq ft of grate.** Boiler efficiency against coal rate (straight line, E6s); solve for the rate that makes the steam of 2. Feed water 60 F ASSUMED; heat of coal from the same bulletin (evaporation x 970.3 / efficiency).
5. **Superheat.** Superheat against ln(coal per sq ft of grate), E6s; solved together with 2 and 4.
6. **Steam a turn.** 2 divided by 60 rpm; and by the filling factor for whatever cut-off and speed the page shows first.
7. **Lead.** 14 in x short / (short + long), less the lap.
8. **Longest cut-off.** Valve as a sine of half travel 3.5 in, advanced so that it is open by the lead at dead centre; main rod 129 in; mean of both ends.
9. **Starting pull.** Printed rule, 0.85 p d^2 s / D.
10. **Weight in working order.** Sum of the printed axle loads. Theirs should come from volumes; I also add up `parts-dense.csv` myself.
11. **Speed on the page's own hill.** Cylinder pull x 0.9 (machine efficiency, ASSUMED) = tons x (20 x grade per cent + 6 lb, ASSUMED level resistance).
12. **Number of parts.** Count of `parts-dense.csv`, and of the order's pieces.
Eleven and twelve are spare, in case a figure above is not on the page.

E6s data and K4s results are not independent of the project where it fitted to them; that is stated per figure in the result table after `physics/` is read.
