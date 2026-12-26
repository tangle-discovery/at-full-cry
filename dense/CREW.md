# Working rules, second crew

Everything here becomes public: no secret, personal name, email, account or computer address in any file or message. Never print the environment. Nothing here has been built in metal; say so once where a reader could think otherwise.

## One machine
`dense/<subsystem>.py` makes the solids, `python make.py` builds all of them into `dense/out` in under a minute. Pictures, page, STEP, parts list, weights, order and simulation all read `dense/out` built from the same commit. No frozen set any more. When a shape is redrawn, its old version, its note and its order step change in the same commit.

- **Address of a piece**: `sub/name#k`; **selectors**: see the first lines of `dense/pick.py`. Try them with `python pick.py '...'`.
- **Build**: `python make.py rods` builds one subsystem. It holds no lock: say which files you own and touch no others.
- **Checks**, all from `dense/`, with `. ~/shop/env.sh`:
  `python fitloop.py once` : loose pieces, open pipe ends, wrong overlaps, written to `~/render/fit/<sub>.txt` (40 s, 8 processes: FIT_JOBS=4 when others work)
  `python strict.py [sub,sub]` : exact shared volume of every pair, bolts included (75 s for all)
  `./view.sh OUT.png subs azimuth elevation width [lo hi]` : look at it. Look often.
- **Rounds**: `rounds.py` (run by the lead) does the whole-engine checks once for everybody after each change of parts: fit-up, strict, fitloop, join. Read `~/render/fit/ROUND.txt` (time and files it judged, totals), `<sub>.txt` and `strict_<sub>.txt`. Do not start whole-engine strict or fitloop runs yourself; run them only for your own subsystems, and only when you cannot wait.
- **Queue**: anything that takes more than about 20 s of several processors or 1.5 GB goes through `python ~/machine/dense/slot.py geo CMD` (two places), `render` (one), `look` (four), `page` (two), `flow` (two places of three processors each, for the fluid solver). A plain `python <sub>.py` waits by itself in a lane of its own (`build`, three places); do not wrap it in `geo`, and wrap no loop of builds in it. Hold a `geo` place for one job at a time, never for a chain. Never set SLOT_HELD by hand: it skips the queue. Read the command line of a process before you stop it, in a separate step, and stop only your own. The box has 8 processors and 16 GB for all of us. Keep commands under about a minute; split them; run long ones in the background with a log. Keep every check; never shorten one so that it proves less.

## Bringing it to the finish (24 December, 20:40 UTC; goes before everything below)
- Nothing new: no new part, study, check or view.
- Every open point is one of two. (a) She does not work, does not go together, or something we show is untrue: cure it. (b) Anything else: one plain sentence in `dense/LIMITS.md` (what, how large, why left), and leave it. The page shows that file's points.
- A shape changes only for (a). When yours are done, commit and say "shapes closed" to the lead. When all have said it, one commit is named, and pictures, page, lists, weights, order and simulation are all made from it.
- The tests stand still too: a test is mended when it is wrong, not made finer.
- Farm: ask for the processors a job can use, not 32 by habit; drawing 8. Bring home only what is read or published. Clear your own old folders in `~/lane/farm/done` and `~/render`.
- **Heavy work off this computer.** It is shared and full. One heavy job at a time here for the whole crew; heavy is more than about a minute of one processor, a section's build included. `slot.py` now lays every kind (geo, build, page, render, flow) into one line, first come first served: start nothing heavy without it, never with SLOT_HELD set by hand, never a pool of more than 2 processes. Everything else goes to `farm` and waits there. A build is started once, when the change is complete, not to see how it looks; look at one piece by itself first. Rounds now come every 25 minutes at most, loose pieces every hour and a half.

## The farm
Read `farm --help` (`~/shop/bin/farm`): graphics cards and many processors, shared with others. Renders, flow runs, training and long solves go there; this box is for thinking, CAD and looking.
- Stand in `~/machine` (or `~/flowrun`), name what to send and what to bring back, relative paths only. Send design files only: never keys, settings, a home folder, conversations or `~/lane`.
- Job names begin with your role: `flow-...`, `page-...`, `prover-...`. Ask for the processors you can really use and use $FARM_CPUS. No slot.py there: `SLOT_HELD=1` is right on the farm, and only there.
- Do not stop a local run before the farm's copy has printed something. Bring results back and commit what belongs in the repository; nothing left there is kept.
- What you send lands in a folder all running jobs share. A job that sends the same file names as one still running changes it under its feet: a flow run took up a newer solver in the middle, and a turning check read the fitted files of the job before. So each job sends and works in a folder with its own name (as `order/farm.sh` does), starts with no results from before in it, and prints the hash of the scripts and solids it read.
- The farm is shared. Keep to 32 processors a job, and one large job a helper at a time; more only for a long solve that uses them well, agreed with the lead.
- A job that ends with 98 was lost when a machine was replaced: send it again under a new name. Node 22 and pytetwild are there too. A script running on the farm cannot call `farm` itself: start each job from here.
- `dense/round_farm.sh` runs the whole-engine checks there.
- A check run there is the same check: same thresholds, same solids. A result made there says so and names the commit.

