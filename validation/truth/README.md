# Truth check, by somebody who built none of it

Page as served on 25 December 2026, 00:29 UTC; model as of 38b719f. Every figure here is **calculated** by the script named, unless marked measured, published or assumed.

    sh validation/truth/why/run.sh          # A: takes named causes out of a copy of the model (about 5 minutes)
    python3 validation/truth/headline.py    # B: ten figures by another route; first run kept in headline_first.txt
    python3 validation/truth/live.py        # B: the same method at the state the page shows first
    python3 validation/truth/sample_published.py ; python3 validation/truth/verdict_published.py
    (cd validation/truth && python3 sample_recorded.py && python3 verdict_recorded.py)
    python3 validation/truth/visitor.py OUT # what a visitor reads; through dense/slot.py only

## A. Twenty sentences that say why, and the crown sheet
Order: first sight, steam, force, heat, then the chalk marks. Lines are those of 480a04f. "Built in" means that the effect is a rule put into the model, so that seeing it there proves nothing.

| no. | sentence (short) | line | verdict | why |
|--|--|--|--|--|
| 1 | Under 202 lb it does not boil until ... degrees | flows.js:61 | holds | 389.8 F at 205 lb, 212.0 at none (steam formula) |
| 2 | More room, "more push from the same water" | flows.js:63 | holds | +16 / 26 / 30 % room at 100 / 170 / 200 F. Superheat out: 18.00 to 22.52 lb per hp hour at 50 % cut-off, 14.97 to 17.61 at 25 %. Walls without heat: still 17.24 to 22.13 |
| 3 | The door shuts, the steam goes on pushing out of its own heat | flows.js:65 | holds | 38 / 30 / 25 % of the stroke's work comes after cut-off at 25 / 45 / 60 % |
| 4 | Four of these to every turn. That is the sound of her | flows.js:66 | holds; sound not tested | four peaks of the jet a turn; the model has no sound |
| 5 | Used steam drags the smoke; that leaves a pull | flows.js:67 | holds, by source only | Vincent, Jan. 1938, p. 6: "entraining action of the steam jet, which also induces a differential pressure". Built in: push of the jet out, draught 19.0 to 0.06 in |
| 6 | The pull draws hot gas through the tubes | flows.js:68 | holds, by source only | same place; built in |
| 7 | Some of the push is busy starting and stopping the piston | flows.js:72 | holds | 3,100 / 17,400 / 38,100 lb at 20 / 47 / 70 mph with 1,000 lb of parts (published) against up to 95,000 of steam |
| 8 | A quarter turn later it turns the wheel best | flows.js:73 | **false for this engine at work** | only if the push stayed the same (then 84 degrees). At 43 mph and the page's 45 % cut-off this side turns hardest 61 degrees after the end; at a quarter turn it has 69 % of that |
| 9 | The rod throws the axle, so the bearing wears at its sides | flows.js:74, moments.js:72 | force holds; wear cannot be tested here | the throw is larger than the weight on the wheel. Fowler 1903 pp. 87-88, cited, speaks of the knock and the wedges, not of where the brass wears |
| 10 | "none of it moves her. It only tries to break her in two" | flows.js:75 | **false as written** | the forces at cover and axle are not equal; their difference is what pulls her: 22,100 lb on average, both sides, at 47 mph and 50 %. The page sets the axle's force equal to the pin's and leaves the rail out. **Corrected after a question from the lead:** my first proposal, "nearly all of it", was too much. At 43 mph and 45 % one side's pull averages 10,800 lb against a mean push of 58,300 on its piston, 19 % (22 % by geometry over the stroke, 2 x 28 / (pi x 80)); from moment to moment 0 to 35 %. "Most" is right (`why/t8.mjs`) |
| 11 | Balance makes the load swing | flows.js:76 | holds, for the railroad's rule | 60 % is published (RAG March 1915 p. 111). The wheel drawn here is lighter; the note under it says so |
| 12 | Work her gently and this stream shrinks | flows.js:80 | holds | measured, K4s: 7.8 lb of water a lb of coal at 74 lb per sq ft, 5.5 at 171 (different nozzles). In the model it is the unburnt share, fitted in |
| 13 | It took most of that to turn water into steam | flows.js:82 | holds | 851 of the 1,143 Btu a pound that leave, 74 % |
| 14 | The work pulls the fire; the fire lay down | moments.js:61-62 | holds, by source only | steam shut 25 s: 19.0 to 0.39 in; built in, see 5 |
| 15 | Four small lugs: the most she could make, 2,241 to 3,184 | moments.js:62 | **holds only partly** | both measured, but at 37.8 mph / 46 % and 47.3 / 60 %. The source says more could not be got without them. Our model at like speed and cut-off gives the same power with and without; the difference is that the boiler then falls short by 6 and 14 % |
| 16 | Now it mostly carries (steam off) | moments.js:71 | holds | largest throw 80,400 to 17,400 lb at 47 mph |
| 17 | Steam needs a head start; full pressure has to stand there already | moments.js:68 | **holds only partly** | no lead: 47 mph -7.5 % power, 70 mph -10 %, but 10 mph +1 %. Even with lead the pressure at the end of the stroke is 156 to 176 lb of 180 in the chest |
| 18 | Metal in the middle does little; nearly all is carried by top and bottom | moments.js:81 | **holds only partly** | the metal cut out is 60 % of the weight and 29 % of the stiffness. In the solid rod top and bottom carry 68 %, in the hollow one 95 %. "Heavier, and weaker" holds against its own swing only (1,628 against 2,941 lb at 43 mph) |
| 19 | Spinning wheels hold less than wheels about to spin | moments.js:84 | cannot be tested here | built in (`adhesion()` in physics/loco.mjs:46); no source on the page |
| 20 | Less steam, and each pound does more (early cut-off) | moments.js:89 | holds | 50 to 25 %: 18.4 to 16.6 lb per hp hour live, 17.97 to 14.92 engine alone; walls and back pressure out, still 15.98 to 13.67 |
| 21 | Crown sheet: the bare plate went red, pulled off its bolts | moments.js:43 | **reason holds, citation does not** | Fowler 1903 pp. 121 and 123 carries it (page images looked at). The card cites July 1922 p. 414, which is about welded seams. In the model it is built in: warming in 45 s and breaking at 975 K are assumed |

