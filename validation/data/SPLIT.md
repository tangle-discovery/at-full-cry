# E3sd No. 318: which runs are sealed, and how good the numbers are

Pennsylvania Railroad No. 318 ran 24 published tests with its own 14 in piston valves (Bulletin 11, 1914), then 6 with 10 in valves and 7 with 7 in valves in bushed chests (Bulletin 23, 1914). Everything else stayed the same. That is 37 runs.

## The rule

Set on 24 December, before anybody had modelled the engine. The E3sd seal was opened once, in commit d0e1cdf, after the predictions were committed in a64d83a. Those 19 runs are now ordinary data and cannot serve as an unseen test again.

1. Treat each valve size as its own list.
2. Sort by rpm, then by actual cut-off, then by test number.
3. Odd positions are held back. Even positions are open.

| Valve | Runs | Held back | Open |
|---|---|---|---|
| 14 in | 24 | 12 | 12 |
| 10 in | 6 | 3 | 3 |
| 7 in | 7 | 4 | 3 |

`E3sd_runs.csv` has all 37 rows. Held-back rows show only what was set or needed to set up the run: speed, nominal and actual cut-off, notch, throttle, boiler pressure, valve and nozzle. Their results are in `E3sd_heldback.csv` and corrections to them in `E3sd_heldback_errata.csv`.

## A second sealed set: E2a No. 5266

The same rule splits the 18 saturated runs of the slide-valve E2a (Bulletin 5, 1910): 9 open in `E2a_runs.csv`, 9 sealed in `E2a_heldback.csv`. For that engine do not read Bulletin 5 pp 9-124 (images n17-n137) either, except the dimension pages 48-52. The seal was opened once, after the prediction was committed in f95ec3f (`validation/E2a_PREDICTION.md`). Its clearance and lead are measured.

Everything else is open: E2d (`E2d_saturated_runs.csv`), K2sa and H8sb (`B23_K2sa_H8sb_runs.csv`), H6b with sound and leaking valves (`B7_H6b_valve_leakage_runs.csv`).

## Rules for whoever models this

- Commit the predictions first, then open the sealed files, once.
- Fit nothing to the sealed runs. Anything tuned to the open runs must be listed with the prediction.
- Do not read Bulletin 11 pp 17-140 or Bulletin 23 pp 12-39, in image or in OCR text (`~/src/ia/locomotivetestin00penn_0.txt`, `_1.txt`, `~/src/altoona`). They print the sealed results.
- The seal is an agreement, not a lock. The records owner transcribed every run and has seen the answers, so must not tune the model.
- Actual cut-off is an input here because the request said so. It was read from the indicator card, so it carries some information from the result.
- Feed-water temperature, barometer and coal heating value are also conditions of the run. They are sealed with the rest; ask, and they can be released without the results.

## Weak points of the split

- Several runs are near-repeats with one half open and one half sealed (200 rpm at 35 %, 240 at 45 %, 360 at 25 %). Predicting those from their open twin is easy. Score the others separately as well.
- `ihp` is only half measured in nine of the 24 runs. The left-hand indicator was not used, and the bulletin fills the left side with exactly 1.04 times the right without saying so. The column `ihp_left_side` marks the open ones. In runs where both sides were measured, the left-to-right ratio varies from about 1.00 to 1.08, so allow about 2 % on `ihp` for those runs.
- Drawbar pull less indicated pull gives a machine friction that wanders by a factor of two between neighbouring runs. Compare cylinder results with `ihp`, not with `dhp`.

## Accuracy of the transcription

Every value was read by eye from the page images, not taken from the archive's text.

**Bulletin 11 (E3sd, 14 in valve), 2,597 cells**
- A random 390 cells (15 %, fixed seed) were read a second time by the same reader. 370 were cut out singly with the first reading out of sight; 20 were compared on the page. Disagreements: 0. With none in 390, the reading error rate is below about 0.8 % at 95 % confidence.
- This came after the arithmetic checks below, so errors those had already caught are not counted.
- Tesseract also read the cut-out cells. In the columns arithmetic does not protect, 111 cells where it disagreed were looked at again. The first reading stood in 110; the last has a broken digit and was settled by the gas analysis adding to 100.
- 14 cells are misprints in the bulletin (0.5 %). They are corrected, with reasons, in the two errata files. A misprint in a column without a cross-check would not be caught.

**Arithmetic, every row**
- Indicated horsepower was recomputed from mean effective pressure and the cylinder dimensions; evaporation from water and coal; boiler efficiency from evaporation and heating value; drawbar horsepower from pull and speed; and the steam and coal rates.
- After the corrections everything agrees to about 0.5 %.
- Two leftovers in the source: `combustible_total_lb` runs 0.5 % below the coal analysis for one lot of coal, and one held-back run has a pull and drawbar horsepower 0.4 % apart.

**The other tables had the arithmetic checks but no second reading**
- Bulletin 23: the 10 in and 7 in E3sd runs are clean. Misprints left as printed in the K2sa and H8sb file: 3220, 3221 and 3222 have each other's drawbar horsepower; 3236 coal per ihp 2.3 should be 2.96; 3394 and 3395 steam to engines lack about 10,000 lb/h; 3014 drawbar horsepower 781.7 should be 1781.7; 3015 coal per dhp 2.3 should be 2.95; 3311 has an ihp and machine efficiency that disagree by 4 %.
- Bulletin 11 E2d: run 1128 steam per ihp should be 25.16; the others are listed in the file.
- Bulletin 5 E2a: run 913's hourly water is 0.5 % below its total. Three sealed runs have an inconsistency in the source: two in steam per ihp (about 1.5 %), one a drawbar horsepower that does not follow from its pull.
- Bulletin 7: clean except run 554's machine efficiency.

**Indicator cards** (`E3sd_cards.csv`): 17 card ends from 5 open runs. Outside run 3112 the traced mean pressure agrees with the printed one to 1.6 psi rms. The file states the reading error.

## Not found

The archive has no copy we could find of the Master Mechanics' 1913 superheater report, the 1904 St. Louis plant book, or bulletins 14-22 and 24. The St. Louis bulletin it does have (`locomotivetesti00railgoog`) was not transcribed, nor were the runs in Bulletins 6, 8, 9, 10, 12 and 13.