## Joints: `dense/joints.json` and `dense/fitup.py` (owner: joints)
Pieces share no space. Bolts, studs, rivets, stays and pins get their holes from `fitup.py`, which runs last in the build and cuts the plate by the fastening. A joint that is really tight (thread, press, shrink, weld, solder) is named as such in `joints.json`. Fit-up never hides a true collision: a pipe through a frame is mended by the owner of the shape.

## The order: `dense/order/<section>.json`, joined by `dense/order/join.py` into `dense/order.json`
A section file is a list of steps:
```json
{"id":"fg_frames.crossties", "shop":"frame gang", "title":"Bolt in the cross-ties", "do":"one or two plain sentences",
 "after":["fg_frames.stand"], "bench":"", "add":["frame/driving frame cross-tie", "bench:driver set 1"],
 "way":[0,0,-1], "how":"straight", "tool":"12 lb hammer, 1 1/4 in spanner", "is":"recorded", "src":"Machinery No. 81 p. 9, leaf n94", "why":"why now and not later"}
```
- `bench` "" is the erecting floor, the machine itself; any other name is an assembly built apart. A finished bench arrives as one body: `"add":["bench:NAME"]`.
- `way` is the direction the arriving pieces TRAVEL while going in, x forward, y left, z up; or a list of legs `[[dx,dy,dz,inches],...]` when it goes round a corner, last leg last. Leave it out to let the test look for one.
- `how`: straight, legs, screw (turns in), press, shrink, hot rivet (one head is formed in place), bent (sprung or bent in place), poured, laid (loose stuff). Anything but straight, legs, screw, press and shrink the test cannot judge by itself: give `why_not_tested`.
- `is`: **recorded** (the source describes this act at this point), **borrowed** (recorded for another class, shop or year), **assumed** (our reasoning). Always with `src` when recorded or borrowed. Do not call a thing recorded unless you have read the page.
- Every piece arrives exactly once. The machine must come apart by the same file read backwards.
- `build.json` holds 71 steps for the first thin engine, with sources. Keep its ids as the prefix of yours. Source: https://archive.org/details/locomotivebuildi00flanrich (Machinery Nos. 79 to 84, Juniata shops), page image https://archive.org/download/locomotivebuildi00flanrich/page/n<N>_w2000.jpg , full text there too.
- The test is `dense/order/prove.py`, owned by somebody who writes no step and changes no shape. Nobody else touches it. If a shape refuses, change the shape.

### Using the test (from `dense/`)
`python order/join.py` joins the section files, prints every error, writes `dense/order.json`. `python order/prove.py --only frame` tests a section, a step id or a glob `fg_*` (`--all` prints every line). Exit 1: something blocked or missing. Exit 3: clean, but only a part was tested.
- Inside a step the pieces arrive one after the other, in the order of `add`: washer, bolt, washer, nut.
- `way` is tried first. If it fails the step is BLOCKED even when another way is free; the free one is printed. Leave `way` out for a ring of bolts or rivets: each finds its own straight way.
- A straight way runs from right outside the engine to the place. A piece put in from inside the smokebox, firebox or cab needs legs, the first one in through the door.
- Pieces put in from inside: the last leg may be `[0,0,0,inches]`, each piece in its own straight way for that length: `"way":[[0,0,-1,60],[0,0,0,8]], "how":"legs"`. One step can hold a whole ring of bolts.
- `held`: "trestles", "crane", "jacks" or "blocks" where a piece touches nothing (.03 in) when it arrives. `until`: the id of the later step by which the piece carries itself (order/hangcheck.py asks for it; join.py refuses a step that is none, or that comes before).
- `how` bent, poured, laid need `why_not_tested` (hot rivet no longer: see "Rivets and riveted stays" below), and free only the rivets, the pieces with no free way as drawn, and the loose stuff. Everything else in the step, and every bench, is judged. "screw": the piece must also be able to turn in its place.
- Split pins may stand in any step: not judged if only the pieces they go through stop them.
- Room for spanner and rivet snap comes from Machinery's Handbook 1924 (pp. 832, 848, 412); socket, screwdriver and hammer sizes are assumed. `"no_tool":"reason"` moves the step's fastenings to NOT JUDGED with that reason. It is for places where the real shop used another way, not for a bolt nobody could reach: then change the shape.
- Unknown field names are errors.
- While working use --only with a step id or a glob; runs of more than 150 bodies wait in the queue. `dense/order/proof.json` and `PROOF.md` come from whole runs only.