Count: holds 9, by source only 3, for the rule or in part of the claim 2 (9, 11), only partly 3 (15, 17, 18), false 2 (8, 10), untestable 1 (19), wrong citation 1 (21).

## B. Headline figures by another route
Method and inputs: METHODS_B.md, committed before the comparison (abf7e2d); first figures: headline_first.txt (f4c4d24), not changed since. "Theirs" is their model through why/t2.mjs and t7.mjs (scratch copy), or the place named. Percentages: against the published figure; where there is none, mine against theirs. Largest gap between theirs and mine first.

| figure | theirs | mine | published or measured | miss | likely reason |
|--|--|--|--|--|--|
| Speed on the page's hill, 0.625 %, 770 tons, 45 % | 43 mph (page) | 62 mph | none | mine +44 % | mine: 6 lb a ton level resistance, assumed, is too little at speed. The balance is flat, so this is a weak test. Theirs rests on an assumed resistance formula too |
| Draught, run at 37.8 mph / 46.4 % (plain nozzle) | 7.3 in | 10.0 in | 5.7 measured | theirs +28 %, mine +75 % | both too strong when worked easily; mine is an E6s rule |
| Superheat, same run | 147 F | 212 F | 157 measured | theirs -6 %, mine +35 % | the E6s superheats more |
| Lead | .294 in | .36 +/- .06 in | none found | mine +22 %, about one of my errors | mine measured off a small plate (Engineering, Sept. 1916). My note "no print gives the short arm" was wrong: April 1915 p. 164 fig. 16 prints it, 3.5 in, and theirs follows |
| Power, 47.3 mph / 60.3 % | 3,058 hp | 3,736 hp | 3,184 measured | theirs -4 %, mine +17 % | my card factor is stretched beyond the 52 % cut-off it was fitted on |
| Steam a turn, 43 mph / 45 % | 3.99 lb | 4.65 lb | none | mine +17 % | as the next row |
| Steam an hour, 47.3 mph run | 62,313 lb | 71,432 lb | 65,400 measured | theirs -5 %, mine +9 % | as for power |
| Coal, 37.8 mph run | 85 lb per sq ft h | 94 | 74 measured | theirs +15 %, mine +27 % | too much steam asked for in both |
| Power as first shown, 43 mph / 45 % | 2,520 hp (page) | 2,722 hp | none | mine +8 % | here my rule is inside its range; spread of the card factor 3 points |
| Engine in working order | 293,300 lb (solids 274,538 less load 16,049, plus 34,800 of water) | 308,890 lb | 308,890 (1916 axles), 305,000 (1914) | theirs -5 % and -4 % | mine is the published sum, so it only tests theirs. Water in the boiler: their assumed 15.8 t |
| Longest cut-off | 81.6 % (83.1 front, 80.2 back) | 81.8 % | none found | mine +0.2 % | same printed travel and lap |
| Starting pull by the rule | 44,460 lb | 44,460 lb | 44,460 | 0 | the same rule three times: **no test of anything** |
| Coal, draught, superheat, 47.3 mph run | 153; 19.4 in; 183 F | **no figure** | 171; 18.8 in; 215 F | theirs -10, +3, -15 % | my rules find no fire that makes so much steam |

