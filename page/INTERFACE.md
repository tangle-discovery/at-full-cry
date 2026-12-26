# The machine in the browser: who writes what

One page, one machine, the same solids as the pictures (`dense/out/*.npz`), never a simplified toy. `page/disco.html` (`page/index.html` is the same file) is one file under 7,200,000 bytes with no network request, no Worker, no WebAssembly, made to run in a sealed frame (`tests/frame.py`); something real moves within three seconds on an ordinary phone.

**Machine** (`page/pack.mjs` or `.py`, `page/src/machine.js`, `page/src/materials.js`, `page/build.mjs`): packs the solids and draws them.
**Experience** (`page/src/main.js`, `ui.js`, `index.src.html`, `flows.js`, `parts.js`, `steamfx.js`, `sound.js`): what a person sees, does and learns.
**Notes** (`dense/notes/*.json`): what a part says when touched. **Physics** (`physics/engine.mjs`) stays as it is.

## machine.js gives
```js
const m = await loadMachine(renderer)   // resolves when the light first level can be drawn; m.ready when names and finer levels are in
m.group                       // THREE.Group, metres, X forward, Y up, Z to the engine's right (the old page's axes)
m.nodes['mainrod_R']          // Object3D per moving node of dense/pose.json, standing in its rest pose; plus the handles below
m.kinds                       // [{sub, name, mat, tag, count, node, size:[l,w,h] in, lb}] one per packed kind; name, tag, lb are empty until m.ready
m.pick(ndcX, ndcY, camera)    // -> {kind, index, node, sub, point, normal, local, cut} or null; exact piece, honours the cut and what is opened
m.at(sel, vec3)               // where the touched spot of that piece is now, in the world (with its node, the opening and all)
m.find(sub, name | RegExp)    // -> sel of the first such piece (after m.ready)
m.sub(name)                   // -> {center, radius} of a subsystem as it stands now
m.show(sel | [sel] | kind | null)   // light up one piece, one kind (a number, or {kind, all:true}) or a list; the rest steps back
m.setCut({axis:'x|y|z', at:metres, side:1|-1, keep:false} | null)   // side 1 takes away what lies beyond `at`; normal:[x,y,z] instead of axis for any plane; keep:true leaves rods and wheels whole
m.setStep(pos, keep)          // how far she is put together: whole numbers stand between steps, the fraction moves the pieces of that step along their way; null: whole and running
m.steps, m.orderInfo          // the packed steps of dense/order.json and their totals; m.stepOf(sel), m.showStep(n), m.id(sel) -> 'sub/name#k', m.byId(id) -> sel
m.reveal({subs, alpha} | null)// let some subsystems turn to glass, for following steam or force
m.fire(x)                     // glow of the fire and the arch, 0 to 1.3
m.update(camera, dt)          // once a frame, after camera and nodes are set, before render: detail by size on screen; keeps the frame rate
m.stats                       // pieces, triangles, calls, ms, loaded 0..1, first and all (ms until drawn, until complete)
```
Handles in the cab are nodes too; only their `rotation.z` is yours, 0 as built: cab_throttle, cab_reverse, cab_brake, cab_injector, cab_cocks, cab_blower, cab_whistle, gauge_steam, door_L, door_R.

`node page/pack.mjs` turns `dense/out/*.npz`, `dense/order.json` and `dense/order/proof.json` into `page/assets/k4s.a` (first level), `k4s.b` (names and the rest), `k4s.o` (addresses and order) and `pack.json` (hash of the solids, commit). Commit all four together. `node page/build.mjs` puts them into the page. It refuses when pack, order, notes and parts list disagree; `node page/agree.mjs` says where. `ROOT=folder` takes another clone, `ORDER=file` another order; `NO_ORDER=1` builds a page that does not offer to take her apart; `TRIAL=1 OUT=file.html` builds in spite of a disagreement, never over `index.html`.

## What the page reads from the order
Steps, words, `is`, `src`, `why_not_tested`, benches and ways from `dense/order.json`; verdicts, blocking pieces, reasons and the ways the test found from `proof.json`. `hash` in proof.json must equal `python page/tests/fingerprint.py dense`; if solids, order or joints differ, every verdict is dropped and the page says "Not tested yet". A way nobody has found is not invented: the pieces appear in place and the page says that the way in is not known.

## Tests
`. ~/shop/env.sh; python page/tests/run.py [words]` runs all, or those whose name has a word in it, with four browsers in one `page` place. `PAGE=file.html` another page, `SHOTS=folder` keeps pictures, `JOBS=n`. Exit status 1: something failed; 3: something was not tried. These are Chromium with software drawing: they say nothing about the speed of a phone.

Measurements, not tests: `node page/tests/unpack_time.mjs [pack]` gives the processor seconds to unpack; `python page/tests/frame_cost.py phone|laptop` what a frame costs in each view against the whole engine. `page/tests/set.sh FOLDER OUT` packs from a clean copy of the last commit.

