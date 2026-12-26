# The one last run, 25 December 2026

Every check was run once on the shapes of commit 4fbe4db (solids 29df524ac0d66243; built twice, in two folders, with the same result). Nothing here has been built in metal.

| file | what it says |
|---|---|
| `clean_build.log` | `python make.py` in an empty folder from a clean clone: at rest in the fourth round, exit 0 |
| `strict*.txt`, `strict.log` | overlaps with no joint declared: **6 pairs**, 0.9 cu in |
| `ALL.txt`, `cab.txt`, `fitloop.log` | **6 pieces float** (the red flag's tube and what is fixed to it), **12 pipe ends lead nowhere** |
| `lines.log` | the air pipes followed from end to end: 0 faults |
| `allpairs.log` | all moving pairs through 2,604 positions: clear as new, **not passed when worn** (144 touch, 82 more come nearer than 1/32 in) |
| `selftest.log` | the test of the order tried on 213 planted cases: 213 pass |
| `../../dense/order/PROOF.md` | the order of assembly: **not proven**, 21,858 of 35,546 bodies |
| `step_readback.txt` | the sixteen STEP files read back with OpenCascade: all agree |