### When a step is blocked: two searches (24 Dec 2026)
- `python order/solve.py SECTION step=ID[+ID] out=F.json` takes one step, or several of one bench, apart backwards with the prover's own tests, tools and riveting included. It answers with an order of the pieces, split where the way changes. Many steps at once on the farm: `bash dense/order/solve_farm.sh SECTION@ID[+ID] ...` (fits up first; 16 processors are enough).
- `python order/autoway.py OUT.json ID,ID` (motion's) keeps your order and looks for a way of up to three legs for each blocked body; it does not look at tools. Use it when only a few pieces are blocked; use solve.py when the order itself is in doubt.
- Read the bottom of the answer first. STUCK: never comes free. NOTOOL: free, but no room for its tool. Behind the arrow stands what is in the way, most often first. HANGS and LOOSE: what has nothing to hold on to.
- STUCK is nearly always a true fault of shape or stage. In the cab it was 3 of 1,190 bodies: glass in a closed groove, an eye threaded through a plate. First look at the shape; do not split the step to get round it.
- Run it on fitted solids. On raw ones bolt holes are not drilled yet, and bolts read as STUCK.
- It finds a free way. It does not know what a shop does: every step you take over needs a line a fitter would know (what comes, how it is carried, what holds it). Join steps of a few loose pieces to sensible ones. The number of steps is no goal.
- `python order/solve.py merge SECTION DIR` puts the answers into the order file; read every step afterwards, then prove.py decides.
- Draw a long piece along its own axis and place it with a matrix: its local z is the first way tried. Shoe keys with a hook were STUCK only because they were drawn askew.

## Notes: `dense/notes/<sub>.json`
Every kind of piece must say: `does`, `fails` (what goes wrong without it or when it breaks), `made` (raw stock, the operations, the inspection), `size_from` (published, measured, computed or assumed, and where). Short plain sentences. Never invent a published fact; an assumed one says assumed.

## Git
Commit only your own paths, at least every half hour: `git add <paths> && git commit -q -m "..." -- <paths>`. If the index is locked wait and retry; never delete the lock. No push. Never revert another's work. No agents of your own. Stop only processes you started, by number, never by name.

## Report
What is true now, with the command that shows it and what it printed; what is still false; what you assumed. A failed check is a finding, not something to phrase away.

## Rivets and riveted stays in the order (24 Dec 2026)
- They are judged by the shape they had before the end was made. Nobody draws that shape: the test makes it from the finished solid (`order/selftest.py`, 4463cc1).
- Rivet: draw the WHOLE rivet, both heads and the shank through the plates, heads round (eight sides or more). `how`: "hot rivet" is enough; `why_not_tested` is not asked any more. A rivet that is only a head cannot be judged and does not count as built.
- Stay, or tools of your own size: the step gets `"made": {"ends": "both" or "one", "drive": [width, length], "hold": [width, length], "src": "where the sizes come from"}` and `"apart": "how the made end comes off, and what is then drawn out"`. A flexible stay has a forged ball: "one".
- Rivets or stays that cannot come in straight from outside need legs, as every other piece.

## Words for sizes
printed, measured, scaled, counted, read: only with the act behind them on record (leaf, crop, pixels). Otherwise: assumed. Every owner goes through their files once before the section counts as finished.

## Where scratch files go
/tmp is only 4 GB, held in memory, and shared by all: when it was full on 24 December, everybody's command output was lost. Clones, copies of the machine, solids and pickles go into a folder of your own under the home folder (`~/scratch_<your job>`); in /tmp only small text. Clear away your own when a job is done, never anybody else's.

## A printed size never gives way to a check
If a check goes red between two printed sizes, it stays red and is written down as a finding. Before you change a shape to clear a check, look its size up in the notes; write beside the change "assumed, gave way to <check>". (24 December: a printed stirrup was widened by .6 in and called assumed; its owner found it and put it back.)

## Notes and pieces must name the same things
`python dense/notes/check.py` exits with 1 while a note names a piece that is gone; `-u` lists pieces without a note. A section counts as finished only when both lists are empty for it. It reads `dense/out`, so run it after a round. (24 December, 16:45 UTC: 237 errors over all sections.)

## A job that ends well has all its results
"exit 0" with a result missing happened three times on 24 December. Every job on the farm names the results it expects and ends with an error when one is missing or empty. A check that looked at nothing says so and fails.