Pieces, a count: parts list 41,665; order of building 39,433; README.md:3 and :64 "more than 44,000", 44,401 and 44,395.

Result: against measurements theirs is nearer than mine in every case that has both. Mine is crude, so agreement within about 15 % is all this can show; it finds no gross error in theirs. It does show the draught too strong in easy working and power and steam 4 to 5 % low at full power.

**Was a published figure used to fit the model?** By the code: no K4s run sets the cylinder, steam pipe, fire or jet constants of the page (params.mjs `CAL`; vincent.mjs `fit` reads group B4, L1s, only; the plain nozzle's strength comes from one L1s run). So the measured K4s runs above are a test, but not a blind one: README.md says faults were mended with the results in view. In the comparison with Vincent's K4s groups B, B1 and B2 the tube loss comes from those runs' own table, and for B1 and B2 the jet's strength from the runs themselves. Draught there is no test, as README.md:82 says. My own E6s rules use no K4s run.

## C. Reasons written afterwards
Drawn from commit dbda333 with seed 1737: 60 of 1,946 reason fields (does, why, fails, learned), 40 of 246 steps with a `why`. Ranges are 95 per cent (Wilson).

    python3 validation/truth/sample_reasons.py dbda333 > validation/truth/sample_reasons_dbda333.json
    python3 validation/truth/verdict_reasons.py -l      # every verdict

| | notes, 60 | steps, 40 |
|--|--|--|
| an opened source carries it | 23, 38 % (27 to 51) | 3, 8 % (3 to 20) |
| a source carries part of it | 4, 7 % (3 to 16) | 0 |
| the sentence itself says it is ours | 7, 12 % (6 to 22) | 5, 12 % (5 to 26) |
| only agrees with our own order file | | 15, 38 % (24 to 53) |
| nothing behind it, plausible, sentence does not say so | 24, 40 % (29 to 53) | 16, 40 % (26 to 55) |
| **false** | **2, 3 % (1 to 11)** | **1, 2 % (0 to 13)** |

False:
1. `dense/notes/drivers.json:20`, Driving box, does: "It carries a sixth of 200,000 pounds". The 200,000 lb is on the rails and includes wheels, tyres and axles. These weigh about 30,000 lb by our own parts list, so a box carries about 28,000 lb, not 33,000 (calculated).
2. `dense/notes/backhead.json:61`, Blower valve, learned: "Before the throttle closes for a station, the blower goes on". The cited page (Swingle, p. 15) says "as soon as the throttle is closed ... put on the blower lightly".
3. `dense/order/firebox.json`, step bm_fit.header, why: "It closes the dry pipe for the steam test." In our own order the superheater units go in after that test, so the seats for their pipe ends are still open in the header. Only a shut throttle keeps the steam back.

Limits of C: judged by one reader, from OCR text except where an image was looked at; 12 of the 40 steps are superheater steps with one of two sentences, so the steps tell less than 40 separate ones would. "Plausible" is my judgement, not a test. In several notes a source is cited for the part as a whole and does not carry the reason; I count that as "nothing behind it", since the page shows unread fields as our reasoning. Counted strictly, as citations that do not say it, there are 14 of 60: notes 0, 1, 3, 7, 8, 12, 17, 25, 26, 29, 34, 35, 37, 40. With the two false ones that is 16 of 60, 27 % (17 to 39). For 17, 29 and 34 the cited pages are partly drawings or tables that I did not look at as images; a drawing cannot carry how a part fails.

Since B was written README.md of the project gives one count of the parts (8adbce2); the remark on three counts in B is of dbda333 and before.
