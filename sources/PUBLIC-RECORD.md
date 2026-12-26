# What the public record holds, and what it does not

Links go to the page. `J:YYYY-MM nN` means https://archive.org/details/sim_railway-locomotives-and-cars_YYYY-MM_VV_II/page/nN, with the volume and issue as in `SOURCES.md`.

Searched as text: the journal from 1914 to 1923, Railway Age for the same years, the Master Mechanics proceedings on archive.org, three bound volumes of Altoona bulletins, Goss, and several running manuals. OCR misses things, so "not found" means not found in that search, not that it does not exist.

## Found

| Wanted | What there is | Where | Our file |
|---|---|---|---|
| K4s at full output | Two maximum runs: 3,183.9 ihp with the projection nozzle, 2,241.5 with the plain one | [April 1915 p199](https://archive.org/details/sim_railway-locomotives-and-cars_1915-04_89_4/page/n44) | nozzle_1915.csv |
| K4s at low output | Best test 1.52 lb coal and 14.96 lb steam per ihp hour. No speed or cut-off given | [January 1922 p20](https://archive.org/details/sim_railway-locomotives-and-cars_1922-01_96_1/page/n19) | K4s_other_tests.csv |
| Same boiler, run by run | L1s No. 1165, 11 runs with and without the arch (Bulletin 30) | [Bulletin 30 pp 31-36](https://archive.org/details/locomotivetestin00penn_1/page/n438) | L1s_bulletin30_runs.csv |
| Same boiler, plotted | L1s No. 1752 against H9s (Bulletin 28) | [June 1917 p328](https://archive.org/details/sim_railway-locomotives-and-cars_1917-06_91_6/page/n47) | L1s_1917.csv |
| Sister engine, run by run | E6s No. 51, 30 runs (Bulletin 27 in full) | [1915 Proceedings p205](https://archive.org/details/reportproceedin32unkngoog/page/n251) | E6s_bulletin27_runs.csv |
| Indicator cards | E6s No. 51, nine sheets, 60 to 360 rpm; six read | [1915 Proceedings p229](https://archive.org/details/reportproceedin32unkngoog/page/n275) | E6s_cards.csv |
| Indicator cards, other PRR | I1s at 40 rpm, 20 and 55 per cent | [April 1920 p194](https://archive.org/details/sim_railway-locomotives-and-cars_1920-04_94_4/page/n7) | not read |
| Clearance | L1s 8.30, 6.89, 8.56, 7.15 per cent by end | [Bulletin 30 p30](https://archive.org/details/locomotivetestin00penn_1/page/n437) | L1s_1165_dimensions.json |
| Clearance | E6s No. 51 10.4 per cent average; No. 89 14.3 | [1915 Proceedings p238](https://archive.org/details/reportproceedin32unkngoog/page/n284) | E6s_dimensions.json |
| Exhaust edge, L1s | 0.13 in, printed under "exhaust lap" with no sign. It is a **clearance**: valve face 3 in, less steam lap 0.89, less port 2.25, leaves -0.14, so there is no metal to lap with. An earlier version of this file called it a lap | [Bulletin 30 p30](https://archive.org/details/locomotivetestin00penn_1/page/n437) | L1s_1165_dimensions.json |
| Exhaust edge, I1s | 1/8 in, called exhaust lap in the text. Here it **is** a lap: the print gives valve face 4 3/4 in, less steam lap 2, less port 2 5/8, leaves +1/8 | [April 1920 p194](https://archive.org/details/sim_railway-locomotives-and-cars_1920-04_94_4/page/n7), [print, July 1917 p372](https://archive.org/details/sim_railway-locomotives-and-cars_1917-07_91_7/page/n7) (read by eye) | |
| Lead | I1s 3/16 in. Nothing for K4s, L1s or E6s | [April 1920 p194](https://archive.org/details/sim_railway-locomotives-and-cars_1920-04_94_4/page/n7) | |
| Valve events by cut-off, from cards | None for the K4s. Release and compression run by run for E3sd No. 318, and for E2a No. 5266 | [Bulletin 11, sheets 7-9](https://archive.org/details/locomotivetestin00penn_0/page/n681), [E2a p58](https://archive.org/details/locomotivetestin00penn_0/page/n67) | E3sd_runs.csv and E3sd_columns.csv (another worker's; see SPLIT.md) |
| Adhesion | E6s No. 51 held 30,917 lb at the drawbar on 133,100 lb, a ratio of 0.232, on the plant at 14 mph. It is a lower limit, not a slip test | [1915 Proceedings p253](https://archive.org/details/reportproceedin32unkngoog/page/n299) | |
| Adhesion, rail condition | From brake tests: about 15 per cent on a frosty rail to 30 on a clean dry one | [March 1914](https://archive.org/details/sim_railway-locomotives-and-cars_1914-03_88_3/page/n29) | |
| Rail blow | PRR limit for the L1s and K4s designs: dynamic augment 30 per cent of the weight on drivers at 70 mph | [July 1914 p343](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n4) | |
| Rail blow | E6s total blow under 87,000 lb at 70 mph on nearly 67,000 lb static per axle; reciprocating parts 1,000 lb a side | [February 1914 p58](https://archive.org/details/sim_railway-locomotives-and-cars_1914-02_88_2/page/n1) | |
| Rail blow, measured | Goss's wire tests on a stand, not a track. Only a wheel with about half as much counterweight again as the usual rules gave left the wire, near 60 mph; the main wheel never did | [Goss p331](https://archive.org/details/cu31924004619502/page/n354) | |
| Train resistance | PRR freight cars on level track, 5 to 25 mph: 3 lb per ton at 70 tons a car | [Bulletin 26 p10](https://archive.org/details/locomotivetestin00penn_1/page/n455) | |
| Train resistance and engine friction | Kiesel's PRR formulas with worked examples | [December 1916 p627](https://archive.org/details/sim_railway-locomotives-and-cars_1916-12_90_12/page/n18) | |

## Not found

- **The K4s bulletin itself.** The June 1917 article promised the K4s tests in a later article. No such article turned up in the journal or in Railway Age to 1923. This is the largest gap: no K4s run-by-run table, curve or indicator card.
- **K4s valve events by cut-off**, its lead, its exhaust lap or clearance, and its cylinder clearance.
- **A slip test of any PRR engine.** The plant avoided slipping on purpose; one bulletin says there would be ["great danger of the wheels slipping"](https://archive.org/details/locomotivetestin00penn_1/page/n320).
- **A passenger car resistance test** by the PRR. Bulletin 26 covers freight cars at 5 to 25 mph, so any train the model pulls at 70 mph rests on formulas.
- E6s lead, exhaust lap, stack bore and stack length. The 1915 reprint has them in drawings that were lost in the scan.

Hosts that may hold the K4s bulletin but are blocked here are listed with reasons in the lane file HOSTS-WANTED.

## Disagreements between sources

- **E6s surfaces.** Superheater 810.6 ft2 in the bulletin, 721 in the journal. Firebox 232.74 with arch tubes, 195.7 without.
- **L1s superheater.** 1,171.6 ft2 is a 17 ft superheater and 1,234 the later 18 ft one ([April 1920 p193](https://archive.org/details/sim_railway-locomotives-and-cars_1920-04_94_4/page/n6)). Bulletin 28 used the first, Bulletin 30 the second.
- **E6s tests 3833 and 3834.** Printed mean pressure and printed power differ by about 5 psi.
- **L1s 1165 water space.** Printed 1,572 cubic feet, which cannot fit in the boiler.
- **E6s ashpan air.** 7.85 ft2 is called 15 per cent of the grate; it is 14.1.

# Corrections to the brief

| The brief says | The record says |
|---|---|
| "over dozens of runs" | Likely true at Altoona, but for the K4s only two full runs and one pair of best figures are public here. The dozens we can check are 30 E6s and 11 L1s runs, plus about 30 L1s runs rebuilt from charts |
| "The drawings and test bulletins are old enough to be public" | Age is not the problem. Bulletins 27 and 30 are online in full and 28 as an article; the K4s bulletin was not found |
| "a hundred tons of living machinery" | The engine alone is 305,000 lb, 152 short tons. With its tender, 463,000 lb, 231 tons ([July 1914](https://archive.org/details/sim_railway-locomotives-and-cars_1914-07_88_7/page/n9)) |
| "valve events at each cutoff against the published ones" | None published for the K4s that we found. Only lap 1 5/16 in, travel 7 in and valve diameter 12 in |
| "indicator diagrams against the measured cards" | No K4s cards found. The E6s cards are the honest substitute, with the same valve diameter, lap and travel |
| "where adhesion gives out" | No measured slip point found for this class. Any figure is assumed |
| "80 inches of wheel", Walschaerts gear, piston valves, 1914, Altoona | Confirmed |

Two leads in EIGHTY-YEARS.md:

- "a thick bank against a thin bright fire, an argument the test plant settled": only partly. A low bank did as well as a level fire; the high bank lost, on one shallow, wide firebox. See [Bulletin 12 p19](https://archive.org/details/locomotivetestin00penn_0/page/n740).
- E3sd No. 318, "the most complete public test book": Bulletin 11 is online with sheets of pressures and valve events for each run and each cylinder end, more than Bulletin 27 prints for the E6s. We did not compare it with every other locomotive's.