## Places kept for results that do not exist yet
None of these is in the page. It takes them in when the file is there; the names are a proposal to their owners.
- **Flow over one turn** (owner flow, agreed 24 Dec): see its own section below. The view stands; no engine result exists yet, so the published page offers nothing.
- **Valve setting** (owner motion). The scene `set` in `src/moments.js` runs on `physics/valvegear.mjs` and the running engine. Its two starting errors, 3/16 and 1/8 in, are ours. A file `{start:{R,L}, lead:{front,back}, thread_in, src}` would replace them.
- **Curve** (owner chassis). Wanted: `{radius_ft, poses:{node:{at:[x,y,z] in, rot:[x,y,z] degrees}}, least_clearance:[{a,b,in}]}`.

## Flow over one turn: flow/page/flow.json and flow.bin
Agreed with flow. `pack/field.mjs` checks it, `build.mjs` takes it in, `src/field.js` draws it, scene `gas` in `src/moments.js` speaks it. Budget 400 kB deflated.
```
{version:1, made_up:false, commit, hash_of_solids, method:"one sentence", validated:"one sentence", not_solved:["sentence", ...],   <- printed on the page as they stand
 error:{draught_pct,card_pct,mesh_pct}, mph, rpm, cutoff_pct, throttle, n_theta: 24|36|48,                 step i is the right crank at i/n_theta of a turn from front dead centre, running ahead
 cases:{wrong|right:{valves, x_piston:{R:[],L:[]}, x_valve:{R:[],L:[]}, draught_fire_inH2O:[], p:{cyl_RF:[],cyl_RB:[],cyl_LF:[],cyl_LB:[]}, clearance_cu_in}},   n_theta numbers each
 regions:[{id:"cyl_R"|"cyl_L"|"exhaust", kind:"slice", origin:[x,y,z], u:[..], v:[..], size:[along u, along v], fields:{p|vu|vv:{nu,nv,scale,offset,at:{wrong:byte,right:byte}}}}],
 sound:{rate,band_hz,p_at}}                                                                                                 not used by the page yet
```
flow.bin is Int8: for each field and case n_theta x nv x nu cells, u running fastest; value = cell*scale+offset; -128 = no gas there (metal, piston, valve). Units: psi gauge, ft/s, inches. x_piston is the wrist pin (`p.wx` of physics/valvegear.mjs), x_valve the valve from its middle place (`p.v`). Nothing on the left is copied from the right.
Beside them `spaces.json`, written by flow/same_spaces.py on the solids of the very pack: `{run_solids:"<hash_of_solids of flow.json>", pack_solids:"<python page/tests/fingerprint.py FOLDER, = set in pack.json>", spaces:{steam_R|steam_L|front_R|front_L|back_R|back_L|exhaust:{differ_pct:0.012,verdict:"same"|"differs"}}, valve_motion:{run,pack,verdict}, verdict:"same"|"differs"}`. FOLDER is the folder the pack is made from. Limit .1 per cent of each space.
Refused: made_up true or missing outside a trial (`TRIAL=1 OUT=...`), no spaces.json, a space or the valve motion that differs, another pack's or another run's hash, nothing said about what was not solved, lengths that do not fit. `node tests/made_up_field.mjs DIR` writes an invented field for trying the view; `FIELD=DIR` builds with it, and the page says "Made-up numbers" in every state.

## dense/notes/<subsystem>.json
```json
[{"names":["main rod brass","brass"], "title":"Big-end brass", "surprise":"", "does":"", "why":"", "made":"", "fails":"", "learned":"",
  "basis":"published|measured|computed|assumed", "src":[{"t":"short title","p":"page","u":"link"}]}]
```
`names` are the exact piece names in `dense/out/<sub>.npz`. Every field is one or two short spoken sentences, or left out. No field repeats another. A whole note is under 90 words.

## Notes of the machine writer, 24 December, 07:10
- decode.js, pack.mjs and the files k4s.a, k4s.b and k4s.o belong together: never mix them from different commits.
- Castings missing in the joined page of 06:39 (wheel centres, steam dome casing, steam pipe elbow, jacket ring): the cause is not known. Ruled out by test: misplaced solids, uploads while loading, empty draws. They stand since the drawing was rebuilt around one joined buffer.
- Seen again on 24 December on the farm: twice many pieces were missing from one drawing of the rods on a phone, once among the pictures of page-suite16 and once in 183 deliberate tries (page-holes1: 0 of 112, page-holes3: 1 of 71). In the second case the same data drawn again stood right. The books were right each time looked at (`books()`, 792 random views, 0 missing), so the fault lies between the page and the graphics driver. Not cured.
- The live engine: `src/quick.js` is `physics/engine.mjs` step written out for speed, compared by `tests/quick_unit.mjs`. Where a frame's worth costs more than 2.2 ms it sets `e.spare` and reads back a turn that repeats.
- The four beats: `flow/page/beats_1d.json`. `agree.mjs` stops the build when its figures no longer fit the page's sentences.
- How it is drawn: only the finest version of each solid is sent; the page makes three coarser ones itself. All pieces over about 4 in lie in one joined buffer in a coarse version, with their number at every corner; a byte per piece in a texture says drawn, hidden, cut, or drawn finer elsewhere. Finer versions and small pieces are drawn one solid at a time, up to about 300 draws whole and 600 cut, opened or in the cab, those first that put the most wrong points of the screen right. Counted without a screen; no phone has been measured.
- Not drawn while she is closed: what no eye reaches from 52 sides (a flag per piece in the pack), lagging, fire brick, and soot inside the boiler. The glass over the dials is never drawn.

