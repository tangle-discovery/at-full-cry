# For every builder

We are rebuilding Pennsylvania Railroad K4s No. 1737 (1914) as a dense machine: 8,000 or more separate pieces. You own ONE file, `~/machine/dense/<sub>.py`, and nobody else's. It writes `~/machine/dense/out/<sub>.npz`.

**Read first (five minutes, no more):** `kit.py` (the parts kit and its rules), `layout.py` (every shared dimension, joint and lane), `LOOK.md` when it is there (what photographs show; it gets better, read it again after your rough version). `~/machine/machine.json` has every printed size with its source.

**How to work**
1. `. ~/shop/env.sh; cd ~/machine/dense`. Write a rough COMPLETE version of your subsystem within 10 minutes: every kind of part on your list present, roughly right, in place. Run it, look at it, commit it. Then make it dense.
2. Look with your own eyes, often: `./view.sh ~/render/view_<sub>.png <sub> -55 12 900` then open the picture with the Read tool. Azimuth 0 looks from ahead, -90 from the engine's right (the camera's side), 180 from behind. Add `lo hi` as `x:y:z x:y:z` to look into one corner. Show neighbours too: `boiler,smokebox`. After your first version always look at yourself together with your neighbours.
3. Commit your script every 10 to 15 minutes, and ONLY the script (the .npz files are ignored by git now; the fitter commits one finished set at the end). From `~/machine`: `git add dense/<sub>.py && git commit -q -m "..." -- dense/<sub>.py`. If git says the index is locked, wait a few seconds and try again; never delete the lock.

**What counts**
- Every piece is a closed solid that does a job, with a name a railroad man would use. Build a repeated part once and place it many times (`at=[...]`).
- Density with reasons. The middle is full: hardware seen through gaps in other hardware, three or four layers deep. No plain cylinders, no blank boxes. No pipe without clamps every 30 to 40 in and a union or flange at its ends. No flange without bolts. No hole without what goes in it. No bolt without its nut, no pin without its cotter or collar. Castings have ribs, bosses, pads, fillets and machined faces of another material than their cast skin; rods have fluted webs; plates have rivets and laps.
- Any cut anywhere must convince: put in what is inside (bushings, brasses, packing rings, cellars, oil ways, springs, stems).
- Keep our correct dimensions from `machine.json` and `layout.py`. `kit.old('node')` gives the present solids; keep a good one as it is and add to it, or cut it into its true pieces, or replace it. When your subsystem is there, the old one is no longer shown, so nothing may be lost.
- Fit your neighbours at the joint faces named in `layout.PORTS` and keep to your lane. Nothing floats, nothing passes through anything else. If a joint is unclear, choose the sensible thing, write it in a comment at the top of your file under `JOINTS`, and tell the neighbour with a short message.
- Never invent a published fact. Each `add` has a `tag`: 'printed', 'scaled', 'calculated' or 'assumed'.
- Triangles: repeated small parts under about 300 each, and at most about 1.5 million drawn for your subsystem. Small round parts do not need 64 sides.
- Materials: use the names in `kit.MATS`. Outside surfaces: `paint_black` or `cast` for frames, castings, brackets; `paint_green` for jacket, cab and tank; `smokebox` for the front end; `ground` only where parts rub or are kept bright (rods, piston rod, guides, tyre tread, pins); `turned` for bolts and machined faces; `steel` for nuts and dull steel; `forged` for dark forgings.

**House rules.** Eight processors are shared by twenty people: builds and views are light, so use `view.sh` as it is, one at a time, and start nothing heavier. Scratch files in ~/render or your own folder under the home folder, not /tmp. Never use `pkill -f`; stop only what you started. Do not start agents of your own. Everything here becomes public: no personal names, addresses or account names in files or messages.

**Report** when your dense version is committed: pieces, kinds, what you are proud of, what is still weakest, what you assumed. Then you may be sent the faults that fresh eyes found.

**Added 05:20.** Also read the second half of `~/lane/kit/LOOK.md` (an earlier team, what photographs corrected): real metal is darker than ours; castings have thick rounded lips and flat bright seats only where a bolt sits; links widen smoothly into their eyes; small pipes follow the body in twos and threes. Names and addresses of the other builders: `~/builders.txt`; write to a neighbour directly about a joint. JAW is 17.5 now, and the tender deck is at z=38 (see `layout.py`, it has moved on since 05:09).

**The machine is short of processor and memory (05:33). Binding for everybody.**
- Two CAD jobs, one render and two light previews at a time, for all of us together. The tools queue by themselves now: a script that makes a `Sub` waits its turn, and so does `view.sh`. If a run says nothing for a while, it is waiting; run it in the background and do something useful meanwhile. Do not start it twice.
- `view.sh` no longer uses Blender: it is our own quick viewer (`look.py`), with sun shadow and part edges, and it can open the machine: `cut=y:0`, or `cut=y:-44` for the cylinder. `at=400:300` names the piece under a pixel. No builder runs Blender, not even once. Stop any Blender you started.
- Anything else that is heavy goes through `python dense/slot.py geo COMMAND...` (or `look COMMAND...`).
- Test one part or one corner, not your whole subsystem: `if __name__=='__main__'` with an argument that builds only one group is worth the two minutes. The whole machine is looked at by the lead and the fitter only.
- `LOOK.md` is finished (05:28): read your section again. The road's own part drawings are listed there by page; the scans are in `~/look_src/dict`, the photographs in `~/look_src/commons`. Look, never copy into the repository.

**No clash checks of your own (05:51).** The fitter runs one check of the whole machine all the time and writes `~/render/fit/<sub>.txt`: your worst overlaps and loose pieces, with place, neighbour and the view that shows them, renewed every few minutes. Read that file; do not start `fitcheck.py` or your own version of it. The two CAD places are for building only. When two pieces of different builders overlap, the one whose piece is easier to move moves it.
