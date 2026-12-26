# Prediction: how much is an even beat worth to the fire?
Written 24 December 2026, 03:01 UTC, before any run that compares cases.

**Already seen when this was written.** One case, four even beats, from `analysis/breath.mjs` at 5, 20, 47 and 80 mph. The printed answers in SEARCH.md, including the table for Missouri Pacific No. 1699. A fault in `breath.mjs`: the steam it sends up the stack is less than the steam that left the cylinders, by 29 % at 5 mph and under 0.5 % at 47. It will be mended before the comparison.

## Cases
K4s boiler, nozzle and stack. At each speed every case passes the **same steam per hour**.
1. Four even beats: the K4s, square.
2. Out of square: right-hand valve displaced on its spindle until the two ends cut off in the ratio Hardy printed for his test 1 (about 5 1/8 and 10 7/8 in of 24). Cut-off then moved to pass the same steam.
3. Six beats: three cylinders at 120 degrees, same total volume, same strokes, ports in proportion.
4. Eight beats: four cylinders at 135 degrees, same total volume. This is the Southern Railway's change.
5. Perfectly steady: the same steam as an unbroken stream.

At 3, 20, 47.3 and 80 mph, cut-off 75, 60, 45 and 25 %. Each twice: **(a) same nozzle**, **(b) nozzle altered to give case 1's mean exhaust pressure**.

## The reasoning, by hand
Flow goes as the root of the pull, so a pulsing pull moves less gas than a steady one of the same mean. That is half of it. The other half: the pull of a jet goes as the *square* of its steam flow, so a pulsing jet of the same steam pulls harder on the mean. If the gas can follow each beat the two halves cancel exactly: gas follows steam pound for pound, beat by beat. That is why Goss and Young saw no difference. If the gas is too heavy to follow, at speed, only the second half is left, and **the uneven beat should move slightly more air, not less**, and pay for it in back pressure.

Two things break the tie. The bed resists as flow to the 1.8, not 2. And lifting coal depends on the hardest moment, not the mean, if the moment lasts long enough to carry a piece away.

Smokebox, tubes and firebox make a spring and a weight. By hand: tube inertia 6.8 per metre, compliances 2.3 and 1.7 x 10^-5 kg/Pa, natural frequency about 20 beats a second. Four beats meet it near 70 mph, six near 47.

## Numbers
**Air through the fire, steady pull = 100, same steam, same nozzle**

| mph | four even | out of square | six | eight |
|---|---|---|---|---|
| 3 | 101 (99-103) | 101.5 | 100.5 | 100.5 |
| 20 | 103 (101-106) | 104 | 101 | 100.5 |
| 47.3 | 100.3 (100-101) | 100.6 | 100.1 | 100.1 |
| 80 | 101.5 (100.5-103) | 102.5 | 100.3 | 100.2 |

At the same mean exhaust pressure, about half these differences.

**Swing of the pull over the fire, highest less lowest, % of its mean:** four beats: over 300 at 3 mph, 170 at 20, 40 at 47, 50 at 80. Six beats: 250, 90, 12, 10.

**Mean smokebox draft, steady = 100:** 180-220 at 3 mph, 112 at 20, 101 at 47, 103 at 80.

**Most steam the boiler can make at 47 mph:** four even beats 1 % *above* a steady pull (0 to 3), six beats 1 % *below* four (0 to 3 below).

**Coal lifted off the bed, steady = 1.** Law: a piece is lifted if the gas, as it really varies, can carry it from the bed to the height of the arch; the share of coal fine enough comes from the screen sizes printed for the Altoona coal. Four even beats: 6 at 3 mph (3 to 12), 1.6 at 20, 1.02 at 47, 1.03 at 80. Six beats: 3, 1.2, 1.00, 1.00.

**Gas passing unburnt because air and fuel gas arrive at different moments:** 10 % of the heat at 3 mph (3 to 20), 1 to 3 % at 20, nothing at 47 and above.

## Three checks on printed tests, also not yet run
- **Fry's sentence.** At equal steam, Altoona's E6s and L1s draft and boiler efficiency should hardly depend on revolutions: draft up to 4 % higher at the slow end, boiler efficiency within 1 point.
- **The Atlantics.** Fuel 19-25 % less, water 10-18 % less: Lipetz reads the gap as better combustion. A boiler asked for less steam is more efficient anyway. That alone should explain about half the gap.
- **No. 1699 against the L1s.** At equal evaporation the three-cylinder engine's boiler should be within 3 points of the two-cylinder one's.

## What would prove me wrong
Six beats or a steady pull giving over 2 % more air or steam than four even beats at 47 mph. Or, at walking pace, less than twice the coal lifted by four beats as by a steady pull.