## Places, valves, farm (24 Dec, later)

- **Places.** `src/places.js`: the page's written places were made for one state of the machine (REF). `pack.mjs` stores the marks of its own set (from that set's `dense/layout.py`) in `pack.json` as `where`; `build.mjs` bakes them in; `D(x,y,z)` moves every written place with them. `Dr` is for places read from the machine itself: never move those twice. Lengths of the running gear come from the resting nodes and from `physics/valvegear.mjs`.
- **Valve scene.** `src/valves.js`, scene `set`. Faults and acts come from `dense/valve_setting.json`. What "equal" can mean is found on the gear as it is (`best`). `shopFits` asks whether the shop's acts still reach it; if not, the button says "show me" and tells that the page found the way itself. The sound is a stand-in and the page says so once sound is on.
- **Tests on the farm.** `page/tests/farm_suite.sh send PAGE.html page-NAME [names]`, then `farm wait page-NAME`: the whole suite on a graphics card in about 90 s. `farm_rate.sh`: frame times. `load_often.py`: many loads. `farm_set.sh send page-NAME`: build, order and pack of the last commit. A job's text comes back only when it ends.
- **To publish**: see the section at the end.
- **How the page is packed** (24 Dec). Bytes travel as 7-bit text (`pack/text7.mjs`, `src/bytes.js`): an eighth over instead of a quarter. The program itself travels deflated in `k4s-p`; `src/start.js` sets it going. 7.46 MB became 6.38 with not one solid changed. On the evening of 24 December the sheets had got their thousands of rivet holes and the page stood at 7.9 MB: since then the finest version sent may stand off the solid a little (`SMALL`, `loose` in pack.mjs give how much) and only where nobody looks closely (`loose` in pack.mjs): not at rods, wheels, valve gear, frame, cylinders or back head. The build and `check_page.mjs` refuse 7,200,000 bytes or more, counted as the file on disk. The file must be served as UTF-8 and unchanged.
- **Dirt has its place** (24 Dec). `wear()` in `src/machine.js` reads pins, bushes and rims off her own pieces by name (bush, bushing, brass, pin; tyre, wheel); `src/materials.js` hangs oil, grease and brake dust on them. A new rod needs nothing here if its bush is called one. The rules are the pictures' (renders/mats.py), set by eye against photographs of other engines of her class.
- **Light below her.** Rays to the ground under her give no light back (`pack/shadow.mjs`); the shade on the ground follows her axles.
- **When she is first seen**: `tests/first_picture.py PAGE`.
- Wherever her computed cylinder pressure is shown, the words `HELD` (`src/flows.js`) stand beside it: under the diagram and in the cylinder's answer on the steam path. Test: `the_pressure_says_how_it_was_checked`.

## The final page from one named commit
From `~/machine`, with C the named commit and P the `dense/order/proof.json` of the prover's whole run on C (its `hash` must be that of C's solids, order and joints):
```
. ~/shop/env.sh; export PATH=$PATH:~/shop/bin
page/publish.sh send  C page-final P            # some 10 minutes once it has a place on the farm
farm wait page-final                            # must end with: exit 0. pack.log must not say "left out"
page/publish.sh build C page-final P            # must end with the size and no line DISAGREE
page/publish.sh test  page-final-suite
farm wait page-final-suite                      # last line: 0 failed, 0 not tried
page/publish.sh take                            # then the git commands it prints
```
Without P leave it out in both places: the page then says at every step that it is not tested, and in its summary that the order is not proven. `build` works in a clean copy of C (`~/render/page/final`), so nobody's half-done work gets in. It stops when: the solids were not committed; a kind, count or weight differs from the parts list; a note names a piece that is gone; a piece has no step; a number spoken by the page differs from the solids; LIMITS.md no longer begins with "Nothing here has been built"; the page is 7 MB or more.

To look at any page: `page/serve.sh FOLDER [PORT]`, then http://127.0.0.1:8741/ .

## Where the numbers on the page come from
Parts, finish and load: parts-dense.csv, compared with the pack. A part's size and weight: the solid, with the densities of make.py. Figures inside sentences: `pack/figures.mjs` from machine.json, physics/params.mjs and the parts list. Moving figures: the running engine model. Order and verdicts: dense/order.json and proof.json; when proof.json was given on earlier shapes the page gives its totals and says so (`PROOF=file` for a trial). Valve setting: dense/valve_setting.json. Beats: flow/page/beats_1d.json. Measured beside computed: worked out at every build. Known limits: dense/LIMITS.md word for word.

Pictures the page carries: `renders/hero.png` (made small by poster.py, one picture for every screen) and, if there is one, `renders/web/pano.jpg`. renders/make.py writes the commit into the picture's comment and into the json beside it; `pack/pictured.mjs` wants both, alike, without uncommitted changes, and equal to the pack's commit. A trial is warned, a final build stops.
