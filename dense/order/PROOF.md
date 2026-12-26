# Can she be put together in this order?

Written by `python dense/order/prove.py` on the solids 29df524ac0d66243 (commit 1b5a119). Nothing here has been built in metal: this is a test of the drawn solids.

**Not yet.**

**Passed as a film, but sharing more than 0.012 in at one place: 170 bodies, 170 of them without a reason.** They are listed by name below.

```
35546 bodies in 1460 steps
PROVEN      21858 bodies: a free way in, something to rest on, room for the tool
            ways: 336 straight as declared, 2524 by legs, 23340 straight ways the test found, 290 first on their bench; tools: 17678 fastenings have room
BLOCKED     10739 bodies: 6488 have no way in, 702 touch nothing and nothing is said to hold them, 5790 have no room for the tool (for 1895 of them there is room in another order), 0 meet something when slid out as solids; one body may have several faults
            the solids confirm every block but 0, where the rays alone speak
            1190 of the proven bodies passed only by a rule that lets something through: 363 because the solids share no more than a film where the rays saw a block, 122 because paint no thicker than 0.05 in stops nobody, 764 because the solids, not the picture, gave the tool its room, or let it share no more than a film with something (a body may be in two)
            170 of those that passed as a film share, somewhere on the way in or in the seat, something thicker than 0.012 in at its thickest place, though not in the mean: listed by name; 170 of these have no reason given in their step (`thick`), and there may be none for a yes
            12100 rivets and stays were judged by their shape before an end was made in place, and 2063 of them have room for tools of the size their own step gives; 484 split pins by their shape before the legs were spread, and 71 of these are proven
NOT JUDGED  2905 bodies (listed with the reason; also listed, when a body is blocked besides)
ONLY A HEAD 44 rivets are drawn as a head without a shank: they fasten nothing and are counted in none of the above
            21858 + 10739 + 2905 + 44 = 35546 bodies
NO PARTS    3746 bodies of load and thick finish (finish.json) are counted in none of these; 1362 of them would be blocked. 273 films and marks come last
MISSING     0 errors in the order files (join.py)
HANGING     761 bodies are not joined by contacts to what stands by the end of their step, and nothing is said to hold them; 609 are held with no end named, 5 longer than was said; 516 are held and joined in time or on a bench. A line of its own: these bodies are counted above as well
BACKWARD    26439 of 26439 proven bodies slid out of the finished engine as solids, 1932922 cuts: 0 meet something and count as blocked
SHARED      33 pairs share space with no joint declared, 236 with one
```

## Missing or wrong in the order files

None.

## No way in

| step | body | how many | what stops it | sharing metal with it in their seat |
|---|---|---|---|---|
| bm_fit.throttle_stem | backhead/coupling jam nut | 1 | backhead/throttle stem coupling#0 |  |
| bm_fit.door_leaf | backhead/register pin nut | 1 | backhead/fire door liner#0 |  |
| bm_fit.reducing_valve | backhead/reducing valve bolt | 2 | backhead/reducing valve T handle#0 |  |
| bm_fit.reducing_valve | backhead/reducing valve screw | 1 | backhead/reducing valve T handle#0 |  |
| bm_fit.reducing_valve | backhead/reducing valve lock nut | 1 | backhead/reducing valve T handle#0 |  |
| bm_fit.injector_right | backhead/injector fulcrum lug | 1 | backhead/injector starting lever pin#2 |  |
| bm_fit.injector_right | backhead/injector overflow cam | 1 | backhead/injector overflow valve dome#0 |  |
| bm_fit.injector_right | backhead/injector overflow cam shaft | 1 | backhead/injector overflow valve dome#0, backhead/injector overflow cam#0 |  |
| bm_fit.injector_right | backhead/injector inlet valve | 1 | backhead/injector inlet valve cap#0 |  |
| bm_fit.injector_right | backhead/injector stuffing box flange nut | 1 | backhead/injector body#0, backhead/injector water valve plug#0, backhead/injector overflow valve#0 |  |
| bm_fit.injector_right | backhead/injector gland follower nut | 1 | backhead/injector steam spindle#0, backhead/injector starting lever link#0, backhead/injector starting lever link#2 |  |
| bm_fit.injector_right | backhead/injector dome nut | 1 | backhead/injector overflow cam shaft#0 |  |
| bm_fit.injector_right | backhead/injector starting lever pin cotter | 1 | backhead/injector starting lever pin#0 |  |
| bm_fit.injector_left | backhead/injector fulcrum lug | 1 | backhead/injector starting lever pin#3 |  |
| bm_fit.injector_left | backhead/injector overflow cam | 1 | backhead/injector overflow valve dome#1 |  |
| bm_fit.injector_left | backhead/injector overflow cam shaft | 1 | backhead/injector overflow valve dome#1, backhead/injector overflow cam#1 |  |
| bm_fit.injector_left | backhead/injector inlet valve | 1 | backhead/injector inlet valve cap#1 |  |
| bm_fit.injector_left | backhead/injector stuffing box flange nut | 1 | backhead/injector body#1, backhead/injector water valve plug#1, backhead/injector overflow valve#1 |  |
| bm_fit.injector_left | backhead/injector gland follower nut | 1 | backhead/injector steam spindle#1, backhead/injector starting lever link#1, backhead/injector starting lever link#3 |  |
| bm_fit.injector_left | backhead/injector dome nut | 1 | backhead/injector overflow cam shaft#1 |  |
| bm_fit.injector_left | backhead/injector starting lever pin cotter | 1 | backhead/injector starting lever pin#1 |  |
| rv_gear.screw | backhead/reverse screw bearing bush | 1 | backhead/reverse screw bearing block#0 |  |
| rv_gear.screw | backhead/reverse screw | 1 | backhead/reverse screw bearing bush#0 |  |
| rv_gear.bearings | backhead/thrust bearing seat, spherical | 1 | backhead/reverse screw#0 |  |
| rv_gear.bearings | backhead/thrust bearing race, seated | 1 | backhead/reverse screw nut#0, backhead/screw nut key#0 |  |
| rv_gear.bearings | backhead/thrust bearing race, turning | 1 | backhead/reverse screw#0 |  |
| rv_gear.bearings | backhead/thrust ball cage | 1 | backhead/thrust bearing race, turning#0 |  |
| rv_gear.bearings | backhead/thrust ball cage | 1 | backhead/reverse screw#0 |  |
| rv_gear.bearings | backhead/thrust ball | 18 | backhead/thrust bearing race, turning#0 |  |
| rv_gear.bearings | backhead/thrust ball | 16 | backhead/reverse screw nut#0, backhead/thrust bearing race, turning#1 |  |
| rv_gear.bearings | backhead/thrust ball | 2 | backhead/reverse screw nut#0, backhead/screw nut key#0, backhead/thrust bearing race, turning#1 |  |
| rv_gear.bearings | backhead/ring nut on the reverse screw, slotted | 2 | backhead/reverse screw#0 |  |
| rv_gear.bearings | backhead/reverse gear top slide | 1 | backhead/top slide stud#0, backhead/top slide stud#1, backhead/top slide stud#2, backhead/top slide stud#3 |  |
| rv_gear.bearings | backhead/reverse gear crosshead | 1 | backhead/reverse screw bearing block#0, backhead/reverse screw nut#0, backhead/screw nut key#0, backhead/top slide stud#0 |  |
| rv_gear.bearings | backhead/bottom slide screw | 4 | backhead/reverse gear bottom slide#0 |  |
| rv_gear.wheel | backhead/reversing wheel rim | 1 | backhead/reversing wheel#0 |  |
| rv_gear.wheel | backhead/reversing wheel handle | 1 | backhead/reversing wheel handle pin#0 |  |
| rv_gear.wheel | backhead/latch plunger | 1 | backhead/reverse gear top slide#0 |  |
| rv_gear.wheel | backhead/reversing wheel bolt | 4 | backhead/reversing wheel#0 |  |
| rv_gear.wheel | backhead/wheel key | 1 | backhead/reverse screw#0, backhead/reversing wheel#0 |  |
| er_mount.shaker_bench | backhead/shaker lever | 4 | backhead/shaker shaft#0 |  |
| er_mount.shaker_bench | backhead/shaker shaft cotter | 1 | backhead/shaker shaft#0 | 1 |
| er_mount.steam_gauge | backhead/steam gauge glass | 1 | backhead/steam gauge rim#0 |  |
| er_mount.steam_gauge | backhead/steam gauge needle | 1 | backhead/steam gauge glass#0 |  |
| er_mount.steam_gauge | backhead/steam gauge needle boss | 1 | backhead/steam gauge glass#0, backhead/steam gauge needle#0 |  |
| er_mount.air_gauge | backhead/air gauge glass | 1 | backhead/air gauge rim#0 |  |
| er_mount.air_gauge | backhead/air gauge needle | 1 | backhead/air gauge glass#0 |  |
| er_mount.air_gauge | backhead/air gauge second needle | 1 | backhead/air gauge glass#0 |  |
| er_mount.air_gauge | backhead/air gauge needle boss | 1 | backhead/air gauge glass#0, backhead/air gauge needle#0, backhead/air gauge second needle#0 |  |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge glass | 1 | backhead/brake cylinder gauge rim#0 |  |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge needle | 1 | backhead/brake cylinder gauge glass#0 |  |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge second needle | 1 | backhead/brake cylinder gauge glass#0 |  |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge needle boss | 1 | backhead/brake cylinder gauge glass#0, backhead/brake cylinder gauge needle#0, backhead/brake cylinder gauge second needle#0 |  |
| er_mount.steam_heat_gauge | backhead/steam heat gauge glass | 1 | backhead/steam heat gauge rim#0 |  |
| er_mount.steam_heat_gauge | backhead/steam heat gauge needle | 1 | backhead/steam heat gauge glass#0 |  |
| er_mount.steam_heat_gauge | backhead/steam heat gauge needle boss | 1 | backhead/steam heat gauge glass#0, backhead/steam heat gauge needle#0 |  |
| er_mount.gauge_lamp | backhead/lamp burner | 1 | backhead/gauge lamp body#0 |  |
| er_mount.lubricator_bench | backhead/sight feed glass | 5 | backhead/sight feed bezel#0 |  |
| er_mount.lubricator_bench | backhead/sight feed nozzle | 5 | backhead/lubricator body#0 |  |
| er_mount.lubricator_bench | backhead/level glass fitting | 1 | backhead/lubricator body#0 |  |
| er_mount.lubricator_bench | backhead/level glass guard | 1 | backhead/level glass fitting#0 |  |
| er_mount.lubricator_bench | backhead/feed regulating nut | 5 | backhead/feed regulating wheel#0 |  |
| er_mount.lubricator_bench | backhead/lubricator steam packing nut | 1 | backhead/lubricator steam handwheel#0 |  |
| er_mount.lubricator_bench | backhead/lubricator water feed packing nut | 1 | backhead/lubricator water feed handwheel#0 |  |
| er_mount.engineers_handle | backhead/engineer's brake valve latch spring | 1 | backhead/engineer's brake valve handle#0 |  |
| er_mount.engineers_valve | backhead/engineer's brake valve rotary valve | 1 | backhead/engineer's brake valve handle#0 |  |
| er_mount.engineers_valve | backhead/engineer's brake valve rotary seat | 1 | backhead/engineer's brake valve body#0 |  |
| er_mount.engineers_valve | backhead/brake valve badge | 1 | backhead/engineer's brake valve pipe bracket#0 |  |
| er_mount.engineers_valve | backhead/engineer's brake valve bolt | 1 | backhead/engineer's brake valve notched quadrant#0 |  |
| er_mount.engineers_valve | backhead/engineer's brake valve bolt | 1 | backhead/engineer's brake valve handle#0, backhead/engineer's brake valve handle latch#0, backhead/engineer's brake valve latch spring#0, backhead/engineer's brake valve notched quadrant#0 |  |
| er_mount.engineers_valve | backhead/engineer's brake valve bolt nut | 4 | backhead/engineer's brake valve pipe bracket#0 |  |
| er_mount.independent_handle | backhead/independent brake valve latch spring | 1 | backhead/independent brake valve handle#0 |  |
| er_mount.independent_valve | backhead/independent brake valve rotary valve | 1 | backhead/independent brake valve handle#0 |  |
| er_mount.independent_valve | backhead/independent brake valve rotary seat | 1 | backhead/independent brake valve body#0 |  |
| er_mount.independent_valve | backhead/independent brake valve bolt | 1 | backhead/independent brake valve handle#0, backhead/independent brake valve handle latch#0, backhead/independent brake valve latch spring#0, backhead/independent brake valve notched quadrant#0 |  |
| er_mount.independent_valve | backhead/independent brake valve bolt | 1 | backhead/independent brake valve notched quadrant#0 |  |
| er_mount.independent_valve | backhead/independent brake valve bolt nut | 4 | backhead/independent brake valve pipe bracket#0 |  |
| er_pipe.squirt_hose | backhead/squirt hose coupling | 1 | backhead/squirt hose#0 |  |
| er_pipe.squirt_hose | backhead/hose band | 1 | backhead/hose nozzle#0 |  |
| er_pipe.squirt_hose | backhead/hose band | 1 | backhead/squirt hose#0, backhead/squirt hose coupling#0 |  |
| steam_up.hand_lantern | backhead/lantern guard wire | 3 | backhead/lantern hood#0 | 3 |
| steam_up.long_can | backhead/oil can spout | 1 | backhead/long spout oil can#0 |  |
| steam_up.long_can | backhead/oil can hoop | 2 | backhead/long spout oil can#0 |  |
| barrel.lap_strip | firebox/side seam inside strap | 1 | firebox/right side sheet#0, firebox/roof sheet#0 |  |
| barrel.lap_strip | firebox/side seam inside strap | 1 | firebox/left side sheet#0, firebox/roof sheet#0 |  |
| barrel.lap_strip | firebox/safety valve liner sheet | 1 | firebox/roof sheet#0 |  |
| barrel.lap_strip | firebox/roof angle beside the safety valves | 2 | firebox/roof sheet#0 |  |
| barrel.gusset_rivets | boiler/roof gusset angle rivet | 5 | boiler/dome course, upper sheet#0, boiler/roof gusset angle#0, boiler/roof gusset angle#1, boiler/roof gusset plate#0 |  |
| barrel.gusset_rivets | boiler/roof gusset angle rivet | 17 | boiler/dome course, upper sheet#0, boiler/roof gusset angle#0, boiler/roof gusset angle#1, boiler/roof gusset angle#2 |  |
| barrel.gusset_rivets | boiler/roof gusset angle rivet | 1 | boiler/dome course, upper sheet#0, boiler/steam dome#0, boiler/dome flange rivet#23, boiler/dome flange rivet#24 |  |
| barrel.gusset_rivets | boiler/roof gusset angle rivet | 5 | boiler/dome course, upper sheet#0 |  |
| bm_fit.hangers | boiler/dry pipe hanger | 1 | boiler/second course sheet#0 |  |
| bm_fit.hangers | boiler/dry pipe hanger | 1 | boiler/second course sheet#0, boiler/second course inside butt strap#0 |  |
| bm_fit.hangers | boiler/dry pipe hanger | 2 | boiler/third course sheet#0 |  |
| bm_fit.hangers | boiler/feed pipe hanger | 3 | boiler/dome course, upper sheet#0 |  |
| bm_fit.hangers | boiler/feed pipe hanger | 2 | boiler/second course sheet#0 |  |
| bm_fit.hangers | boiler/feed pipe hanger | 2 | boiler/third course sheet#0 |  |
| bm_fit.hanger_rivets | boiler/feed pipe hanger rivet | 3 | boiler/dome course, upper sheet#0, boiler/feed pipe hanger#0 |  |
| bm_fit.hanger_rivets | boiler/feed pipe hanger rivet | 2 | boiler/second course sheet#0, boiler/feed pipe hanger#1 |  |
| bm_fit.hanger_rivets | boiler/feed pipe hanger rivet | 2 | boiler/third course sheet#0, boiler/feed pipe hanger#5 |  |
| dry_pipe.bolts_left | boiler/dry pipe flange bolt | 4 | boiler/standpipe and elbow#0 |  |
| dry_pipe.bolts_right | boiler/dry pipe flange bolt | 4 | boiler/standpipe and elbow#0 |  |
| bm_fit.dry_pipe_cap_bolts | boiler/dry pipe hanger bolt | 8 | boiler/dry pipe collar at the tube sheet#0 |  |
| bm_fit.crank | boiler/throttle stem pin | 1 | boiler/dry pipe hanger#0, boiler/dry pipe hanger#1, boiler/dry pipe hanger#2, boiler/dry pipe hanger#3 |  |
| bm_fit.crank | boiler/throttle stem pin cotter | 1 | boiler/bell crank#0, boiler/throttle stem jaw#0, boiler/throttle stem pin#0 |  |
| throttle_rod.make | boiler/throttle rod lock nut | 2 | boiler/throttle rod#0 |  |
| throttle_rod.make | boiler/throttle rod adjusting sleeve | 1 | boiler/throttle rod#0 |  |
| brake_parts.hanger_front_right | brakes/brake shoe key | 1 | brakes/driver brake hanger#2 |  |
| brake_parts.hanger_front_left | brakes/brake head pin split pin | 1 | brakes/driver brake shoe#0 |  |
| brake_parts.hanger_middle_right | brakes/brake shoe key | 1 | brakes/driver brake hanger#3 |  |
| brake_parts.hanger_middle_left | brakes/brake head pin split pin | 1 | brakes/driver brake shoe, plain#0 |  |
| brake_parts.hanger_rear_right | brakes/brake shoe key | 1 | brakes/rear driver brake hanger#1 |  |
| brake_parts.hanger_rear_left | brakes/brake head pin split pin | 1 | brakes/driver brake shoe#1 |  |
| pump.air_end_1 | brakes/air gland nut | 1 | brakes/centre piece#0 |  |
| pump.air_end_3 | brakes/air piston nut | 1 | brakes/piston rod#0 |  |
| pump.air_end_7 | brakes/air piston nut | 1 | brakes/piston rod, low pressure#0 |  |
| pump.air_end_7 | brakes/centre piece bolt | 2 | brakes/air cylinder#0 |  |
| pump.air_end_7 | brakes/lower head bolt | 4 | brakes/air cylinder#0 |  |
| pump.air_end_7 | brakes/centre piece bolt | 5 | brakes/steam cylinder#0 |  |
| pump.air_end_7 | brakes/top head bolt | 4 | brakes/steam cylinder#0 |  |
| pump.small_1 | brakes/steam cylinder lagging | 1 | brakes/piston rod, low pressure#0, brakes/steam cylinder#0 |  |
| pump.small_1 | brakes/steam cylinder jacket | 1 | brakes/piston rod, low pressure#0, brakes/steam cylinder#0, brakes/steam cylinder lagging#0 |  |
| pump.small_1 | brakes/pump exhaust union tail | 1 | brakes/steam cylinder#0 |  |
| brake_parts.pump_bracket | brakes/pump bolt | 4 | brakes/pump bracket#0 |  |
| cab_made.sheets | cab/side sheet packing strip | 2 | cab/side top angle#0 |  |
| cab_made.sheets | cab/front sheet arch angle | 1 | cab/side top angle#0, cab/side top angle#1 |  |
| cab_made.sheets | cab/back window screw | 2 | cab/front cab sheet, upper right#0, cab/boiler opening angle ring#0 |  |
| cab_made.sheets | cab/back window screw | 2 | cab/front cab sheet, upper right#0 |  |
| cab_made.sheets | cab/back window screw | 2 | cab/front cab sheet, upper left#0, cab/boiler opening angle ring#0 |  |
| cab_made.sheets | cab/back window screw | 2 | cab/front cab sheet, upper left#0 |  |
| cab_made.sheets | cab/reverse gear opening rivet | 6 | cab/front cab sheet, lower right#0 |  |
| cab_made.roof | cab/eaves strip | 1 | cab/roof sheet, right, no. 1 from the back#0, cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, right, no. 4 from the back#0 |  |
| cab_made.roof | cab/eaves strip | 1 | cab/roof sheet, left, no. 1 from the back#0, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0 |  |
| cab_made.roof | cab/eaves angle, overhang | 1 | cab/corner bracket rivet#3, cab/corner bracket rivet#4, cab/corner bracket rivet#5, cab/roof sheet, right, no. 1 from the back#0 |  |
| cab_made.roof | cab/eaves angle, overhang | 1 | cab/corner bracket rivet#9, cab/corner bracket rivet#10, cab/corner bracket rivet#11, cab/roof sheet, left, no. 1 from the back#0 |  |
| cab_made.roof | cab/hatch runner cross tie | 2 | cab/hatch runner#0, cab/hatch runner#1 |  |
| cab_made.roof | cab/hatch cover stiffener, angle iron | 3 | cab/hatch cover#0 |  |
| cab_made.roof | cab/hatch roller | 6 | cab/hatch cover#0 |  |
| cab_made.roof | cab/hatch roller pin | 6 | cab/hatch cover#0, cab/hatch roller#0 |  |
| cab_made.roof | cab/roof lap rivet | 2 | cab/eaves angle, overhang#0 |  |
| cab_made.roof | cab/roof lap rivet | 2 | cab/rain gutter#0 | 2 |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, right, no. 3 from the back#0, cab/eaves strip#0 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0, cab/eaves strip#1 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, right, no. 3 from the back#0 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, right, no. 4 from the back#0, cab/eaves strip#0 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0, cab/eaves strip#1 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, right, no. 4 from the back#0 |  |
| cab_made.roof | cab/roof lap rivet | 1 | cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0 |  |
| cab_made.roof | cab/roof edge rivet | 1 | cab/roof sheet, right, no. 4 from the back#0, cab/rain gutter#0, cab/roof edge half-round#0 |  |
| cab_made.roof | cab/roof edge rivet | 1 | cab/roof sheet, left, no. 4 from the back#0, cab/rain gutter#1, cab/roof edge half-round#0 |  |
| cab_made.roof | cab/roof eaves rivet | 3 | cab/roof sheet, right, no. 2 from the back#0, cab/eaves strip#0 |  |
| cab_made.roof | cab/roof eaves rivet | 9 | cab/roof sheet, right, no. 4 from the back#0, cab/eaves strip#0 |  |
| cab_made.roof | cab/roof eaves rivet | 8 | cab/roof sheet, right, no. 3 from the back#0, cab/eaves strip#0 |  |
| cab_made.roof | cab/roof eaves rivet | 3 | cab/roof sheet, left, no. 2 from the back#0, cab/eaves strip#1 |  |
| cab_made.roof | cab/roof eaves rivet | 9 | cab/roof sheet, left, no. 4 from the back#0, cab/eaves strip#1 |  |
| cab_made.roof | cab/roof eaves rivet | 8 | cab/roof sheet, left, no. 3 from the back#0, cab/eaves strip#1 |  |
| cab_made.posts | cab/roof lining board | 12 | cab/roof sheet, right, no. 1 from the back#0, cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, right, no. 4 from the back#0 |  |
| cab_made.posts | cab/roof lining board | 6 | cab/boiler opening angle ring#0, cab/front sheet arch angle#0, cab/roof lining board#0 |  |
| cab_made.posts | cab/roof lining board | 6 | cab/front sheet arch angle#0, cab/roof lining board#2 |  |
| cab_made.posts | cab/roof lining board | 1 | cab/back cab sheet, left#0, cab/front sheet arch angle#0 |  |
| cab_made.posts | cab/roof lining board | 10 | cab/roof sheet, left, no. 1 from the back#0, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0 |  |
| cab_made.posts | cab/roof lining board | 2 | cab/roof sheet, right, no. 1 from the back#0, cab/roof sheet, crown, no. 1 from the back#0, cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, crown, no. 2 from the back#0 |  |
| cab_made.posts | cab/roof lining board | 10 | cab/roof sheet, crown, no. 1 from the back#0, cab/roof sheet, crown, no. 2 from the back#0, cab/roof sheet, crown, no. 3 from the back#0, cab/roof sheet, crown, no. 4 from the back#0 |  |
| cab_made.posts | cab/roof lining board | 2 | cab/roof sheet, left, no. 1 from the back#0, cab/roof sheet, crown, no. 1 from the back#0, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, crown, no. 2 from the back#0 |  |
| cab_made.posts | cab/roof lining board | 1 | cab/cab side sheet, upper#1, cab/roof sheet, left, no. 1 from the back#0, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0 |  |
| cab_made.posts | cab/roof lining board, back | 16 | cab/roof sheet, crown, no. 1 from the back#0, cab/roof sheet, crown, no. 2 from the back#0, cab/roof sheet, crown, no. 3 from the back#0, cab/hatch coaming angle, end#1 |  |
| cab_made.posts | cab/roof lining board, front end | 1 | cab/boiler opening angle ring#0, cab/front sheet arch angle#0, cab/roof lining board#30 |  |
| cab_made.posts | cab/roof lining board, front end | 14 | cab/boiler opening angle ring#0, cab/front sheet arch angle#0, cab/roof lining board, front end#0 |  |
| cab_made.posts | cab/roof lining board, front end | 1 | cab/roof sheet, crown, no. 4 from the back#0, cab/hatch coaming angle, end#0, cab/hatch runner#1, cab/hatch runner stop#3 |  |
| cab_made.posts | cab/carline foot | 3 | cab/side top angle#0 |  |
| cab_made.posts | cab/carline foot | 8 | cab/side top angle#0, cab/side sheet bottom angle#0 |  |
| cab_made.posts | cab/carline foot | 1 | cab/side top angle#0, cab/reverse gear opening angle#0 |  |
| cab_made.posts | cab/wall plate | 2 | cab/side top angle#0, cab/side sheet rivet#172, cab/side sheet rivet#173, cab/side sheet rivet#174 |  |
| cab_made.posts | cab/wall plate end block, back | 2 | cab/side sheet bottom angle#0, cab/back corner post, angle iron#0, cab/side sheet rivet#0 |  |
| cab_made.posts | cab/wall plate end block, front | 2 | cab/side sheet bottom angle#0, cab/front corner angle#0, cab/front sheet arch angle#0 |  |
| cab_made.posts | cab/cab back post | 2 | cab/side sheet bottom angle#0, cab/side sheet rivet#18, cab/side sheet rivet#130 |  |
| cab_made.posts | cab/cab window post, back | 2 | cab/cab side sheet, upper#1 |  |
| cab_made.posts | cab/cab window post, front | 2 | cab/side sheet bottom angle#0, cab/side sheet rivet#31, cab/side sheet rivet#143 |  |
| cab_made.posts | cab/cab front post | 2 | cab/side sheet bottom angle#0, cab/side sheet rivet#35, cab/side sheet rivet#147 |  |
| cab_made.posts | cab/cab corner post | 2 | cab/side sheet bottom angle#0, cab/side sheet rivet#38, cab/side sheet rivet#150 |  |
| cab_made.posts | cab/window sill rail | 2 | cab/side top angle#0, cab/side sheet rivet#131, cab/side sheet rivet#132, cab/side sheet rivet#133 |  |
| cab_made.posts | cab/window head rail | 2 | cab/cab side sheet, upper#1, cab/side sheet packing strip#1 |  |
| cab_made.posts | cab/floor rail | 2 | cab/cab side sheet, lower#1 |  |
| cab_made.posts | cab/wainscot board over the window | 34 | cab/window sill rail#0, cab/window head rail#0, cab/wainscot board under the window#0 |  |
| cab_made.posts | cab/lining rail | 12 | cab/cab side sheet, lower#0 |  |
| cab_made.posts | cab/lining rail | 8 | cab/cab side sheet, upper#0 |  |
| cab_made.posts | cab/lining rail | 4 | cab/cab side sheet, upper#0, cab/side sheet packing strip#0 |  |
| cab_made.posts | cab/roof carline, tee iron | 2 | cab/carline foot#2, cab/carline foot#3 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/back sheet arch rivet#0, cab/back sheet arch rivet#1, cab/back sheet arch rivet#2, cab/back sheet arch rivet#3 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, crown, no. 2 from the back#0, cab/rain gutter#0 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, crown, no. 3 from the back#0, cab/rain gutter#0 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, crown, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0, cab/roof sheet, crown, no. 4 from the back#0 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/roof sheet, right, no. 3 from the back#0, cab/roof sheet, crown, no. 3 from the back#0, cab/roof sheet, right, no. 4 from the back#0, cab/roof sheet, crown, no. 4 from the back#0 |  |
| cab_made.posts | cab/roof carline, tee iron | 2 | cab/carline foot#15, cab/carline foot plate#9, cab/wall plate#1 |  |
| cab_made.posts | cab/roof carline, tee iron | 1 | cab/roof sheet, right, no. 4 from the back#0, cab/roof sheet, left, no. 4 from the back#0, cab/roof sheet, crown, no. 4 from the back#0, cab/rain gutter#0 |  |
| cab_made.posts | cab/lining screw | 35 | cab/carline foot#0 |  |
| cab_made.posts | cab/lining screw | 2 | cab/roof sheet, right, no. 2 from the back#0, cab/roof lining board#0 |  |
| cab_made.posts | cab/lining screw | 13 | cab/back sheet lower angle#0 |  |
| cab_made.posts | cab/lining screw | 2 | cab/back sheet lower angle#0, cab/back sheet angle rivet#2, cab/back sheet arch rivet#2 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof lining board#16, cab/roof carline, tee iron#3 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof sheet, right, no. 2 from the back#0, cab/roof lining board#19, cab/roof carline, tee iron#3 |  |
| cab_made.posts | cab/lining screw | 3 | cab/back window glass#0, cab/back window frame#0 |  |
| cab_made.posts | cab/lining screw | 5 | cab/back sheet lower angle#0, cab/back sheet angle rivet#6 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof sheet, crown, no. 2 from the back#0, cab/roof lining board#24, cab/roof carline, tee iron#3 |  |
| cab_made.posts | cab/lining screw | 4 | cab/back sheet lower angle#0, cab/back sheet arch rivet#9 |  |
| cab_made.posts | cab/lining screw | 4 | cab/back sheet angle rivet#9 |  |
| cab_made.posts | cab/lining screw | 2 | cab/back sheet angle rivet#10, cab/back sheet arch rivet#11 |  |
| cab_made.posts | cab/lining screw | 3 | cab/back sheet arch rivet#14 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof sheet, crown, no. 2 from the back#0, cab/roof lining board, back#8, cab/roof carline, tee iron#3 |  |
| cab_made.posts | cab/lining screw | 1 | cab/back window glass#1, cab/back window frame#1, cab/back sheet angle rivet#21, cab/back sheet arch rivet#27 |  |
| cab_made.posts | cab/lining screw | 2 | cab/roof sheet, left, no. 2 from the back#0, cab/roof lining board#49 |  |
| cab_made.posts | cab/lining screw | 2 | cab/roof sheet, right, no. 3 from the back#0, cab/roof lining board#0 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof sheet, left, no. 3 from the back#0, cab/roof lining board#49 |  |
| cab_made.posts | cab/lining screw | 1 | cab/roof sheet, left, no. 3 from the back#0, cab/roof sheet, left, no. 4 from the back#0, cab/roof lining board#49 |  |
| cab_made.posts | cab/lining screw | 2 | cab/roof sheet, right, no. 4 from the back#0, cab/roof lining board#0 |  |
| cab_made.posts | cab/lining screw | 2 | cab/roof sheet, left, no. 4 from the back#0, cab/roof lining board#49 |  |
| cab_made.posts | cab/lining screw | 64 | cab/boiler opening angle ring#0 |  |
| cab_made.posts | cab/carline foot rivet | 40 | cab/carline foot#2, cab/roof carline, tee iron#1 |  |
| cab_made.posts | cab/carline foot rivet | 2 | cab/carline foot#10, cab/carline foot#12, cab/carline foot#14, cab/carline foot#16 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/carline foot plate#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/carline foot plate#0, cab/wainscot base board#0 |  |
| cab_made.posts | cab/carline foot bolt | 1 | cab/side top angle#1, cab/cab side sheet, upper#1, cab/side top packing strip#1, cab/roof sheet, left, no. 2 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 8 | cab/side top angle#1, cab/cab side sheet, upper#1, cab/side top packing strip#1, cab/side sheet rivet#194 |  |
| cab_made.posts | cab/carline foot bolt | 1 | cab/side top angle#0, cab/cab side sheet, upper#0, cab/side top packing strip#0, cab/roof sheet, right, no. 2 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/side top angle#1, cab/cab side sheet, upper#1, cab/side top packing strip#1, cab/roof sheet, left, no. 3 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/side top angle#0, cab/cab side sheet, upper#0, cab/side top packing strip#0, cab/roof sheet, right, no. 3 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/side top angle#1, cab/cab side sheet, upper#1, cab/side top packing strip#1, cab/roof sheet, left, no. 4 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/side top angle#0, cab/cab side sheet, upper#0, cab/side top packing strip#0, cab/roof sheet, right, no. 4 from the back#0 |  |
| cab_made.posts | cab/carline foot bolt | 2 | cab/carline foot plate#10, cab/wainscot board ahead of the window#18 |  |
| cab_made.sash_1 | cab/window pane | 1 | cab/sash stile#0, cab/sash stile#2, cab/sash rail#2 |  |
| cab_made.sash_2 | cab/window pane | 1 | cab/sash stile#4, cab/sash stile#5, cab/sash rail#5 |  |
| cab_made.sash_3 | cab/window pane | 1 | cab/sash stile#6, cab/sash stile#7, cab/sash rail#7 |  |
| cab_made.sash_4 | cab/window pane | 1 | cab/sash stile#1, cab/sash stile#3, cab/sash rail#3 |  |
| cab_made.windows | bench:sash 4 | 1 | cab/cab side sheet, upper#1 |  |
| cab_made.windows | bench:sash 3 | 1 | cab/cab side sheet, upper#0 |  |
| cab_made.windows | bench:sash 2 | 1 | cab/cab side sheet, upper#0 |  |
| cab_made.windows | bench:sash 1 | 1 | cab/cab side sheet, upper#0 |  |
| cab_made.windows | cab/window sill, outside | 2 | cab/window frame stile#0, cab/window frame stile#1, cab/window frame mullion#0 |  |
| cab_made.windows | cab/sash track, lower | 2 | cab/side top angle#0, cab/side sheet rivet#174, cab/side sheet rivet#175, cab/side sheet rivet#176 |  |
| cab_made.windows | cab/sash guide, upper | 2 | cab/side top angle#0, cab/side sheet rivet#174, cab/side sheet rivet#175, cab/side sheet rivet#176 |  |
| cab_made.windows | cab/sash finger lift | 1 | cab/side top angle#0, cab/roof sheet, right, no. 3 from the back#0, cab/roof lining board#2, cab/roof lining board#3 |  |
| cab_made.windows | cab/sash rubber stop | 4 | cab/cab side sheet, upper#1, cab/window frame stile#2 |  |
| cab_made.windows | cab/arm rest hinge | 1 | cab/side top angle#0, cab/roof sheet, right, no. 2 from the back#0, cab/roof sheet, right, no. 3 from the back#0, cab/rain gutter#0 |  |
| cab_made.windows | cab/arm rest hinge | 1 | cab/side top angle#0, cab/roof sheet, right, no. 3 from the back#0, cab/roof lining board#1, cab/roof lining board#2 |  |
| cab_made.windows | cab/arm rest hinge | 1 | cab/side top angle#1, cab/roof sheet, left, no. 2 from the back#0, cab/roof sheet, left, no. 3 from the back#0, cab/rain gutter#1 |  |
| cab_made.windows | cab/arm rest hinge | 1 | cab/side top angle#1, cab/roof sheet, left, no. 3 from the back#0, cab/roof lining board#47, cab/roof lining board#48 |  |
| cab_made.windows | cab/wind wing hinge | 2 | cab/window sill, outside#0, cab/wind wing frame#0 |  |
| cab_made.windows | cab/wind wing hinge | 2 | cab/wind wing frame#0, cab/wind wing glass#0 |  |
| cab_made.windows | cab/front window frame | 1 | cab/cab side sheet, upper#1, cab/front corner packing strip#1, cab/front corner angle#1 |  |
| cab_made.windows | cab/front window sash | 1 | cab/side top angle#0, cab/front cab sheet, upper right#0, cab/front sheet arch angle#0, cab/front sheet seam rivet#1 |  |
| cab_made.windows | cab/front window hinge | 1 | cab/wainscot board ahead of the window#18, cab/front window frame#0 |  |
| cab_made.windows | cab/front window hinge | 1 | cab/wainscot board ahead of the window#18, cab/front window frame#0, cab/front window hinge#0 |  |
| cab_made.windows | cab/front door frame | 1 | cab/cab side sheet, lower#1, cab/cab side sheet, upper#1, cab/front corner packing strip#1 |  |
| cab_made.windows | cab/front door kick plate | 1 | cab/front door frame#0 |  |
| cab_made.windows | cab/front door hinge | 3 | cab/side top angle#1, cab/roof sheet, left, no. 4 from the back#0, cab/roof lining board#46, cab/roof lining board#47 |  |
| cab_made.windows | cab/window frame screw | 8 | cab/wind wing frame#0, cab/wind wing glass#0 |  |
| cab_made.windows | cab/sash guide screw | 22 | cab/side sheet bottom angle#0, cab/window sill rail#0, cab/floor rail#0, cab/lining rail#0 |  |
| cab_made.windows | cab/catch screw | 2 | cab/cab side sheet, upper#1, cab/sash stile#1, cab/sash stile#7, cab/window frame mullion#1 |  |
| cab_made.windows | cab/catch screw | 2 | cab/sash stile#1, cab/window pane#1, cab/sash stile#7, cab/window pane#3 | 1 |
| cab_made.windows | cab/arm rest tack | 11 | cab/arm rest pad, stuffed leather#1 |  |
| cab_made.windows | cab/arm rest tack | 2 | cab/window frame stile#0 |  |
| cab_made.windows | cab/arm rest tack | 2 | cab/back corner post, angle iron#0, cab/back corner packing strip#0, cab/cab side back edge half-round#0, cab/side sheet rivet#78 |  |
| cab_made.windows | cab/arm rest tack | 2 | cab/back corner post, angle iron#0, cab/cab back post#0, cab/cab window post, back#0 |  |
| cab_made.windows | cab/arm rest tack | 2 | cab/window frame stile#1, cab/window frame mullion#0 |  |
| cab_made.windows | cab/arm rest tack | 1 | cab/front corner packing strip#0, cab/front corner angle#0, cab/front cab sheet, lower right#0, cab/side sheet rivet#89 |  |
| cab_made.windows | cab/arm rest tack | 1 | cab/front corner angle#0, cab/front cab sheet, lower right#0, cab/front corner rivet#32, cab/cab window post, front#0 |  |
| cab_made.windows | cab/arm rest tack | 11 | cab/arm rest pad, stuffed leather#1, cab/arm rest tack#32 |  |
| cab_made.windows | cab/arm rest tack | 1 | cab/front corner packing strip#1, cab/front corner angle#1, cab/front cab sheet, lower left#0, cab/side sheet rivet#115 |  |
| cab_made.windows | cab/arm rest tack | 1 | cab/front corner angle#1, cab/front cab sheet, lower left#0, cab/front corner rivet#10, cab/cab window post, front#1 |  |
| cab_made.windows | cab/arm rest bracket bolt | 4 | cab/arm rest bracket#0 |  |
| cab_made.windows | cab/front door hinge screw | 2 | cab/back corner post, angle iron#1, cab/cab back post#1, cab/cab window post, front#1, cab/cab front post#1 |  |
| cab_made.windows | cab/front door hinge screw | 1 | cab/sash catch lever#1 |  |
| cab_made.windows | cab/front door hinge screw | 3 | cab/back corner post, angle iron#1, cab/cab back post#1, cab/cab window post, back#1, cab/cab window post, front#1 |  |
| cab_made.windows | cab/front door hinge screw | 1 | cab/back corner post, angle iron#1, cab/back top corner bracket#1, cab/cab back post#1, cab/cab window post, back#1 |  |
| cab_made.fittings | cab/grab iron socket | 4 | cab/cab side sheet, upper#0, cab/cab back post#0 |  |
| cab_made.fittings | cab/clothes hook | 1 | cab/cab side sheet, upper#1, cab/cab corner post#1, cab/wainscot board ahead of the window#14 |  |
| cab_made.fittings | cab/flag tube strap | 1 | cab/flag tube strap#0 |  |
| cab_made.fittings | cab/fire iron hook rivet | 1 | cab/roof carline, tee iron#0 |  |
| cab_made.fittings | cab/fire iron hook rivet | 2 | cab/roof carline, tee iron#4, cab/fire iron hook#1 |  |
| cab_made.fittings | cab/lamp bracket screw | 3 | cab/wainscot board ahead of the window#3, cab/wainscot base board#0 |  |
| cab_made.fittings | cab/lamp bracket screw | 4 | cab/cab side sheet, upper#1, cab/wainscot board ahead of the window#16, cab/wainscot board ahead of the window#17 |  |
| cab_made.fittings | cab/lamp bracket screw | 1 | cab/cab side sheet, upper#0, cab/wainscot board ahead of the window#3, cab/lining rail#12 |  |
| paint_colour.cab | cab/class plate | 1 | cab/side top angle#0, cab/roof sheet, right, no. 4 from the back#0, cab/roof lining board#2, cab/wall plate#0 |  |
| paint_colour.cab | cab/class plate | 1 | cab/side top angle#1, cab/roof sheet, left, no. 4 from the back#0, cab/roof lining board#47, cab/carline foot#15 |  |
| paint_colour.cab | cab/plate screw | 4 | cab/cab side sheet, upper#1, cab/wainscot board ahead of the window#12 |  |
| paint_colour.cab | cab/plate screw | 2 | cab/cab side sheet, upper#1, cab/cab corner post#1, cab/wainscot board ahead of the window#19 |  |
| paint_colour.cab | cab/plate screw | 2 | cab/cab side sheet, upper#0, cab/wainscot board ahead of the window#4, cab/lining rail#16 |  |
| er_cab.cushions_right | cab/cushion button | 12 | cab/seat cushion, hair stuffed#1 |  |
| er_cab.cushions_left | cab/cushion button | 12 | cab/seat cushion, hair stuffed#0 |  |
| steam_up.lanterns_1 | cab/lantern bail | 1 | cab/lantern top#0 |  |
| steam_up.lanterns_2 | cab/lantern bail | 1 | cab/lantern top#1 |  |
| pistons.right_head | cylinders/piston nut lock pin cotter | 1 | cylinders/piston nut#0 |  |
| pistons.left_head | cylinders/piston nut lock pin cotter | 1 | cylinders/piston nut#1 |  |
| cock_air.piston | cylinders/cock air cylinder bolt nut | 2 | cylinders/cock air cylinder#0 |  |
| fg_cylinders.cock_air_1 | cylinders/cock air cylinder tap bolt | 2 | cylinders/cock air cylinder#0 |  |
| firebox.sides | firebox/left inner side sheet | 1 | firebox/mud ring#0, firebox/back tube sheet#0 |  |
| firebox.sides | firebox/right inner side sheet | 1 | firebox/mud ring#0, firebox/back tube sheet#0, firebox/door sheet#0 |  |
| firebox.box_rivets | firebox/crown seam rivet | 44 | firebox/right inner side sheet#0, firebox/crown sheet#0 |  |
| firebox.box_rivets | firebox/crown seam rivet | 29 | firebox/left inner side sheet#0, firebox/crown sheet#0 |  |
| firebox.box_rivets | firebox/door sheet flange rivet | 6 | firebox/left inner side sheet#0 |  |
| firebox.box_rivets | firebox/door sheet flange rivet | 3 | firebox/right inner side sheet#0 |  |
| firebox.in | bench:firebox box | 1 | firebox/left side sheet#0, firebox/right side sheet#0, firebox/side seam inside strap#0, firebox/side seam inside strap#1 |  |
| bm_fit.throttle_rod_pin | boiler/throttle rod pin cotter | 1 | boiler/bell crank#0, boiler/throttle rod jaw#0, boiler/throttle rod pin#0 |  |
| firebox.back_head | bench:back head | 1 | firebox/left side sheet#0, firebox/right side sheet#0, firebox/roof sheet#0, firebox/side seam inside strap#0 |  |
| firebox.back_rivets | firebox/back head flange rivet | 16 | firebox/left side sheet#0 |  |
| firebox.back_rivets | firebox/back head flange rivet | 8 | firebox/right side sheet#0 |  |
| firebox.back_rivets | firebox/mud ring rivet | 2 | firebox/door sheet#0 | 2 |
| firebox.back_rivets | firebox/mud ring rivet | 18 | firebox/inner throat sheet#0 | 18 |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 1 | boiler/second course sheet#0, boiler/throttle box#0, firebox/long stay gusset pin#0 |  |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 3 | boiler/second course sheet#0, firebox/long stay gusset pin#1 |  |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 1 | boiler/dome course, upper sheet#0, boiler/roof gusset angle#5, firebox/long stay gusset pin#2 |  |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 1 | boiler/second course sheet#0, boiler/girth seam rivet, second to third course#20, firebox/long stay gusset pin#3 |  |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 3 | firebox/throat sheet#0, firebox/long stay gusset pin#5 |  |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 1 | boiler/dome course, upper sheet#0, firebox/long stay gusset pin#6 |  |
| firebox.braces_back_pins | firebox/brace pin cotter | 7 | firebox/back head sheet#0 |  |
| firebox.braces_back_pins | firebox/brace pin cotter | 2 | firebox/back head sheet#0, firebox/long stay pin#0 |  |
| firebox.braces_back_pins | firebox/brace pin cotter | 1 | firebox/door sheet#0, firebox/long stay pin#7 |  |
| firebox.braces_back_rivets | firebox/side brace palm rivet | 5 | firebox/left side sheet#0, firebox/side brace#0 |  |
| firebox.braces_back_rivets | firebox/side brace palm rivet | 4 | firebox/right side sheet#0, firebox/side brace#1 |  |
| stays.seats | firebox/expansion stay sleeve | 34 | firebox/roof sheet#0 |  |
| bm_fit.blow_off | boiler/blow-off cock nut | 12 | boiler/blow-off cock body#0 |  |
| bm_fit.blow_off | boiler/blow-off cock plug | 2 | boiler/blow-off cock body#0 |  |
| bm_fit.blow_off | boiler/blow-off cock gland | 2 | boiler/blow-off cock plug#0 |  |
| bm_fit.blow_off | boiler/blow-off cock gland stud | 8 | boiler/blow-off cock body#0 |  |
| bm_fit.blow_off | boiler/blow-off cock gland nut | 8 | boiler/blow-off cock body#0, boiler/blow-off cock gland#0 |  |
| bm_fit.blow_off | boiler/blow-off cock lever | 2 | boiler/blow-off cock plug#0 |  |
| stays.bolts | firebox/staybolt | 11 | firebox/throat sheet#0 | 11 |
| stays.bolts | firebox/staybolt, painted head | 1 | boiler/blow-off cock flange#1, boiler/blow-off cock body#1, boiler/blow-off cock nut#8, boiler/blow-off cock plug#1 | 1 |
| stays.bolts | firebox/staybolt, painted head | 2 | boiler/blow-off cock body#1, boiler/blow-off cock nut#13, boiler/blow-off cock gland#1, boiler/blow-off cock gland stud#4 |  |
| stays.bolts | firebox/staybolt, painted head | 1 | boiler/blow-off cock flange#0, boiler/blow-off cock body#0, boiler/blow-off cock plug#0 | 1 |
| stays.bolts | firebox/staybolt, painted head | 3 | firebox/combustion chamber sheet#0 | 3 |
| stays.bolts | firebox/staybolt, painted head | 11 | firebox/throat sheet#0 | 11 |
| stays.expansion | firebox/expansion crown stay | 4 | firebox/long stay#6 |  |
| stays.flex | firebox/flexible stay body | 1 | firebox/door sheet#0, firebox/left inner side sheet#0, firebox/door sheet flange rivet#29, firebox/flexible stay sleeve, painted#20 |  |
| stays.flex | firebox/flexible stay body | 1 | firebox/door sheet#0, firebox/right inner side sheet#0, firebox/door sheet flange rivet#44, firebox/flexible stay sleeve, painted#21 |  |
| stays.flex | firebox/flexible stay body | 4 | firebox/flexible stay sleeve, painted#54 |  |
| stays.flex | firebox/flexible stay body | 20 | firebox/flexible stay sleeve#90 |  |
| bm_fit.throttle_rigging | backhead/throttle lever quadrant | 1 | backhead/throttle stem#0 |  |
| bm_fit.throttle_rigging | backhead/quadrant pin washer | 1 | backhead/throttle lever quadrant#0, backhead/throttle lever#0, backhead/quadrant pin#0 |  |
| bm_fit.throttle_rigging | backhead/latch spring stop | 1 | backhead/latch spring rod#0 |  |
| bm_fit.throttle_rigging | backhead/throttle lever fulcrum | 1 | backhead/throttle stuffing box#0, backhead/throttle gland#0, backhead/throttle lever#0 |  |
| bm_fit.throttle_rigging | backhead/fulcrum link | 2 | backhead/throttle lever#0 |  |
| bm_fit.throttle_rigging | backhead/throttle stuffing box flange nut | 1 | backhead/throttle stuffing box#0, backhead/throttle gland#0, backhead/throttle lever#0 |  |
| bm_fit.throttle_rigging | backhead/throttle stuffing box flange nut | 1 | backhead/throttle stuffing box#0, backhead/throttle gland#0, backhead/throttle lever quadrant#0, backhead/throttle lever#0 |  |
| bm_fit.throttle_rigging | backhead/latch connection screw | 1 | backhead/throttle lever#0, backhead/latch connection#0 |  |
| bm_fit.throttle_rigging | backhead/latch connection screw | 1 | backhead/latch connection#0, backhead/latch handle#0 |  |
| bm_fit.throttle_rigging | backhead/latch bolt nut | 1 | firebox/door sheet#0, firebox/fire door ring#0, firebox/back head sheet#0, firebox/fire door ring rivet#3 |  |
| bm_fit.throttle_rigging | backhead/fulcrum stud nut | 1 | backhead/throttle lever fulcrum#0, backhead/fulcrum link#0, backhead/lever end pin#0 |  |
| bm_fit.throttle_rigging | backhead/fulcrum stud nut | 1 | backhead/fulcrum stud#2, backhead/fulcrum stud#3, backhead/throttle lever fulcrum#0 |  |
| bm_fit.throttle_rigging | backhead/quadrant pin cotter | 1 | backhead/quadrant pin#0 |  |
| bm_fit.fire_door | backhead/fire door frame | 1 | backhead/fire door leaf#0, backhead/fire door liner#0, backhead/liner distance piece#4, backhead/liner distance piece#5 |  |
| bm_fit.fire_door | backhead/door latch bar | 1 | backhead/latch guide#0, backhead/latch pivot bolt#0 |  |
| bm_fit.fire_door | backhead/fire door hood | 1 | backhead/fire door leaf#0, backhead/latch guide#0, backhead/liner bolt#1, backhead/latch guide rivet#0 |  |
| bm_fit.fire_door | backhead/fire door hood foot | 2 | backhead/fire door frame#0 |  |
| bm_fit.fire_door | backhead/shovel plate bracket | 2 | boiler/girth seam rivet, dome to second course#59, boiler/girth seam rivet, dome to second course#134, boiler/third course sheet#0 |  |
| bm_fit.fire_door | backhead/fire door frame screw | 1 | backhead/fire door leaf#0, backhead/fire door liner#0, backhead/fire door frame#0, backhead/hinge pin#0 |  |
| bm_fit.fire_door | backhead/hood screw | 1 | backhead/throttle lever fulcrum#0 |  |
| bm_fit.fire_door | backhead/shovel plate bracket nut | 4 | backhead/shovel plate#0, backhead/shovel plate lip#0, backhead/shovel plate bracket#0 |  |
| bm_fit.fire_door | backhead/hinge pin cotter | 1 | backhead/hinge pin#0, backhead/fire door hood#0 |  |
| bm_fit.water_glass | backhead/water gauge plug, lower | 1 | backhead/throttle lever#0, backhead/throttle latch#0, backhead/latch spring rod#0, backhead/latch connection#0 |  |
| bm_fit.water_glass | backhead/water gauge elbow, lower | 1 | backhead/throttle lever#0, backhead/latch connection#0, backhead/latch bolt#0, backhead/latch bolt nut#0 |  |
| bm_fit.water_glass | backhead/water gauge valve handle | 1 | backhead/water gauge valve stem#0, backhead/water gauge valve stem#1 |  |
| bm_fit.water_glass | backhead/water gauge plug, upper | 1 | firebox/back head sheet#0, firebox/back head liner sheet#0 |  |
| bm_fit.water_glass | backhead/water gauge elbow, upper | 1 | backhead/water gauge valve stem#1, backhead/water gauge plug, upper#0 |  |
| bm_fit.water_glass | backhead/water gauge drain cock body | 1 | backhead/water gauge elbow, lower#0, backhead/water gauge valve handle#0 |  |
| bm_fit.water_glass | backhead/water gauge drain cock handle | 1 | backhead/water gauge elbow, lower#0, backhead/water gauge valve bonnet#0, backhead/water gauge valve handle#0 |  |
| bm_fit.water_glass | backhead/water gauge drain nipple | 1 | backhead/water gauge elbow, lower#0, backhead/water gauge valve handle#0, backhead/water gauge drain cock body#0, backhead/water gauge drain cock handle#0 |  |
| bm_fit.water_glass | backhead/gauge cock funnel neck | 1 | backhead/throttle lever grip#0, backhead/latch handle#0, backhead/gauge cock drip funnel#0 |  |
| bm_fit.water_glass | backhead/water gauge ball joint nut | 1 | backhead/throttle lever#0, backhead/throttle latch#0, backhead/latch spring rod#0, backhead/latch bolt#0 |  |
| bm_fit.water_glass | backhead/water gauge ball joint nut | 1 | backhead/water gauge body#0 |  |
| bm_fit.turret | backhead/cab turret main stop valve bonnet | 1 | backhead/steam turret#0 |  |
| bm_fit.turret | backhead/cab turret main stop valve packing | 1 | backhead/cab turret main stop valve bonnet#0 |  |
| bm_fit.turret | backhead/cab turret main stop packing gland | 1 | backhead/cab turret main stop valve bonnet#0 |  |
| bm_fit.turret | backhead/cab turret main stop valve seat ring | 1 | backhead/steam turret#0 |  |
| bm_fit.turret | backhead/cab turret main stop handwheel | 1 | backhead/cab turret main stop valve stem#0 |  |
| bm_fit.turret | backhead/turret pad | 1 | backhead/turret stud#0, backhead/turret stud#1, backhead/turret stud#2, backhead/turret stud#3 |  |
| bm_fit.turret | backhead/turret joint ring | 1 | backhead/steam turret#0, backhead/cab turret main stop valve stem#0, backhead/cab turret main stop valve disc#0 |  |
| bm_fit.turret | backhead/turret steam pipe | 1 | firebox/crown sheet#0, boiler/throttle rod#0 |  |
| bm_fit.turret | backhead/pump branch nipple | 1 | backhead/steam turret#0, backhead/cab turret main stop valve seat ring#0 |  |
| bm_fit.turret | backhead/injector steam valve disc | 2 | backhead/cab turret head#0, backhead/injector steam valve stem#0 |  |
| bm_fit.turret | backhead/injector steam valve seat ring | 2 | backhead/cab turret head#0 |  |
| bm_fit.turret | backhead/cab turret pedestal | 1 | backhead/cab turret head#0 |  |
| bm_fit.turret | backhead/steam heat valve nipple | 1 | backhead/steam heat reducing valve body#0, backhead/steam heat valve body#0 |  |
| bm_fit.turret | backhead/cab turret main stop packing nut | 1 | backhead/cab turret main stop valve bonnet#0, backhead/cab turret main stop packing gland#0, backhead/cab turret main stop valve stem#0 |  |
| bm_fit.turret | backhead/cab turret main stop handwheel nut | 1 | backhead/cab turret main stop valve stem#0, backhead/cab turret main stop handwheel#0 | 1 |
| bm_fit.turret | backhead/turret nut | 4 | backhead/turret stud#0 |  |
| bm_fit.turret | backhead/turret nut | 4 | backhead/steam turret#0 |  |
| bm_fit.turret | backhead/air pump steam packing nut | 1 | backhead/air pump steam handwheel#0 |  |
| bm_fit.turret | backhead/injector steam packing nut | 2 | backhead/injector steam handwheel#0 |  |
| bm_fit.turret | backhead/turret pedestal nut | 4 | backhead/turret pedestal stud#0 |  |
| bm_fit.turret | backhead/turret supply flange bolt | 4 | backhead/cab turret head#0, backhead/turret supply flange#0 |  |
| bm_fit.turret | backhead/turret supply flange bolt | 1 | backhead/cab turret head#0, backhead/turret supply flange#0, backhead/turret supply flange bolt#2 |  |
| bm_fit.turret | backhead/turret supply flange bolt | 1 | backhead/cab turret head#0, backhead/injector steam handwheel#0, backhead/turret supply flange#0 |  |
| bm_fit.turret | backhead/turret supply flange bolt nut | 1 | backhead/cab turret head#0, backhead/turret supply flange bolt#0 |  |
| bm_fit.turret | backhead/turret supply flange bolt nut | 2 | backhead/cab turret head#0 |  |
| bm_fit.turret | backhead/turret supply flange bolt nut | 1 | backhead/turret supply flange bolt#2 |  |
| bm_fit.turret | backhead/turret supply flange bolt nut | 1 | backhead/cab turret head#0, backhead/injector steam valve bonnet#1, backhead/injector steam handwheel#1 |  |
| bm_fit.turret | backhead/turret supply flange bolt nut | 1 | backhead/cab turret head#0, backhead/injector steam handwheel#0 |  |
| bm_fit.turret | backhead/blower steam packing nut | 1 | backhead/blower steam handwheel#0 |  |

1913 more rows in proof.json.

## Touches nothing when it arrives

| step | body | how many |
|---|---|---|
| bm_fit.throttle_stem | backhead/gland stud | 1 |
| bm_fit.throttle_stem | backhead/throttle stuffing box | 1 |
| bm_fit.door_leaf | backhead/fire door liner | 1 |
| bm_fit.reducing_valve | backhead/reducing valve T handle | 1 |
| bm_fit.injector_right | backhead/injector dome stud | 5 |
| bm_fit.injector_right | backhead/injector combining nozzle, second part | 1 |
| bm_fit.injector_right | backhead/injector line check valve | 1 |
| bm_fit.injector_right | backhead/injector steam spindle | 1 |
| bm_fit.injector_right | backhead/injector water valve plug | 1 |
| bm_fit.injector_right | backhead/injector starting lever link | 2 |
| bm_fit.injector_right | backhead/injector overflow valve | 1 |
| bm_fit.injector_right | backhead/injector overflow cam | 1 |
| bm_fit.injector_left | backhead/injector dome stud | 5 |
| bm_fit.injector_left | backhead/injector combining nozzle, second part | 1 |
| bm_fit.injector_left | backhead/injector line check valve | 1 |
| bm_fit.injector_left | backhead/injector steam spindle | 1 |
| bm_fit.injector_left | backhead/injector water valve plug | 1 |
| bm_fit.injector_left | backhead/injector starting lever link | 2 |
| bm_fit.injector_left | backhead/injector overflow valve | 1 |
| bm_fit.injector_left | backhead/injector overflow cam | 1 |
| rv_gear.bearings | backhead/top slide stud | 4 |
| rv_gear.bearings | backhead/reverse gear bottom slide | 1 |
| er_mount.steam_gauge | backhead/steam gauge needle | 1 |
| er_mount.air_gauge | backhead/air gauge needle | 1 |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge needle | 1 |
| er_mount.steam_heat_gauge | backhead/steam heat gauge needle | 1 |
| er_mount.gauge_lamp | backhead/lamp chimney cap | 1 |
| er_mount.lubricator_bench | backhead/lubricator steam valve body | 1 |
| er_mount.lubricator_bench | backhead/lubricator steam valve disc | 1 |
| er_mount.lubricator_bench | backhead/lubricator water feed valve body | 1 |
| er_mount.lubricator_bench | backhead/lubricator water feed valve disc | 1 |
| er_mount.lubricator_bench | backhead/lubricator level glass | 1 |
| er_mount.engineers_valve | backhead/engineer's brake valve pipe bracket | 1 |
| er_mount.engineers_valve | backhead/engineer's brake valve rotary valve | 1 |
| er_mount.independent_valve | backhead/independent brake valve pipe bracket | 1 |
| er_mount.independent_valve | backhead/independent brake valve rotary valve | 1 |
| er_mount.supply_valve | backhead/brake reducing valve body | 1 |
| cab_made.roof | cab/roof sheet, right, no. 1 from the back | 1 |
| cab_made.roof | cab/roof sheet, left, no. 1 from the back | 1 |
| cab_made.roof | cab/hatch cover | 1 |
| cab_made.roof | cab/hatch roller | 6 |
| cab_made.roof | cab/hatch rope pull | 1 |
| cab_made.posts | cab/carline foot | 16 |
| cab_made.posts | cab/wainscot base board | 2 |
| cab_made.sash_1 | cab/sash stile | 1 |
| cab_made.sash_2 | cab/sash stile | 1 |
| cab_made.sash_3 | cab/sash stile | 1 |
| cab_made.sash_4 | cab/sash stile | 1 |
| cab_made.windows | bench:sash 4 | 1 |
| cab_made.windows | bench:sash 3 | 1 |
| cab_made.windows | bench:sash 2 | 1 |
| cab_made.windows | bench:sash 1 | 1 |
| cab_made.windows | cab/arm rest board | 2 |
| cab_made.windows | cab/arm rest hinge | 4 |
| cab_made.windows | cab/wind wing frame | 2 |
| cab_made.windows | cab/front window sash | 1 |
| cab_made.windows | cab/front window latch | 1 |
| cab_made.windows | cab/front door | 1 |
| cab_made.fittings | cab/inside grab iron | 2 |
| cab_made.fittings | cab/oil can shelf | 1 |
| cab_made.fittings | cab/flag tube | 1 |
| cab_made.fittings | cab/bell cord splice | 1 |
| steam_up.shovel | cab/shovel shaft | 1 |
| er_shoes.wedge_front_right | drivers/wedge bolt | 1 |
| er_shoes.wedge_front_left | drivers/wedge bolt | 1 |
| er_shoes.wedge_main_right | drivers/wedge bolt | 1 |
| er_shoes.wedge_main_left | drivers/wedge bolt | 1 |
| er_shoes.wedge_rear_right | drivers/wedge bolt | 1 |
| er_shoes.wedge_rear_left | drivers/wedge bolt | 1 |
| bm_fit.blow_off | boiler/blow-off cock nut | 2 |
| bm_fit.fire_door | bench:fire door leaf | 1 |
| bm_fit.fire_door | backhead/fire door hood | 1 |
| bm_fit.fire_door | backhead/shovel plate | 1 |
| bm_fit.water_glass | bench:water gauge | 1 |
| bm_fit.water_glass | backhead/water gauge valve bonnet | 1 |
| bm_fit.water_glass | backhead/gauge cock stem | 3 |
| bm_fit.water_glass | backhead/gauge cock drip funnel | 1 |
| bm_fit.turret | bench:steam heat reducing valve | 1 |
| bm_fit.turret | backhead/turret stud | 8 |
| bm_fit.turret | backhead/turret pedestal stud | 4 |
| bm_fit.turret | backhead/air pump steam valve disc | 1 |
| bm_fit.turret | backhead/air pump steam valve bonnet | 1 |
| bm_fit.turret | backhead/cab turret head | 1 |
| bm_fit.turret | backhead/injector steam valve bonnet | 2 |
| bm_fit.turret | backhead/blower steam valve disc | 1 |
| bm_fit.turret | backhead/blower steam valve bonnet | 1 |
| bm_fit.turret | backhead/steam heat valve body | 1 |
| bm_fit.turret | backhead/steam heat valve disc | 1 |
| bm_fit.turret | backhead/steam heat valve bonnet | 1 |
| bm_fit.injectors | bench:right injector | 1 |
| bm_fit.injectors | backhead/feed check valve cap stud | 12 |
| bm_fit.injectors | backhead/feed check valve disc | 2 |
| bm_fit.feed_front | boiler/feed pipe coupling | 2 |
| pilot_parts.draft_spring_1 | frontend/draft spring, inner coil | 1 |
| pilot_parts.draft_spring_1 | frontend/draft spring spool | 1 |
| pilot_parts.draft_spring_2 | frontend/draft spring, inner coil | 1 |
| pilot_parts.draft_spring_2 | frontend/draft spring spool | 1 |
| pilot_parts.draft_spring_3 | frontend/draft spring, inner coil | 1 |
| pilot_parts.draft_spring_3 | frontend/draft spring spool | 1 |
| pilot_parts.draft_spring_4 | frontend/draft spring, inner coil | 1 |
| pilot_parts.draft_spring_4 | frontend/draft spring spool | 1 |
| pilot_parts.coupler | bench:coupler lock | 1 |
| pilot_parts.knuckle | frontend/coupler knuckle | 1 |
| pilot_parts.pilot | frontend/pilot bottom rail | 1 |
| mountings.bell | mountings/bell tongue | 1 |
| mountings.stop | mountings/stop spring cap | 1 |
| mountings.stop | mountings/stop spring | 1 |
| mountings.whistle | mountings/whistle stem | 1 |
| mountings.blow_off_lever | mountings/blow-off hand lever | 1 |
| steam_test.valves | boiler/safety valve spring | 2 |
| lag.outer | boiler/outer lagging block | 10 |
| lag.outer | boiler/firebox side lagging block | 58 |
| lag.outer | boiler/firebox roof lagging block | 6 |
| lag.posts | boiler/hand rail post socket | 4 |
| lag.posts | boiler/step bracket foot | 12 |
| lag.posts | boiler/jacket foot angle | 3 |
| lag.posts | boiler/jacket foot angle stud | 20 |
| lag.jacket | boiler/hip casing | 1 |
| lag.bands | boiler/band draw bolt anchor | 6 |
| lag.dome | boiler/dome lagging stave | 16 |
| lag.dome | boiler/dome lagging crown segment | 8 |
| lag.dome | boiler/dome casing top | 1 |
| smokebox.drain | smokebox/cleaning hole handle rivet | 6 |
| superheat.pipe_studs | smokebox/steam pipe header stud | 16 |
| superheat.diaphragm | smokebox/diaphragm foot angle | 1 |
| superheat.damper | smokebox/damper box foot angle | 2 |
| superheat.damper | smokebox/damper box corner angle | 2 |
| superheat.damper | smokebox/superheater damper flap | 1 |
| superheat.damper_cylinder | smokebox/damper cylinder bottom cover | 1 |
| front.door | smokebox/door hinge strap | 2 |
| tender_build.tank_top | tender/coping angle inside, back | 1 |
| tender_build.fittings | tender/manhole lid, side | 1 |
| tender_build.fittings | tender/manhole lid, side, thrown open | 1 |
| tender_build.fittings | tender/lid hinge lug | 12 |
| tender_build.fittings | tender/filling strainer, side | 2 |
| tender_build.fittings | tender/filling strainer, end | 2 |
| tender_build.fittings | tender/coal board slide | 2 |
| tender_build.fittings | tender/coal board slide, inner | 2 |
| tender_build.fittings | tender/tank valve plate | 2 |
| tender_build.fittings | tender/drip cup | 1 |
| tender_build.fittings | tender/tool box body | 2 |
| tender_build.fittings | tender/padlock | 2 |
| tender_build.irons | tender/corner grab iron, back | 2 |
| tender_build.irons | tender/corner grab iron, front | 2 |
| tender_build.irons | tender/step grab iron, side | 2 |
| tender_build.irons | tender/back grab iron | 1 |
| tender_build.irons | tender/tank step tread | 2 |
| tender_build.irons | tender/hose hook | 1 |
| small_wheels.trk1_right | bench:engine truck front wheels, right | 1 |
| small_wheels.trk1_left | bench:engine truck front wheels, left | 1 |
| small_wheels.trk2_right | bench:engine truck back wheels, right | 1 |
| small_wheels.trk2_left | bench:engine truck back wheels, left | 1 |
| trucks.tt_covers_right | trucks/cover stud stud | 6 |
| trucks.tt_covers_right | bench:cover of the trailing box, right | 1 |
| trucks.tt_covers | trucks/cover stud stud | 6 |
| trucks.tt_covers | bench:cover of the trailing box, left | 1 |
| fg_motion.spring_jaw_1 | valvegear/spring rod jaw | 1 |
| er_pipe.steam_heat | brakes/steam heat lagging | 1 |
| er_pipe.steam_heat | brakes/steam heat union spud | 1 |
| er_mount.damper_gear | firebox/ash pan door link, front | 2 |
| er_mount.damper_gear | firebox/ash pan door link, back | 2 |
| er_mount.damper_gear | firebox/ash pan door link, long | 2 |
| er_mount.grate | firebox/fixed grate with the fingers of place 9 | 2 |
| er_mount.grate | firebox/rocking grate bar | 22 |
| er_mount.grate | firebox/rocking grate bar, first of a section | 4 |
| er_mount.grate | firebox/rocking grate bar, front | 2 |
| er_mount.drop_grate | firebox/drop grate | 2 |
| er_mount.drop_grate | firebox/drop grate link | 2 |
| er_mount.shaker | firebox/grate connecting bar, back | 2 |
| er_mount.shaker | firebox/grate connecting bar, front | 2 |
| er_mount.arch | firebox/arch brick, middle | 2 |
| er_mount.arch | firebox/arch brick, side | 7 |
| er_cab.stand | cab/lower step tread | 2 |
| er_cab.stand | cab/upper step tread | 2 |
| er_cab.deck | cab/cover plate round a pipe, floor | 9 |
| er_cab.deck | cab/engine deck plate, steel | 1 |
| er_cab.deck | cab/apron plate | 1 |
| er_mount.gauges | bench:inspection form | 1 |
| er_mount.gauges | bench:steam heat gauge | 1 |
| er_mount.gauges | bench:brake cylinder gauge | 1 |
| er_mount.gauges | bench:air gauge | 1 |
| er_mount.gauges | bench:steam gauge | 1 |
| er_mount.gauges | backhead/gauge cock body | 1 |
| er_mount.gauges | backhead/badge plate | 1 |
| er_mount.gauges | backhead/warning plate | 1 |
| er_mount.gauges | backhead/gauge test valve body | 1 |
| er_mount.gauges | backhead/gauge test valve handle | 1 |
| er_mount.lubricator | bench:lubricator | 1 |
| er_mount.brake_valves | bench:signal valve | 1 |
| er_mount.brake_valves | bench:brake reducing valve | 1 |
| er_mount.brake_valves | bench:independent brake valve | 1 |
| er_mount.brake_valves | bench:engineer's brake valve | 1 |
| er_mount.brake_valves | backhead/independent brake valve stand stud | 2 |
| er_mount.brake_valves | backhead/sander valve handle | 1 |
| er_pipe.cab_clamps | backhead/pipe standard | 8 |
| er_pipe.cab_clamps | backhead/clamp bar | 4 |
| er_pipe.cab_pipes | backhead/double-heading cock body | 1 |
| er_pipe.cab_pipes | backhead/double-heading cock spring | 1 |
| er_pipe.cab_pipes | backhead/double-heading cock handle | 1 |
| er_pipe.cab_pipes | backhead/steam heat gauge pipe | 1 |
| er_mount.levers | backhead/whistle rod | 1 |
| er_mount.levers | backhead/front sheet whistle guide | 1 |
| er_mount.levers | backhead/whistle cord eye | 2 |
| er_mount.levers | backhead/cylinder cock lever quadrant | 1 |
| er_mount.levers | backhead/cylinder cock lever | 1 |
| steam_up.backhead_tools | backhead/tallow | 1 |
| er_cab.seats | bench:seat cushions left | 1 |
| er_cab.seats | bench:seat cushions right | 1 |
| er_cab.seats | cab/seat box side board | 12 |
| er_cab.seats | cab/seat back button | 18 |
| er_cab.seats | cab/drop seat board | 1 |
| er_cab.seats | cab/drop seat leg | 1 |
| er_cab.irons | cab/hand rail | 2 |
| er_cab.irons | cab/curtain roller | 1 |
| steam_up.cab_tools | bench:shovel | 1 |
| steam_up.cab_tools | cab/tool box tray | 1 |
| steam_up.cab_tools | cab/hammer head | 1 |
| steam_up.cab_tools | cab/cold chisel | 1 |
| steam_up.cab_tools | cab/packing hook | 1 |
| steam_up.cab_tools | cab/water bottle | 1 |
| steam_up.cab_tools | cab/flag staff | 2 |
| er_mount.cords | bench:whistle rod | 1 |
| er_rods.collars | drivers/collar screw locking wire | 4 |
| er_pipe.front_cocks_2 | brakes/hose clamp | 1 |
| er_pipe.front_cocks_4 | brakes/hose clamp | 1 |
| er_pipe.front_cocks_5 | brakes/hose clamp bolt | 1 |
| fg_rigging.deck | frontend/draft gear hatch lid | 1 |
| fg_rigging.deck | frontend/hatch lift ring | 1 |
| er_mount.front_steps | frontend/front step tread | 2 |
| er_mount.board_brackets | frontend/board wall angle | 8 |
| er_mount.board_brackets | frontend/running board bracket, barrel | 8 |
| er_mount.board_brackets | frontend/board bracket bolt | 24 |
| er_mount.board_fittings | frontend/toolbox | 1 |
| er_mount.board_fittings | frontend/toolbox lid | 1 |
| er_pipe.sand | mountings/sand pipe union nut | 8 |
| er_pipe.oil | mountings/oil pipe union nut | 8 |
| er_pipe.oil | mountings/oil pipe reducing union | 3 |
| er_pipe.oil | mountings/clip on the smokebox | 3 |
| er_pipe.pump | mountings/air pump exhaust pipe | 1 |
| er_pipe.air | mountings/air pipe union nut | 1 |
| er_pipe.water | mountings/overflow pipe strap, inner half | 2 |
| er_pipe.water | mountings/pipe U bolt | 2 |
| er_pipe.water | mountings/blow-off pipe | 1 |
| er_mount.steam_pipe_casing | smokebox/steam pipe lagging | 2 |
| er_mount.table | smokebox/table side angle | 2 |
| er_mount.stack | smokebox/stack extension (petticoat) | 1 |
| er_pipe.blower | smokebox/blower pipe outside union spud | 1 |
| er_pipe.stack_pipe | smokebox/damper pipe union spud | 1 |
| er_pipe.stack_pipe | smokebox/damper pipe union tail | 2 |
| er_mount.netting | smokebox/netting frame clip | 8 |
| er_mount.hand_rails | mountings/socket thumb screw | 2 |
| er_mount.hand_rails | mountings/safety chain link | 2 |
| er_wheel.chains | trucks/safety chain link | 4 |
| er_pipe.truck_hose | brakes/truck brake hose clamp | 2 |
| couple.tools | tender/shovelling door chain | 1 |
| couple.tools | tender/scoop grip | 1 |
| couple.tools | tender/sprinkling hose | 1 |
| er_rods.right_oil_box | valvegear/oil feed union spud | 4 |
| er_rods.right_oil_box | valvegear/oil feed union tail | 2 |
| er_valves.right_cocks | cylinders/cylinder cock lever | 2 |
| er_valves.left_cocks | cylinders/cylinder cock lever | 2 |
| er_rods.left_oil_box | valvegear/oil feed union spud | 4 |
| er_rods.left_oil_box | valvegear/oil feed union tail | 2 |
| er_rigging.casing_1 | valvegear/casing foot angle, inner | 1 |
| er_rigging.casing_2 | valvegear/casing foot angle, inner | 1 |
| er_rigging.casing_3 | valvegear/casing foot angle, inner | 2 |

## Hangs in the air while the order is played

| step | body | how many | what | held by | joined by |
|---|---|---|---|---|---|
| bm_fit.water_gauge | backhead/water in the glass | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_right | backhead/injector line check valve | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_right | backhead/injector water valve plug | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_right | backhead/injector overflow valve | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_left | backhead/injector line check valve | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_left | backhead/injector water valve plug | 1 | hangs | nothing | nothing, ever |
| bm_fit.injector_left | backhead/injector overflow valve | 1 | hangs | nothing | nothing, ever |
| er_mount.steam_gauge | backhead/steam gauge needle | 1 | hangs | nothing | nothing, ever |
| er_mount.steam_gauge | backhead/steam gauge needle boss | 1 | hangs | nothing | nothing, ever |
| er_mount.air_gauge | backhead/air gauge needle | 1 | hangs | nothing | nothing, ever |
| er_mount.air_gauge | backhead/air gauge second needle | 1 | hangs | nothing | nothing, ever |
| er_mount.air_gauge | backhead/air gauge needle boss | 1 | hangs | nothing | nothing, ever |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge needle | 1 | hangs | nothing | nothing, ever |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge second needle | 1 | hangs | nothing | nothing, ever |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge needle boss | 1 | hangs | nothing | nothing, ever |
| er_mount.steam_heat_gauge | backhead/steam heat gauge needle | 1 | hangs | nothing | nothing, ever |
| er_mount.steam_heat_gauge | backhead/steam heat gauge needle boss | 1 | hangs | nothing | nothing, ever |
| er_mount.gauge_lamp | backhead/lamp wick flame | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/oil drop | 3 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve body | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve seat ring | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve disc | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve bonnet | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve packing | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam packing gland | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam packing nut | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam valve stem | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam handwheel | 1 | hangs | nothing | nothing, ever |
| er_mount.lubricator_bench | backhead/lubricator steam handwheel nut | 1 | hangs | nothing | nothing, ever |
| steam_up.hand_lantern | backhead/lantern flame | 1 | hangs | nothing | nothing, ever |
| bm_fit.throttle_ring | boiler/standpipe joint ring | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.throttle | boiler/throttle box | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.throttle_bolts | boiler/standpipe joint tap bolt | 6 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.throttle_bolt_left | boiler/standpipe joint tap bolt | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.throttle_bolt_right | boiler/standpipe joint tap bolt | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.crank | boiler/throttle stem pin | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.crank | boiler/throttle stem pin cotter | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| cab_made.roof | cab/hatch cover | 1 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch cover stiffener, angle iron | 3 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch cover rivet | 36 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch roller | 6 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch roller pin | 6 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch handle | 2 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch handle screw | 8 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch rope pull | 1 | hangs | nothing | nothing, ever |
| cab_made.roof | cab/hatch pull ring | 1 | hangs | nothing | nothing, ever |
| cab_made.posts | cab/wainscot base board | 2 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/arm rest board | 2 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/arm rest pad, stuffed leather | 2 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/arm rest tack | 64 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/arm rest hinge | 4 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/arm rest bracket bolt | 4 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/front window sash | 1 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/front window glass | 1 | hangs | nothing | nothing, ever |
| cab_made.windows | cab/front window latch | 1 | hangs | nothing | nothing, ever |
| cab_made.fittings | cab/flag tube | 1 | hangs | nothing | nothing, ever |
| cab_made.fittings | cab/flag tube bottom | 1 | hangs | nothing | nothing, ever |
| cab_made.fittings | cab/flag tube strap | 2 | hangs | nothing | nothing, ever |
| cab_made.fittings | cab/bell cord splice | 1 | hangs | nothing | nothing, ever |
| steam_up.shovel | cab/shovel shaft | 1 | hangs | nothing | nothing, ever |
| steam_up.shovel | cab/shovel handle | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_front_right | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_front_right | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_front_left | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_front_left | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_main_right | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_main_right | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_main_left | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_main_left | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_rear_right | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_rear_right | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_rear_left | drivers/wedge bolt | 1 | hangs | nothing | nothing, ever |
| er_shoes.wedge_rear_left | drivers/wedge bolt upper nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.throttle_rod_pin | boiler/throttle rod pin | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.throttle_rod_pin | boiler/throttle rod pin cotter | 1 | hangs | nothing | bm_fit.dry_pipe_bolts |
| bm_fit.water_glass | backhead/water in the glass | 1 | hangs | nothing | nothing, ever |
| bm_fit.water_glass | backhead/gauge cock stem | 3 | hangs | nothing | nothing, ever |
| bm_fit.water_glass | backhead/gauge cock gland nut | 3 | hangs | nothing | nothing, ever |
| bm_fit.water_glass | backhead/gauge cock drip funnel | 1 | hangs | nothing | nothing, ever |
| bm_fit.water_glass | backhead/gauge cock funnel neck | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam valve disc | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam valve bonnet | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam valve packing | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam packing gland | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam packing nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam valve stem | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam handwheel | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/air pump steam handwheel nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/cab turret head | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam valve bonnet | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam valve packing | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam packing gland | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam packing nut | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam valve stem | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam valve disc | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam valve seat ring | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam handwheel nut | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/injector steam handwheel | 2 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret head end plug | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/cab turret pedestal | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret pedestal stud | 4 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret pedestal nut | 4 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret supply flange | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret supply flange bolt | 6 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/turret supply flange bolt nut | 6 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve body | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve seat ring | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve disc | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve bonnet | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve packing | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam packing gland | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam packing nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam valve stem | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam handwheel | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/blower steam handwheel nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat valve body | 1 | hangs | nothing | bm_fit.injectors |
| bm_fit.turret | backhead/steam heat valve seat ring | 1 | hangs | nothing | bm_fit.injectors |
| bm_fit.turret | backhead/steam heat valve disc | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat valve bonnet | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat valve packing | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat packing gland | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat packing nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat valve stem | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat handwheel | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat handwheel nut | 1 | hangs | nothing | nothing, ever |
| bm_fit.turret | backhead/steam heat valve nipple | 1 | hangs | nothing | bm_fit.injectors |
| bm_fit.turret | backhead/steam heat reducing valve body | 1 | hangs | nothing | bm_fit.injectors |
| bm_fit.injectors | backhead/injector line check valve | 2 | hangs | nothing | nothing, ever |
| bm_fit.injectors | backhead/injector water valve plug | 2 | hangs | nothing | nothing, ever |
| bm_fit.injectors | backhead/injector overflow valve | 2 | hangs | nothing | nothing, ever |
| bm_fit.injectors | backhead/feed check valve disc | 2 | hangs | nothing | nothing, ever |
| fg_frames.stand | frame/main frame | 1 | no end | trestles | fg_frames.tie2 |
| fg_frames.rear | frame/rear frame | 1 | no end | trestles | fg_frames.rear_bolts_drive |
| fg_frames.rear | frame/rear frame | 1 | no end | trestles | fg_frames.tie2 |
| fg_frames.rear_bolts_drive | frame/splice bolt, head sunk | 6 | hangs | nothing | fg_frames.tie2 |
| fg_frames.rear_bolts | frame/splice nut | 6 | hangs | nothing | fg_frames.tie2 |
| fg_frames.rear_bolts | frame/splice cotter | 6 | hangs | nothing | fg_frames.tie2 |
| fg_cylinders.cock_shaft | cylinders/cylinder cock shaft | 1 | no end | jacks | fg_cylinders.cock_shaft_bolts_1 |
| fg_cylinders.on | cylinders/cock return spring | 1 | no end | crane | nothing, ever |
| fg_cylinders.right_packing | cylinders/packing spring | 1 | no end | blocks | nothing, ever |
| fg_cylinders.right_relief_back | cylinders/relief valve spring | 1 | no end | blocks | nothing, ever |
| fg_cylinders.left_packing | cylinders/packing spring | 1 | no end | blocks | nothing, ever |
| fg_cylinders.left_relief_back | cylinders/relief valve spring | 1 | no end | blocks | nothing, ever |
| er_shoes.fit | drivers/wedge bolt | 6 | no end | jacks | er_wheel.binders |
| fg_rigging.saddle | frame/spring roller | 2 | no end | blocks | fg_rigging.fork |
| fg_rigging.saddle | frame/spring roller | 4 | no end | blocks | er_wheel.drivers |
| fg_rigging.saddle | frame/spring saddle | 2 | no end | blocks | fg_rigging.fork |
| fg_rigging.saddle | frame/spring saddle | 4 | no end | blocks | er_wheel.drivers |
| fg_rigging.cross_beam_up | frame/cross beam of the front equaliser | 1 | no end | blocks | fg_rigging.fork |
| fg_rigging.springs | frame/driving spring leaf | 2 | no end | crane | fg_rigging.fork |
| fg_rigging.springs | frame/driving spring leaf | 4 | no end | crane | er_wheel.drivers |
| fg_rigging.loop_pins | frame/hanger link with crossed pins | 2 | no end | jacks | fg_rigging.fork |
| fg_rigging.loop_pins | frame/hanger link with crossed pins | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.loop_pins | frame/hanger loop pin | 4 | no end | jacks | fg_rigging.fork |
| fg_rigging.loop_pins | frame/hanger loop pin | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.loop_pins | frame/hanger loop pin cotter | 4 | no end | jacks | fg_rigging.fork |
| fg_rigging.loop_pins | frame/hanger loop pin cotter | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/spring hanger link to the frame | 4 | no end | jacks | fg_rigging.fork |
| fg_rigging.links | frame/spring hanger link to the frame | 4 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/hanger pin | 2 | no end | jacks | fg_rigging.fork |
| fg_rigging.links | frame/hanger pin | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/hanger pin washer | 2 | no end | jacks | fg_rigging.fork |
| fg_rigging.links | frame/hanger pin washer | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/hanger pin cotter | 2 | no end | jacks | fg_rigging.fork |
| fg_rigging.links | frame/hanger pin cotter | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/hanger pin collar | 4 | no end | jacks | fg_rigging.fork |
| fg_rigging.links | frame/hanger pin collar | 12 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/spring hanger link to the equaliser | 8 | no end | jacks | er_wheel.drivers |
| fg_rigging.links | frame/spring hanger link to the truck | 4 | no end | jacks | er_wheel.drivers |
| fg_rigging.gibs | frame/hanger gib under the frame | 4 | no end | jacks | nothing, ever |
| fg_rigging.gibs | frame/hanger gib under the equaliser | 4 | no end | jacks | nothing, ever |
| pilot_parts.draft_spring_1 | frontend/draft spring, inner coil | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_1 | frontend/draft spring spool | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_2 | frontend/draft spring, inner coil | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_2 | frontend/draft spring spool | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_3 | frontend/draft spring, inner coil | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_3 | frontend/draft spring spool | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_4 | frontend/draft spring, inner coil | 1 | hangs | nothing | nothing, ever |
| pilot_parts.draft_spring_4 | frontend/draft spring spool | 1 | hangs | nothing | nothing, ever |
| steam_test.valves | boiler/safety valve spring | 2 | hangs | nothing | nothing, ever |
| steam_test.valves | boiler/safety valve spring button | 2 | hangs | nothing | nothing, ever |
| lag.outer | boiler/outer lagging block | 1 | hangs | nothing | nothing, ever |
| lag.outer | boiler/outer lagging block | 1 | hangs | nothing | lag.jacket |
| lag.outer | boiler/firebox roof lagging block | 1 | hangs | nothing | nothing, ever |
| lag.posts | boiler/jacket foot angle | 3 | hangs | nothing | lag.jacket |
| lag.posts | boiler/jacket foot angle stud | 20 | hangs | nothing | nothing, ever |
| lag.posts | boiler/jacket foot angle stud | 5 | hangs | nothing | lag.jacket |
| lag.posts | boiler/step bracket foot | 3 | hangs | nothing | lag.jacket |
| lag.posts | boiler/step bracket foot | 9 | hangs | nothing | lag.steps |
| lag.posts | boiler/step bracket stud | 3 | hangs | nothing | lag.jacket |
| lag.posts | boiler/step bracket stud | 9 | hangs | nothing | lag.steps |
| lag.bands | boiler/band draw bolt anchor | 6 | hangs | nothing | lag.band_bolts |
| lag.dome | boiler/dome lagging crown segment | 8 | hangs | nothing | nothing, ever |
| superheat.pipe_studs | smokebox/steam pipe header stud | 16 | hangs | nothing | superheat.steam_pipes |
| superheat.damper_cylinder | smokebox/damper cylinder bottom cover | 1 | hangs | nothing | nothing, ever |
| small_wheels.trk1_right | trucks/engine truck wheel, solid rolled steel, 36 in | 1 | hangs | nothing | nothing, ever |
| small_wheels.trk1_left | trucks/engine truck wheel, solid rolled steel, 36 in | 1 | hangs | nothing | nothing, ever |
| small_wheels.trk1_turn | trucks/tread and flange of the rolled wheel | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk1_turn | trucks/tread of the rolled wheel, run bright | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk1_turn | trucks/turned line on the rim | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk1_turn | trucks/hub face ring, engine truck wheel | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk1_turn | trucks/date stamped on the rim | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk2_right | trucks/engine truck wheel, solid rolled steel, 36 in | 1 | hangs | nothing | nothing, ever |
| small_wheels.trk2_left | trucks/engine truck wheel, solid rolled steel, 36 in | 1 | hangs | nothing | nothing, ever |
| small_wheels.trk2_turn | trucks/tread and flange of the rolled wheel | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk2_turn | trucks/tread of the rolled wheel, run bright | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk2_turn | trucks/turned line on the rim | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk2_turn | trucks/hub face ring, engine truck wheel | 2 | hangs | nothing | nothing, ever |
| small_wheels.trk2_turn | trucks/date stamped on the rim | 2 | hangs | nothing | nothing, ever |
| trucks.tt_covers_right | trucks/front cover of the journal box | 1 | hangs | nothing | nothing, ever |
| trucks.tt_covers_right | trucks/cover stud stud | 6 | hangs | nothing | nothing, ever |
| trucks.tt_covers_right | trucks/cover stud nut | 6 | hangs | nothing | nothing, ever |
| trucks.tt_covers | trucks/front cover of the journal box | 1 | hangs | nothing | nothing, ever |
| trucks.tt_covers | trucks/cover stud stud | 6 | hangs | nothing | nothing, ever |
| trucks.tt_covers | trucks/cover stud nut | 6 | hangs | nothing | nothing, ever |
| fg_motion.spring_jaw_1 | valvegear/spring rod jaw | 1 | hangs | nothing | nothing, ever |
| fg_motion.spring_jaw_2 | valvegear/spring arm pin | 1 | hangs | nothing | nothing, ever |
| fg_motion.spring_jaw_3 | valvegear/spring arm pin washer | 1 | hangs | nothing | nothing, ever |
| fg_motion.spring_jaw | valvegear/spring arm pin cotter | 1 | hangs | nothing | nothing, ever |
| fg_motion.spring_3 | valvegear/spring rod | 1 | no end | jacks | nothing, ever |
| fg_motion.spring_3 | valvegear/spring rod jaw jam nut | 1 | no end | jacks | nothing, ever |
| fg_motion.spring_3 | valvegear/spring follower | 1 | no end | jacks | nothing, ever |
| fg_motion.spring | valvegear/spring rod adjusting nut | 1 | no end | jacks | nothing, ever |
| fg_motion.spring | valvegear/spring rod adjusting jam nut | 1 | no end | jacks | nothing, ever |
| er_boiler.down | backhead/latch spring | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/latch spring | 1 | hangs | nothing | er_mount.reverse_gear |
| er_boiler.down | backhead/water in the glass | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/gauge cock stem | 3 | hangs | nothing | er_mount.gauges |
| er_boiler.down | backhead/gauge cock drip funnel | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_boiler.down | backhead/air pump steam valve disc | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/injector steam valve bonnet | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/turret pedestal stud | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_boiler.down | backhead/injector line check valve | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/injector water valve plug | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/injector overflow valve | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/feed check valve disc | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/blower steam valve disc | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | backhead/steam heat valve disc | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | boiler/dome lagging crown segment | 8 | hangs | nothing | nothing, ever |
| er_boiler.down | boiler/outer lagging block | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | boiler/firebox roof lagging block | 1 | hangs | nothing | nothing, ever |
| er_boiler.down | boiler/jacket foot angle stud | 20 | hangs | nothing | nothing, ever |
| er_boiler.down | boiler/safety valve spring | 2 | hangs | nothing | nothing, ever |
| er_boiler.down | smokebox/damper cylinder bottom cover | 1 | hangs | nothing | nothing, ever |
| er_mount.sand_box | boiler/sand strainer | 1 | hangs | nothing | nothing, ever |
| er_brake.levers_1 | brakes/front equalising lever | 1 | no end | jacks | er_brake.levers_3 |
| er_brake.levers_1 | brakes/main equalising lever | 1 | no end | jacks | er_brake.levers_3 |
| er_brake.levers_2 | brakes/front equalising lever | 1 | no end | jacks | er_brake.levers_3 |
| er_brake.levers_2 | brakes/main equalising lever | 1 | no end | jacks | er_brake.levers_3 |
| er_brake.rods_1 | brakes/middle pull rod jaw | 2 | no end | jacks | er_brake.rods_2 |
| er_brake.rods_1 | brakes/middle pull rod, back half | 1 | no end | jacks | er_brake.rods_2 |
| er_brake.rods_1 | brakes/middle pull rod, front half | 1 | no end | jacks | er_brake.rods_2 |
| er_brake.rods_1 | brakes/turnbuckle | 1 | no end | jacks | er_brake.rods_2 |
| er_brake.rods_1 | brakes/turnbuckle lock nut | 2 | no end | jacks | er_brake.rods_2 |
| er_brake.rods_1 | brakes/rear pull rod jaw | 2 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/rear pull rod, back half | 1 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/rear pull rod, front half | 1 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/turnbuckle | 1 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/turnbuckle lock nut | 2 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/main pull rod jaw | 2 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/main pull rod | 2 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/slack adjuster body | 2 | no end | jacks | er_brake.rods_3 |
| er_brake.rods_1 | brakes/slack adjuster lock nut | 2 | no end | jacks | er_brake.rods_3 |
| er_pipe.steam_heat | brakes/steam heat pipe | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat pipe union ring | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat pipe union tail | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat pipe union spud | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat union ring | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat union tail | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/steam heat union spud | 1 | hangs | nothing | couple.hoses |
| er_pipe.steam_heat | brakes/steam heat lagging | 1 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.steam_heat | brakes/lagging band | 8 | hangs | nothing | er_pipe.cab_pipes |
| er_pipe.truck_brake_pipe_2 | brakes/truck brake cut-out cock body | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_3 | brakes/truck brake cut-out cock cap | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_4 | brakes/pipe tee | 2 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_5 | brakes/trailing truck brake pipe union tail | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_5 | brakes/trailing truck brake pipe union spud | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_5 | brakes/truck brake pipe to the cut-out cock | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_6 | brakes/truck brake choke fitting | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_7 | brakes/trailing truck brake pipe | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_7 | brakes/trailing truck brake pipe union ring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union ring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union tail | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union spud | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_8 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_9 | brakes/trailing truck brake pipe | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_10 | brakes/truck brake cut-out cock key | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_10 | brakes/truck brake cut-out cock spring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_10 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_11 | brakes/truck brake cut-out cock handle | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_12 | brakes/trailing truck brake pipe | 2 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe_12 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.truck_brake_pipe | brakes/truck brake hose nipple | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_1 | brakes/tender brake cut-out cock body | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_1 | brakes/independent brake pipe | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_1 | brakes/independent brake pipe union ring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_1 | brakes/independent brake pipe union tail | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_1 | brakes/independent brake pipe union spud | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_2 | brakes/tender brake cut-out cock cap | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_3 | brakes/tender brake choke fitting | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_3 | brakes/independent brake pipe to the tender | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_4 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union ring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union tail | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union spud | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_6 | brakes/tender brake cut-out cock key | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_6 | brakes/tender brake cut-out cock spring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_7 | brakes/independent brake pipe to the tender | 2 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_7 | brakes/pipe coupling | 2 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe_8 | brakes/tender brake cut-out cock handle | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe | brakes/independent brake union ring | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe | brakes/independent brake union tail | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_pipe.third_pipe | brakes/independent brake union spud | 1 | no end | jacks | er_pipe.rear_clips_2 |
| er_boards.hangers | brakes/reservoir hanger casting | 5 | no end | jacks | er_pipe.governor |
| er_boards.hangers | brakes/hanger to board bolt | 20 | no end | jacks | er_pipe.governor |
| er_boards.hangers | brakes/hanger to board bolt nut | 20 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_1 | brakes/main reservoir barrel | 1 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_1 | brakes/reservoir band | 1 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_2 | brakes/main reservoir barrel | 1 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_3 | brakes/reservoir band bolt | 5 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_3 | brakes/reservoir band | 1 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_4 | brakes/reservoir band bolt nut | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_5 | brakes/reservoir band bolt | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_6 | brakes/reservoir band bolt | 3 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_7 | brakes/reservoir drain cock body | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_7 | brakes/reservoir drain cock plug | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_7 | brakes/reservoir drain cock handle | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs_7 | brakes/reservoir drain cock nut | 2 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs | brakes/reservoir band | 3 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs | brakes/reservoir band bolt | 10 | no end | jacks | er_pipe.governor |
| er_boards.reservoirs | brakes/reservoir band bolt nut | 18 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_1 | brakes/reservoir crossover pipe | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_1 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_1 | brakes/crossover union ring | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_1 | brakes/crossover union tail | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_1 | brakes/crossover union spud | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_2 | brakes/crossover union ring | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_3 | brakes/crossover union tail | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_3 | brakes/crossover union spud | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_4 | brakes/crossover union tail | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_4 | brakes/crossover union spud | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/left reservoir inlet pipe | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/left reservoir inlet pipe union ring | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/left reservoir inlet pipe union tail | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/left reservoir inlet pipe union spud | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/reservoir crossover pipe | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_5 | brakes/crossover union ring | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_6 | brakes/cooling pipe strap | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_6 | brakes/cooling pipe clip | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_7 | brakes/pipe coupling | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_7 | brakes/cooling pipe strap bolt | 2 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_8 | brakes/left reservoir inlet pipe | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe union ring | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe union tail | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe union spud | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/reservoir outlet pipe | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/pipe tee | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve union ring | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve union tail | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve union spud | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_8 | brakes/reservoir cut-out cock body | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_8 | brakes/pipe drain cock body | 1 | no end | jacks | nothing, ever |
| er_pipe.reservoirs_9 | brakes/reservoir cut-out cock cap | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs_10 | brakes/pipe drain cock plug | 1 | no end | jacks | nothing, ever |
| er_pipe.reservoirs_10 | brakes/pipe drain cock handle | 1 | no end | jacks | nothing, ever |
| er_pipe.reservoirs_10 | brakes/pipe drain cock nut | 1 | no end | jacks | nothing, ever |
| er_pipe.reservoirs_11 | brakes/radiating pipe | 1 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_12 | brakes/radiating pipe rack | 3 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_13 | brakes/radiating pipe clip | 3 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs_14 | brakes/radiating pipe clip | 6 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/radiating pipe | 3 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/return bend | 3 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/radiating pipe clip | 3 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/radiating pipe rack bolt | 6 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/radiating pipe rack bolt nut | 6 | no end | jacks | er_pipe.governor |
| er_pipe.reservoirs | brakes/main reservoir pipe union ring | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs | brakes/main reservoir pipe union tail | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs | brakes/main reservoir pipe union spud | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs | brakes/pipe plug | 1 | no end | jacks | er_pipe.air_pipes |
| er_pipe.reservoirs | brakes/reservoir cut-out cock key | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs | brakes/reservoir cut-out cock spring | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs | brakes/reservoir cut-out cock handle | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.reservoirs | brakes/main reservoir pipe to the distributing valve | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_1 | brakes/distributing valve nut | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_1 | brakes/distributing valve bracket | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_2 | brakes/distributing valve bracket bolt | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_3 | brakes/valve bracket board bolt nut | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_4 | brakes/distributing valve bracket bolt | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_5 | brakes/distributing valve bracket | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_5 | brakes/valve bracket board bolt nut | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_6 | brakes/distributing valve bracket bolt | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_7 | brakes/valve bracket board bolt nut | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve_8 | brakes/distributing valve bracket bolt | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve | brakes/valve bracket board bolt | 4 | no end | jacks | er_pipe.valve_pipes_3 |
| er_boards.valve | brakes/valve bracket board bolt nut | 1 | no end | jacks | er_pipe.valve_pipes_3 |
| er_pipe.racks_1 | brakes/pipe strap behind the left reservoir | 1 | no end | jacks | er_pipe.governor |
| er_pipe.racks_2 | brakes/cylinder pipe bracket | 1 | no end | jacks | er_pipe.valve_pipes_19 |

191 more rows in proof.json.

## Passed as a film, but thicker at one place

| step | body | how many | shares it with | thickest place, in | where, and how far from its seat, in | reason |
|---|---|---|---|---|---|---|
| rv_gear.wheel | backhead/reverse latch lever | 1 | backhead/reverse ratchet wheel | 0.0127 | backhead/reverse latch lever#0 and backhead/reverse ratchet wheel#0: [-255.24, -45.63, 112.79], 0.46 | NONE GIVEN |
| er_mount.steam_gauge | backhead/steam gauge dial | 1 | backhead/steam gauge rim | 0.0267 | backhead/steam gauge dial#0 and backhead/steam gauge rim#0: [-252.51, -15.38, 151.55], 0.42 | NONE GIVEN |
| er_mount.air_gauge | backhead/air gauge dial | 1 | backhead/air gauge rim | 0.0213 | backhead/air gauge dial#0 and backhead/air gauge rim#0: [-252.16, -23.71, 152.08], 0.42 | NONE GIVEN |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge dial | 1 | backhead/brake cylinder gauge case | 0.0209 | backhead/brake cylinder gauge dial#0 and backhead/brake cylinder gauge case#0: [-250.18, -20.01, 158.72], 0.32 | NONE GIVEN |
| er_mount.brake_cylinder_gauge | backhead/brake cylinder gauge stem | 2 | backhead/brake cylinder gauge case | 0.0269 | backhead/brake cylinder gauge stem#1 and backhead/brake cylinder gauge case#0: [-249.34, -21.14, 156.69], 0.12; backhead/brake cylinder gauge stem#0 and backhead/brake cylinder gauge case#0: [-248.98, -20.08, 156.7], 0.14 | NONE GIVEN |
| er_mount.steam_heat_gauge | backhead/steam heat gauge dial | 1 | backhead/steam heat gauge case | 0.0211 | backhead/steam heat gauge dial#0 and backhead/steam heat gauge case#0: [-257.87, 32.47, 119.3], 0.16 | NONE GIVEN |
| er_mount.lubricator_bench | backhead/level glass guard | 1 | backhead/level glass fitting | 0.0226 | backhead/level glass guard#1 and backhead/level glass fitting#0: [-263.91, 17.29, 155.3], 0.04 | NONE GIVEN |
| steam_up.long_can | backhead/oil can handle | 1 | backhead/long spout oil can | 0.0178 | backhead/oil can handle#0 and backhead/long spout oil can#0: [-273.16, 54.35, 80.86], 0.06 | NONE GIVEN |
| barrel.wrapper_rivets | firebox/throat flange rivet | 1 | firebox/right side sheet | 0.0176 | firebox/throat flange rivet#35 and firebox/right side sheet#0: [-251.49, -41.95, 92.08], 145.52 | NONE GIVEN |
| dry_pipe.crank | boiler/bell crank bracket tap bolt | 2 | boiler/bell crank shaft | 0.0165 | boiler/bell crank bracket tap bolt#0 and boiler/bell crank shaft#0: [-45.61, -3.3, 148.2], 8.19; boiler/bell crank bracket tap bolt#2 and boiler/bell crank shaft#0: [-45.51, 3.3, 148.2], 8.09 | NONE GIVEN |
| brake_parts.shaft | brakes/tall brake lever | 1 | brakes/brake shaft | 0.0132 | brakes/tall brake lever#0 and brakes/brake shaft#0: [112.93, -10.41, 27.25], 0.14 | NONE GIVEN |
| er_pipe.dead_strainer | brakes/dead engine strainer curled hair | 1 | brakes/dead engine strainer body | 0.0195 | brakes/dead engine strainer curled hair#0 and brakes/dead engine strainer body#0: [-260.52, -47.6, 61.29], 1.66 | NONE GIVEN |
| er_pipe.signal_strainer | brakes/signal strainer curled hair | 1 | brakes/signal strainer body | 0.0195 | brakes/signal strainer curled hair#0 and brakes/signal strainer body#0: [-269.2, -43.96, 46.29], 0.24 | NONE GIVEN |
| valve_guide.right | cylinders/guide liner bolt split pin | 2 | cylinders/guide liner bolt nut | 0.0207 | cylinders/guide liner bolt split pin#0 and cylinders/guide liner bolt nut#0: [143.02, -45.01, 67.51], 0.08; cylinders/guide liner bolt split pin#2 and cylinders/guide liner bolt nut#2: [143.02, -55.99, 67.51], 0.08 | NONE GIVEN |
| valve_guide.left | cylinders/guide liner bolt split pin | 2 | cylinders/guide liner bolt nut | 0.0207 | cylinders/guide liner bolt split pin#3 and cylinders/guide liner bolt nut#3: [143.02, 55.99, 67.51], 0.08; cylinders/guide liner bolt split pin#1 and cylinders/guide liner bolt nut#1: [143.02, 45.01, 67.51], 0.08 | NONE GIVEN |
| stays.crown | firebox/crown stay | 2 | firebox/long stay | 0.0144 | firebox/crown stay#407 and firebox/long stay#7: [-95.91, -11.96, 148.47], 6.65; firebox/crown stay#406 and firebox/long stay#6: [-95.91, 11.95, 148.44], 6.59 | NONE GIVEN |
| bm_fit.throttle_rigging | backhead/latch handle | 1 | backhead/throttle lever | 0.0142 | backhead/latch handle#0 and backhead/throttle lever#0: [-255.07, -32.09, 136.84], 0.46 | NONE GIVEN |
| bm_fit.injectors | backhead/feed check valve flange stud | 1 | firebox/back head sheet | 0.0171 | backhead/feed check valve flange stud#0 and firebox/back head sheet#0: [-244.41, -19.55, 137.08], 0.02 | NONE GIVEN |
| bm_fit.injectors | backhead/feed check valve flange stud | 1 | backhead/throttle lever | 0.0242 | backhead/feed check valve flange stud#1 and backhead/throttle lever#0: [-255.86, -22.67, 139.26], 9.8 | NONE GIVEN |
| ash_pan.pan | firebox/ash pan wing | 2 | firebox/ash pan slope plate | 0.0127 | firebox/ash pan wing#0 and firebox/ash pan slope plate#0: [-244.45, 31.96, 60.19], 0.02; firebox/ash pan wing#1 and firebox/ash pan slope plate#0: [-244.45, -31.96, 60.19], 0.14 | NONE GIVEN |
| fg_rigging.loops_front_right | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#0 and frame/spring hanger gib#0: [106.61, -21.0, 76.03], 0.06; frame/spring hanger loop#1 and frame/spring hanger gib#1: [58.89, -21.0, 76.03], 1.8 | NONE GIVEN |
| fg_rigging.loops_front_left | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#6 and frame/spring hanger gib#6: [106.61, 21.0, 76.03], 0.06; frame/spring hanger loop#7 and frame/spring hanger gib#7: [58.88, 21.0, 76.03], 1.82 | NONE GIVEN |
| fg_rigging.loops_main_right | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#2 and frame/spring hanger gib#2: [23.61, -21.0, 76.03], 0.06; frame/spring hanger loop#3 and frame/spring hanger gib#3: [-24.0, -21.0, 76.03], 0.84 | NONE GIVEN |
| fg_rigging.loops_main_left | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#8 and frame/spring hanger gib#8: [23.61, 21.0, 76.03], 0.06; frame/spring hanger loop#9 and frame/spring hanger gib#9: [-24.12, 21.0, 76.03], 1.82 | NONE GIVEN |
| fg_rigging.loops_rear_right | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#4 and frame/spring hanger gib#4: [-59.39, -21.0, 76.03], 0.06; frame/spring hanger loop#5 and frame/spring hanger gib#5: [-107.0, -21.0, 76.03], 0.84 | NONE GIVEN |
| fg_rigging.loops_rear_left | frame/spring hanger loop | 2 | frame/spring hanger gib | 0.0216 | frame/spring hanger loop#10 and frame/spring hanger gib#10: [-59.39, 21.0, 76.03], 0.06; frame/spring hanger loop#11 and frame/spring hanger gib#11: [-107.12, 21.0, 76.03], 1.82 | NONE GIVEN |
| mountings.headlight | mountings/chimney holder | 1 | mountings/lamp chimney | 0.0184 | mountings/chimney holder#0 and mountings/lamp chimney#0: [238.44, -0.0, 162.95], 0.0 | NONE GIVEN |
| fg_motion.yoke_bolts | rods/yoke foot bolt split pin | 4 | rods/yoke foot bolt nut | 0.0179 | rods/yoke foot bolt split pin#9 and rods/yoke foot bolt nut#9: [134.97, -16.74, 46.29], 0.1; rods/yoke foot bolt split pin#6 and rods/yoke foot bolt nut#6: [121.71, 15.74, 43.2], 0.08; rods/yoke foot bolt split pin#2 and rods/yoke foot bolt nut#2: [121.72, -15.74, 43.19], 0.1; rods/yoke foot bolt split pin#11 and rods/yoke foot bolt nut#11: [134.97, 16.74, 46.3], 0.08 | NONE GIVEN |
| fg_motion.right_upper_bolts | rods/guide bolt split pin | 1 | rods/guide bolt castle nut | 0.0217 | rods/guide bolt split pin#0 and rods/guide bolt castle nut#0: [122.37, -44.5, 66.29], 0.12 | NONE GIVEN |
| fg_motion.left_upper_bolts | rods/guide bolt split pin | 1 | rods/guide bolt castle nut | 0.0218 | rods/guide bolt split pin#2 and rods/guide bolt castle nut#2: [122.33, 44.5, 66.29], 0.2 | NONE GIVEN |
| rods.right_front_grease | rods/hollow plug under the grease cup | 2 | rods/front side rod | 0.0138 | rods/hollow plug under the grease cup#2 and rods/front side rod#0: [88.24, -38.0, 32.55], 0.08; rods/hollow plug under the grease cup#0 and rods/front side rod#0: [5.24, -38.0, 34.42], 0.08 | NONE GIVEN |
| rods.right_rear_grease | rods/hollow plug under the grease cup | 1 | rods/rear side rod | 0.0138 | rods/hollow plug under the grease cup#4 and rods/rear side rod#0: [-77.76, -38.0, 32.55], 0.08 | NONE GIVEN |
| rods.left_front_grease | rods/hollow plug under the grease cup | 2 | rods/front side rod | 0.0141 | rods/hollow plug under the grease cup#1 and rods/front side rod#1: [-12.98, 38.0, 42.16], 0.08; rods/hollow plug under the grease cup#3 and rods/front side rod#1: [70.02, 38.0, 40.28], 0.08 | NONE GIVEN |
| rods.left_rear_grease | rods/hollow plug under the grease cup | 1 | rods/rear side rod | 0.0141 | rods/hollow plug under the grease cup#5 and rods/rear side rod#1: [-95.98, 38.0, 40.28], 0.08 | NONE GIVEN |
| lag.inner | boiler/inner lagging block | 1 | boiler/roof gusset shell rivet | 0.0343 | boiler/inner lagging block#3 and boiler/roof gusset shell rivet#14: [-56.63, 16.85, 162.43], 0.22 | NONE GIVEN |
| lag.inner | boiler/inner lagging block | 3 | boiler/feed pipe hanger rivet | 0.0164 | boiler/inner lagging block#43 and boiler/feed pipe hanger rivet#3: [6.27, 30.36, 151.61], 0.02; boiler/inner lagging block#90 and boiler/feed pipe hanger rivet#5: [62.29, 29.4, 149.51], 0.02; boiler/inner lagging block#119 and boiler/feed pipe hanger rivet#11: [74.9, -28.66, 148.54], 0.02 | NONE GIVEN |
| lag.inner | boiler/inner lagging block | 1 | boiler/inner lagging block | 0.0217 | boiler/inner lagging block#70 and boiler/inner lagging block#69: [20.6, -18.42, 160.88], 0.22 | NONE GIVEN |
| lag.inner | boiler/inner lagging block | 1 | boiler/second course long seam outer row rivet | 0.0524 | boiler/inner lagging block#94 and boiler/second course long seam outer row rivet#5: [58.07, -17.05, 158.22], 0.0 | NONE GIVEN |
| lag.inner | boiler/hip lagging block | 2 | boiler/dome course long seam rivet | 0.0235 | boiler/hip lagging block#0 and boiler/dome course long seam rivet#12: [-74.3, 45.82, 123.02], 0.16; boiler/hip lagging block#11 and boiler/dome course long seam rivet#58: [-74.3, -45.82, 118.98], 0.16 | NONE GIVEN |
| lag.inner | boiler/hip lagging block | 2 | boiler/roof gusset shell rivet | 0.0207 | boiler/hip lagging block#2 and boiler/roof gusset shell rivet#5: [-74.2, 30.34, 153.87], 0.04; boiler/hip lagging block#3 and boiler/roof gusset shell rivet#0: [-74.2, 27.34, 156.4], 0.04 | NONE GIVEN |
| lag.outer | boiler/outer lagging block | 1 | boiler/pump bracket pad | 0.0219 | boiler/outer lagging block#41 and boiler/pump bracket pad#3: [-32.5, 39.63, 97.77], 0.2 | NONE GIVEN |
| lag.outer | boiler/firebox side lagging block | 3 | firebox/roof seam rivet | 0.0216 | boiler/firebox side lagging block#20 and firebox/roof seam rivet#32: [-196.31, 37.1, 142.93], 0.0; boiler/firebox side lagging block#21 and firebox/roof seam rivet#33: [-196.31, -37.1, 142.93], 0.0; boiler/firebox side lagging block#10 and firebox/roof seam rivet#18: [-211.71, 36.41, 143.07], 0.0 | NONE GIVEN |
| lag.outer | boiler/firebox roof lagging block | 12 | firebox/crown stay | 0.0191 | boiler/firebox roof lagging block#31 and firebox/crown stay#396: [-100.45, 23.35, 164.19], 0.16; boiler/firebox roof lagging block#34 and firebox/crown stay#397: [-100.45, -23.35, 164.19], 0.16; boiler/firebox roof lagging block#25 and firebox/crown stay#376: [-109.36, 23.05, 163.87], 0.16; boiler/firebox roof lagging block#28 and firebox/crown stay#377: [-109.36, -23.05, 163.87], 0.16 | NONE GIVEN |
| lag.outer | boiler/firebox roof lagging block | 1 | boiler/firebox roof lagging block | 0.0182 | boiler/firebox roof lagging block#37 and boiler/firebox roof lagging block#36: [-221.1, 15.55, 160.96], 10.59 | NONE GIVEN |
| lag.outer | boiler/lagging wire | 2 | boiler/firebox side lagging block | 0.0158 | boiler/lagging wire#11 and boiler/firebox side lagging block#78: [-225.0, 36.99, 132.28], 0.22; boiler/lagging wire#13 and boiler/firebox side lagging block#91: [-194.0, -38.6, 132.27], 0.18 | NONE GIVEN |
| lag.outer | boiler/lagging end strip | 1 | firebox/staybolt, painted head | 0.0169 | boiler/lagging end strip#3 and firebox/staybolt, painted head#54: [-231.61, 43.48, 88.43], 0.0 | NONE GIVEN |
| lag.screws | boiler/hip casing screw | 9 | boiler/hip casing | 0.0196 | boiler/hip casing screw#21 and boiler/hip casing#0: [-80.62, 16.53, 166.73], 0.04; boiler/hip casing screw#31 and boiler/hip casing#0: [-80.62, -16.53, 166.73], 0.04; boiler/hip casing screw#44 and boiler/hip casing#0: [-80.58, -44.21, 136.78], 0.04; boiler/hip casing screw#8 and boiler/hip casing#0: [-80.58, 44.21, 136.78], 0.04 | NONE GIVEN |
| lag.bands | boiler/jacket band | 1 | boiler/jacket screw | 0.0264 | boiler/jacket band#7 and boiler/jacket screw#108: [148.05, -20.59, 80.68], 0.06 | NONE GIVEN |
| lag.dome | boiler/dome casing skirt | 1 | boiler/whistle elbow stub | 0.016 | boiler/dome casing skirt#0 and boiler/whistle elbow stub#0: [-54.48, 0.0, 170.5], 1.1 | NONE GIVEN |
| lag.dome | boiler/dome casing foot screw | 4 | boiler/dome casing skirt | 0.0149 | boiler/dome casing foot screw#3 and boiler/dome casing skirt#0: [-21.88, 17.28, 164.53], 0.04; boiler/dome casing foot screw#5 and boiler/dome casing skirt#0: [-45.17, -20.36, 163.17], 0.04; boiler/dome casing foot screw#22 and boiler/dome casing skirt#0: [-50.12, -17.28, 164.53], 0.04; boiler/dome casing foot screw#4 and boiler/dome casing skirt#0: [-26.83, 20.36, 163.17], 0.04 | NONE GIVEN |
| smokebox.drain | smokebox/cleaning hole cover chain | 2 | smokebox/cleaning hole cover chain | 0.0165 | smokebox/cleaning hole cover chain#4 and smokebox/cleaning hole cover chain#3: [214.45, -32.69, 88.92], 0.14; smokebox/cleaning hole cover chain#9 and smokebox/cleaning hole cover chain#8: [207.15, 32.69, 88.92], 0.14 | NONE GIVEN |
| superheat.diaphragm | smokebox/diaphragm door handle | 2 | smokebox/diaphragm door handle foot | 0.0131 | smokebox/diaphragm door handle#0 and smokebox/diaphragm door handle foot#0: [169.67, -5.0, 116.6], 0.04; smokebox/diaphragm door handle#1 and smokebox/diaphragm door handle foot#2: [169.67, 5.0, 116.6], 0.04 | NONE GIVEN |
| superheat.damper_cylinder | smokebox/damper cylinder cover stud | 1 | smokebox/smokebox side step rod | 0.0172 | smokebox/damper cylinder cover stud#3 and smokebox/smokebox side step rod#1: [170.52, -44.24, 110.46], 21.28 | NONE GIVEN |
| trucks.t1_springs | tendertrucks/journal spring, inner coil | 8 | tendertrucks/lower spring seat | 0.0213 | tendertrucks/journal spring, inner coil#0 and tendertrucks/lower spring seat#0: [-437.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#1 and tendertrucks/lower spring seat#1: [-413.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#2 and tendertrucks/lower spring seat#2: [-360.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#3 and tendertrucks/lower spring seat#3: [-336.0, 38.75, 18.17], 0.08 | NONE GIVEN |
| trucks.t2_springs | tendertrucks/journal spring, inner coil | 8 | tendertrucks/lower spring seat | 0.0213 | tendertrucks/journal spring, inner coil#4 and tendertrucks/lower spring seat#4: [-649.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#5 and tendertrucks/lower spring seat#5: [-625.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#6 and tendertrucks/lower spring seat#6: [-572.0, 38.75, 18.17], 0.08; tendertrucks/journal spring, inner coil#7 and tendertrucks/lower spring seat#7: [-548.0, 38.75, 18.17], 0.08 | NONE GIVEN |
| tender_made.cylinder | tendertrucks/packing expander ring | 1 | tendertrucks/piston packing leather | 0.0149 | tendertrucks/packing expander ring#0 and tendertrucks/piston packing leather#0: [-478.17, 46.5, 28.31], 0.1 | NONE GIVEN |
| tender_parts.brake | tendertrucks/slack adjuster pawl | 1 | tendertrucks/slack adjuster body | 0.0207 | tendertrucks/slack adjuster pawl#0 and tendertrucks/slack adjuster body#0: [-479.39, 35.11, 25.49], 0.84 | NONE GIVEN |
| tender_parts.hand_brake | tendertrucks/chain eye nut | 1 | tendertrucks/chain eye bolt | 0.0159 | tendertrucks/chain eye nut#0 and tendertrucks/chain eye bolt#0: [-349.0, 59.23, 35.5], 1.15 | NONE GIVEN |
| tender_made.dipper | tendertrucks/scoop trunnion | 1 | tendertrucks/dipper edge angle | 0.0157 | tendertrucks/scoop trunnion#1 and tendertrucks/dipper edge angle#0: [-497.39, -6.45, 23.66], 0.06 | NONE GIVEN |
| tender_build.hoses | tendertrucks/hose coupling (gladhand) | 1 | tendertrucks/air hose | 0.0235 | tendertrucks/hose coupling (gladhand)#1 and tendertrucks/air hose#1: [-664.34, -23.3, 13.05], 1.42 | NONE GIVEN |
| trucks.et_springs | trucks/equaliser pin cotter | 2 | trucks/equaliser pin | 0.0621 | trucks/equaliser pin cotter#2 and trucks/equaliser pin#2: [202.07, 14.61, 21.18], 1.99; trucks/equaliser pin cotter#0 and trucks/equaliser pin#0: [202.07, -14.61, 21.18], 1.99 | NONE GIVEN |
| reverse_shaft.collars | valvegear/shaft collar | 1 | valvegear/shaft journal | 0.0168 | valvegear/shaft collar#0 and valvegear/shaft journal#2: [49.98, -48.24, 73.0], 30.72 | NONE GIVEN |
| reverse_shaft.collars | valvegear/shaft collar | 3 | valvegear/reverse shaft | 0.0179 | valvegear/shaft collar#3 and valvegear/reverse shaft#0: [49.98, 48.69, 73.0], 24.75; valvegear/shaft collar#1 and valvegear/reverse shaft#0: [49.98, -48.56, 73.0], 24.27; valvegear/shaft collar#2 and valvegear/reverse shaft#0: [49.98, 29.95, 73.0], 12.2 | NONE GIVEN |
| er_pipe.air_pipes_24 | brakes/pipe clip nut | 1 | brakes/reservoir band | 0.0185 | brakes/pipe clip nut#64 and brakes/reservoir band#4: [-71.22, 39.28, 71.36], 1.5 | NONE GIVEN |
| er_pipe.dead_engine | brakes/dead engine cut-out cock key | 1 | brakes/dead engine cut-out cock body | 0.0174 | brakes/dead engine cut-out cock key#0 and brakes/dead engine cut-out cock body#0: [-266.5, -43.6, 60.81], 0.02 | NONE GIVEN |
| er_mount.damper_gear | firebox/ash pan shaft collar | 2 | firebox/ash pan door shaft | 0.0195 | firebox/ash pan shaft collar#0 and firebox/ash pan door shaft#0: [-134.5, -25.04, 28.3], 0.42; firebox/ash pan shaft collar#1 and firebox/ash pan door shaft#1: [-132.0, -25.04, 28.3], 0.42 | NONE GIVEN |
| er_cab.stand | cab/end plate foot angle | 2 | frame/rear deck casting | 0.0212 | cab/end plate foot angle#0 and frame/rear deck casting#0: [-292.12, -51.63, 59.11], 0.04; cab/end plate foot angle#1 and frame/rear deck casting#0: [-292.12, 51.63, 59.1], 0.02 | NONE GIVEN |
| er_mount.gauges | backhead/gauge lug | 3 | backhead/gauge board | 0.0192 | backhead/gauge lug#1 and backhead/gauge board#0: [-249.89, -11.93, 151.98], 0.04; backhead/gauge lug#5 and backhead/gauge board#0: [-249.44, -25.77, 153.71], 0.04; backhead/gauge lug#3 and backhead/gauge board#0: [-247.8, -22.0, 160.1], 0.04 | NONE GIVEN |
| er_mount.gauges | backhead/badge plate screw | 1 | backhead/latch connection | 0.0139 | backhead/badge plate screw#1 and backhead/latch connection#0: [-257.25, -9.46, 141.47], 13.31 | NONE GIVEN |
| er_mount.brake_valves | backhead/engineer's brake valve stand stud | 2 | firebox/back head sheet | 0.018 | backhead/engineer's brake valve stand stud#2 and firebox/back head sheet#0: [-252.19, -30.0, 106.77], 0.08; backhead/engineer's brake valve stand stud#0 and firebox/back head sheet#0: [-251.96, -25.8, 107.69], 0.08 | NONE GIVEN |
| er_mount.brake_valves | backhead/equalizing reservoir strap | 2 | firebox/staybolt, painted head | 0.0273 | backhead/equalizing reservoir strap#1 and firebox/staybolt, painted head#647: [-256.74, -40.1, 89.13], 1.49; backhead/equalizing reservoir strap#0 and firebox/staybolt, painted head#647: [-256.74, -40.15, 89.13], 5.21 | NONE GIVEN |
| er_mount.cords | mountings/whistle rod guide screw | 1 | boiler/firebox roof lagging block | 0.026 | mountings/whistle rod guide screw#8 and boiler/firebox roof lagging block#62: [-119.81, 16.5, 164.9], 0.0 | NONE GIVEN |
| er_rods.left_hanger_3 | rods/side bar bolt split pin | 1 | rods/side bar bolt castle nut | 0.0123 | rods/side bar bolt split pin#3 and rods/side bar bolt castle nut#3: [104.8, 52.57, 49.27], 0.08 | NONE GIVEN |
| er_pipe.front_cocks_1 | brakes/hose coupling (gladhand) | 1 | frontend/dummy coupling | 0.0194 | brakes/hose coupling (gladhand)#0 and frontend/dummy coupling#0: [290.65, -10.58, 9.28], 2.97 | NONE GIVEN |
| er_pipe.front_cocks | brakes/brake pipe angle cock key | 1 | brakes/brake pipe angle cock body | 0.0153 | brakes/brake pipe angle cock key#0 and brakes/brake pipe angle cock body#0: [278.92, -13.98, 26.45], 0.36 | NONE GIVEN |
| er_mount.boards | frontend/butt strap rivet | 3 | brakes/radiating pipe | 0.0252 | frontend/butt strap rivet#9 and brakes/radiating pipe#1: [27.05, 51.21, 83.29], 5.1; frontend/butt strap rivet#8 and brakes/radiating pipe#0: [27.05, 48.31, 83.29], 5.1; frontend/butt strap rivet#10 and brakes/radiating pipe#2: [27.05, 54.11, 83.29], 5.1 | NONE GIVEN |
| er_pipe.sand | mountings/sand trap | 2 | mountings/sand neck from the box to the trap | 0.0162 | mountings/sand trap#1 and mountings/sand neck from the box to the trap#1: [46.0, -28.8, 155.59], 0.04; mountings/sand trap#0 and mountings/sand neck from the box to the trap#0: [46.0, 29.11, 155.9], 0.08 | NONE GIVEN |
| er_pipe.oil | mountings/five oil pipe clip cap | 1 | mountings/oil pipe to the right steam chest | 0.0137 | mountings/five oil pipe clip cap#4 and mountings/oil pipe to the right steam chest#0: [-111.88, 26.45, 165.66], 0.12 | NONE GIVEN |
| er_pipe.pump | mountings/exhaust pipe clip cap | 3 | mountings/air pump exhaust pipe | 0.0144 | mountings/exhaust pipe clip cap#0 and mountings/air pump exhaust pipe#0: [27.96, 46.51, 102.63], 0.1; mountings/exhaust pipe clip cap#1 and mountings/air pump exhaust pipe#0: [58.01, 45.23, 102.63], 0.1; mountings/exhaust pipe clip cap#3 and mountings/air pump exhaust pipe#0: [109.99, 43.88, 102.6], 0.12 | NONE GIVEN |
| er_pipe.pump | mountings/exhaust pipe clip foot screw | 2 | boiler/outer lagging block | 0.0324 | mountings/exhaust pipe clip foot screw#6 and boiler/outer lagging block#178: [110.02, 39.13, 101.18], 0.0; mountings/exhaust pipe clip foot screw#5 and boiler/outer lagging block#152: [82.04, 41.0, 105.01], 0.0 | NONE GIVEN |
| er_pipe.blower | smokebox/blower pipe elbow coupling | 1 | smokebox/nozzle pan | 0.0178 | smokebox/blower pipe elbow coupling#0 and smokebox/nozzle pan#0: [179.54, 6.37, 99.15], 0.26 | NONE GIVEN |
| er_mount.hand_rails | mountings/hand rail sleeve pin | 4 | mountings/hand rail sleeve | 0.0232 | mountings/hand rail sleeve pin#3 and mountings/hand rail sleeve#2: [150.81, 45.55, 135.0], 1.49; mountings/hand rail sleeve pin#2 and mountings/hand rail sleeve#2: [149.21, 45.53, 135.0], 1.48; mountings/hand rail sleeve pin#0 and mountings/hand rail sleeve#0: [-85.82, 47.15, 135.0], 1.48; mountings/hand rail sleeve pin#1 and mountings/hand rail sleeve#0: [-84.22, 47.19, 135.0], 1.48 | NONE GIVEN |
| valve_gear.right_valve_xh | valvegear/valve crosshead bushing | 2 | valvegear/valve crosshead | 0.0224 | valvegear/valve crosshead bushing#0 and valvegear/valve crosshead#0: [145.45, -47.57, 67.0], 0.7; valvegear/valve crosshead bushing#1 and valvegear/valve crosshead#0: [145.45, -53.96, 67.0], 1.31 | NONE GIVEN |
| gear_pins.right_lifting_pin | valvegear/lifting pin key | 1 | valvegear/lifting pin | 0.0164 | valvegear/lifting pin key#0 and valvegear/lifting pin#0: [72.54, -49.53, 56.41], 0.1 | NONE GIVEN |
| gear_pins.right_lifting_arm_pin | valvegear/lifting arm pin key | 1 | valvegear/lifting arm pin | 0.0209 | valvegear/lifting arm pin key#0 and valvegear/lifting arm pin#0: [68.09, -49.59, 67.97], 0.08 | NONE GIVEN |
| valve_gear.left_valve_xh | valvegear/valve crosshead bushing | 2 | valvegear/valve crosshead | 0.0224 | valvegear/valve crosshead bushing#3 and valvegear/valve crosshead#1: [142.26, 53.43, 67.0], 0.7; valvegear/valve crosshead bushing#2 and valvegear/valve crosshead#1: [142.26, 53.43, 67.0], 5.69 | NONE GIVEN |
| gear_pins.left_lifting_pin | valvegear/lifting pin key | 1 | valvegear/lifting pin | 0.0163 | valvegear/lifting pin key#1 and valvegear/lifting pin#1: [71.22, 49.53, 56.09], 0.1 | NONE GIVEN |
| gear_pins.left_lifting_arm_pin | valvegear/lifting arm pin key | 1 | valvegear/lifting arm pin | 0.0158 | valvegear/lifting arm pin key#1 and valvegear/lifting arm pin#1: [68.0, 49.52, 67.95], 0.1 | NONE GIVEN |

## No room for the tool

| step | body | how many | why | near |
|---|---|---|---|---|
| bm_fit.door_leaf | backhead/liner bolt | 4 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | backhead/fire door leaf#0 |
| bm_fit.door_leaf | backhead/latch guide rivet | 2 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | backhead/fire door liner#0 |
| bm_fit.reducing_valve | backhead/reducing valve bolt | 8 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | backhead/reducing valve spring case#0 |
| bm_fit.reducing_valve | backhead/reducing valve screw | 1 | no room for the screwdriver, 0.6 in wide and 8 in long | backhead/reducing valve T handle#0 |
| bm_fit.injector_right | backhead/injector stuffing box flange nut | 1 | no room for a spanner 3.20 in across flats, 33 in long (its head finds none), nor for a socket 4.1 in wide | backhead/injector water valve stuffing box#0, backhead/injector body#0, backhead/injector water valve spindle#0 |
| bm_fit.injector_right | backhead/injector gland follower nut | 1 | no room for a spanner 2.11 in across flats, 21 in long (its head finds none), nor for a socket 2.8 in wide | backhead/injector starting lever link#0, backhead/injector starting lever link#2 |
| bm_fit.injector_right | backhead/injector dome nut | 1 | no room for a spanner 0.65 in across flats, 7 in long (its head finds none), nor for a socket 1.1 in wide | backhead/injector overflow cam lever#0, backhead/injector overflow valve dome#0 |
| bm_fit.injector_right | backhead/injector starting lever pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/injector spindle crosshead#0, backhead/injector steam spindle#0, backhead/injector starting lever pin#0 |
| bm_fit.injector_right | backhead/injector starting lever pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/injector fulcrum lug#0, backhead/injector starting lever pin#2, backhead/injector starting lever link#0 |
| bm_fit.injector_left | backhead/injector stuffing box flange nut | 1 | no room for a spanner 3.20 in across flats, 33 in long (its head finds none), nor for a socket 4.1 in wide | backhead/injector water valve stuffing box#1, backhead/injector body#1, backhead/injector water valve spindle#1 |
| bm_fit.injector_left | backhead/injector gland follower nut | 1 | no room for a spanner 2.11 in across flats, 21 in long (its head finds none), nor for a socket 2.8 in wide | backhead/injector starting lever link#1, backhead/injector starting lever link#3 |
| bm_fit.injector_left | backhead/injector dome nut | 1 | no room for a spanner 0.65 in across flats, 7 in long (its head finds none), nor for a socket 1.1 in wide | backhead/injector overflow cam lever#1, backhead/injector overflow valve dome#1 |
| bm_fit.injector_left | backhead/injector starting lever pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/injector spindle crosshead#1, backhead/injector starting lever pin#1, backhead/injector steam spindle#1 |
| bm_fit.injector_left | backhead/injector starting lever pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/injector fulcrum lug#1, backhead/injector starting lever pin#3, backhead/injector starting lever link#1 |
| rv_gear.bearings | backhead/bottom slide screw | 4 | no room for the screwdriver, 0.7 in wide and 8 in long | backhead/reverse screw#0, backhead/reverse gear top slide#0, backhead/reverse gear bottom slide#0 |
| rv_gear.wheel | backhead/reversing wheel bolt | 4 | no room for a spanner 0.95 in across flats, 10 in long (its head finds none), nor for a socket 1.5 in wide | backhead/reversing wheel#0 |
| rv_gear.wheel | backhead/reverse wheel nut | 1 | no room for a spanner 1.98 in across flats, 20 in long (its handle finds none), nor for a socket 2.7 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | backhead/reversing wheel rim#0, backhead/reversing wheel handle pin#0, backhead/reversing wheel handle#0 |
| rv_gear.wheel | backhead/latch lever pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/reverse ratchet wheel#0, backhead/reverse gear top slide#0 |
| er_mount.shaker_bench | backhead/shaker shaft cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; something stands between the straight leg and the spread one | backhead/shaker shaft#0 |
| er_mount.engineers_valve | backhead/engineer's brake valve bolt | 2 | no room for a spanner 0.96 in across flats, 10 in long (its head finds none), nor for a socket 1.5 in wide | backhead/engineer's brake valve cap#0, backhead/engineer's brake valve notched quadrant#0 |
| er_mount.engineers_valve | backhead/engineer's brake valve bolt nut | 4 | no room for a spanner 0.96 in across flats, 10 in long (its head finds none), nor for a socket 1.5 in wide | backhead/engineer's brake valve pipe bracket#0, backhead/engineer's brake valve gasket#0 |
| er_mount.independent_valve | backhead/independent brake valve bolt | 2 | no room for a spanner 0.77 in across flats, 8 in long (its head finds none), nor for a socket 1.3 in wide | backhead/independent brake valve notched quadrant#0, backhead/independent brake valve cap#0 |
| er_mount.independent_valve | backhead/independent brake valve bolt nut | 4 | no room for a spanner 0.77 in across flats, 8 in long (its head finds none), nor for a socket 1.3 in wide | backhead/independent brake valve pipe bracket#0, backhead/independent brake valve gasket#0 |
| er_mount.supply_valve | backhead/brake reducing valve bolt | 4 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | backhead/brake reducing valve body#0 |
| barrel.wrapper_rivets | firebox/roof seam strap edge rivet | 3 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/side seam inside strap#1 |
| barrel.wrapper_rivets | firebox/throat flange rivet | 6 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long; no room for what holds against it, 2.1 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/throat flange rivet#0 |
| barrel.wrapper_rivets | firebox/throat flange rivet | 21 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/throat flange rivet#3 |
| barrel.wrapper_rivets | firebox/throat flange rivet | 1 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long | firebox/left side sheet#0, firebox/throat flange rivet#8 |
| barrel.wrapper_rivets | firebox/throat flange rivet | 20 | no room for what holds against it, 2.1 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/throat flange rivet#14 |
| barrel.wrapper_rivets | firebox/hip seam rivet | 16 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | boiler/dome course, upper sheet#0 |
| barrel.gusset_rivets | boiler/roof gusset angle rivet | 28 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/dome course, upper sheet#0 |
| barrel.gusset_rivets | boiler/roof gusset shell rivet | 36 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/roof gusset angle rivet#4 |
| bm_fit.hanger_rivets | boiler/dry pipe hanger rivet | 10 | no room for what holds against it, 2.1 in wide and 4 in long; no room for the tool that makes the end, 2.1 in wide and 20.25 in long | boiler/dome course, upper sheet#0, boiler/dry pipe hanger#0 |
| bm_fit.hanger_rivets | boiler/dry pipe hanger rivet | 6 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long | boiler/dry pipe hanger#1 |
| bm_fit.hanger_rivets | boiler/feed pipe hanger rivet | 7 | no room for what holds against it, 2.0 in wide and 4 in long | boiler/feed pipe hanger#0 |
| bm_fit.crank | boiler/throttle stem pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | boiler/throttle stem jaw#0, boiler/bell crank bracket#1 |
| brake_parts.upright | brakes/brake cylinder head bolt nut | 5 | no room for a spanner 0.97 in across flats, 10 in long (its head finds none), nor for a socket 1.5 in wide | brakes/brake cylinder barrel#0 |
| brake_parts.hanger_front_right | brakes/head balance bolt | 1 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | brakes/driver brake head#3, brakes/driver brake hanger#2 |
| brake_parts.hanger_middle_right | brakes/head balance bolt | 1 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | brakes/driver brake head#4, brakes/driver brake hanger#3 |
| brake_parts.hanger_rear_right | brakes/head balance bolt | 1 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | brakes/driver brake head#5 |
| pump.air_end_1 | brakes/air gland nut | 1 | no room for a spanner 3.60 in across flats, 36 in long (its head finds none), nor for a socket 4.5 in wide | brakes/centre piece#0 |
| pump.air_end_4 | brakes/air gland nut | 1 | no room for a spanner 3.60 in across flats, 36 in long (its head finds none), nor for a socket 4.5 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | brakes/centre piece#0 |
| pump.steam_end | brakes/centre piece bolt nut | 1 | no room for a spanner 0.97 in across flats, 10 in long (its head finds none), nor for a socket 1.5 in wide | brakes/centre piece#0, brakes/steam stuffing box#0, brakes/piston rod#0 |
| pump.air_end_8 | brakes/main valve cap screw | 6 | no room for a spanner 0.59 in across flats, 6 in long (its head finds none), nor for a socket 1.1 in wide | brakes/main valve chest cap#0 |
| brake_parts.pump_bracket | brakes/pump bolt | 4 | no room for a spanner 1.81 in across flats, 18 in long (its head finds none), nor for a socket 2.9 in wide | brakes/pump bracket#0 |
| cab_made.sheets | cab/back sheet angle rivet | 8 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long | cab/back window frame#0 |
| cab_made.sheets | cab/side sheet rivet | 9 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/front cab sheet, lower right#0, cab/boiler opening angle ring#0, cab/boiler opening packing strip#0 |
| cab_made.sheets | cab/side sheet rivet | 6 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/boiler opening angle ring#0, cab/front cab sheet, lower right#0, cab/boiler opening packing strip#0 |
| cab_made.sheets | cab/side sheet rivet | 7 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/reverse gear opening angle#0 |
| cab_made.sheets | cab/side sheet rivet | 10 | no room for the tool that makes the end, 1.7 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/boiler opening angle ring#0 |
| cab_made.sheets | cab/side sheet rivet | 11 | no room for the tool that makes the end, 1.7 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/boiler opening angle ring#0, cab/front cab sheet, lower left#0, cab/boiler opening packing strip#0 |
| cab_made.sheets | cab/side sheet rivet | 1 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/boiler opening angle ring#0 |
| cab_made.sheets | cab/front sheet seam rivet | 2 | no room for what holds against it, 1.7 in wide and 4 in long | cab/front sheet arch angle#0 |
| cab_made.sheets | cab/front corner rivet | 44 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | cab/side sheet rivet#74, cab/side sheet rivet#77, cab/side sheet rivet#76 |
| cab_made.sheets | cab/front arch rivet | 2 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/front cab sheet, lower right#0 |
| cab_made.sheets | cab/reverse gear opening rivet | 6 | no room for what holds against it, 1.7 in wide and 4 in long | cab/reverse gear opening angle#0 |
| cab_made.sheets | cab/corner bracket rivet | 2 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/cab side sheet, upper#0 |
| cab_made.sheets | cab/corner bracket rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | cab/back top corner bracket#0, cab/side sheet packing strip#0, cab/cab side sheet, upper#0 |
| cab_made.sheets | cab/corner bracket rivet | 3 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long | cab/back top corner bracket#0 |
| cab_made.sheets | cab/corner bracket rivet | 2 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/cab side sheet, upper#1 |
| cab_made.sheets | cab/corner bracket rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | cab/back top corner bracket#1, cab/side sheet packing strip#1, cab/cab side sheet, upper#1 |
| cab_made.sheets | cab/corner bracket rivet | 3 | no room for the tool that makes the end, 1.7 in wide and 22.25 in long | cab/back top corner bracket#1 |
| cab_made.roof | cab/roof lap rivet | 2 | no room for what holds against it, 1.7 in wide and 4 in long | cab/eaves angle, overhang#0 |
| cab_made.roof | cab/roof lap rivet | 10 | no room for what holds against it, 1.7 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/eaves angle, overhang#0 |
| cab_made.roof | cab/roof lap rivet | 5 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long | cab/rain gutter#0 |
| cab_made.roof | cab/roof lap rivet | 3 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/rain gutter#0 |
| cab_made.roof | cab/roof crown seam rivet | 4 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/back sheet lower angle#0, cab/back sheet angle rivet#6 |
| cab_made.roof | cab/roof edge rivet | 2 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long | cab/rain gutter#0 |
| cab_made.roof | cab/roof edge rivet | 18 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/front cab sheet, lower right#0, cab/front sheet arch angle#0, cab/side top angle#0 |
| cab_made.roof | cab/roof edge rivet | 2 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long; no room for what holds against it, 1.7 in wide and 4 in long | cab/rain gutter#0, cab/front sheet arch angle#0, cab/front cab sheet, upper right#0 |
| cab_made.roof | cab/roof edge rivet | 34 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/front cab sheet, upper right#0, cab/boiler opening angle ring#0, cab/front sheet arch angle#0 |
| cab_made.roof | cab/roof eaves rivet | 2 | no room for the tool that makes the end, 1.7 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/roof sheet, right, no. 2 from the back#0 |
| cab_made.roof | cab/roof eaves rivet | 40 | no room for what holds against it, 1.7 in wide and 4 in long | cab/cab side sheet, upper#0, cab/side top packing strip#0, cab/back corner post, angle iron#0 |
| cab_made.roof | cab/gutter rivet | 2 | no room for what holds against it, 1.4 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/roof sheet, right, no. 1 from the back#0 |
| cab_made.roof | cab/gutter rivet | 1 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/front sheet arch angle#0, cab/roof edge half-round#0, cab/front cab sheet, lower right#0 |
| cab_made.roof | cab/gutter rivet | 1 | no room for the tool that makes the end, 1.4 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/boiler opening angle ring#0, cab/front sheet arch angle#0, cab/roof edge half-round#0 |
| cab_made.roof | cab/hatch coaming rivet | 22 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/hatch cover#0 |
| cab_made.roof | cab/hatch runner rivet | 30 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/hatch cover#0 |
| cab_made.roof | cab/hatch runner rivet | 2 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/back cab sheet, right#0, cab/back sheet lower angle#0, cab/back sheet angle rivet#10 |
| cab_made.roof | cab/hatch cover rivet | 6 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long | cab/hatch coaming, side#0, cab/hatch runner#0, cab/roof sheet, crown, no. 3 from the back#0 |
| cab_made.roof | cab/hatch cover rivet | 30 | no room for what holds against it, 1.5 in wide and 4 in long | cab/hatch cover stiffener, angle iron#0 |
| cab_made.posts | cab/lining screw | 86 | no room for the screwdriver, 0.5 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/carline foot#0 |
| cab_made.posts | cab/carline foot rivet | 21 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/carline foot#2, cab/roof carline, tee iron#1, cab/roof lining board#1 |
| cab_made.posts | cab/carline foot rivet | 24 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/carline foot#3, cab/roof carline, tee iron#1, cab/roof lining board#48 |
| cab_made.posts | cab/carline foot rivet | 3 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/roof lining board#1, cab/roof lining board#2, cab/roof lining board#0 |
| cab_made.posts | cab/carline foot rivet | 3 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long; no room for what holds against it, 1.5 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/carline foot#14, cab/roof carline, tee iron#9, cab/carline foot rivet#42 |
| cab_made.posts | cab/carline foot rivet | 3 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long; no room for what holds against it, 1.5 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/carline foot#15, cab/roof carline, tee iron#8, cab/carline foot rivet#45 |
| cab_made.posts | cab/carline foot bolt | 12 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | cab/carline foot#6 |
| cab_made.windows | cab/window frame screw | 8 | no room for the screwdriver, 0.5 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/wind wing frame#0, cab/wind wing glass#0 |
| cab_made.windows | cab/sash guide screw | 12 | no room for the screwdriver, 0.3 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/sash stile#4, cab/sash corner plate#2, cab/sash stile#0 |
| cab_made.windows | cab/catch screw | 2 | no room for the screwdriver, 0.3 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/sash catch lever#0 |
| cab_made.windows | cab/arm rest tack | 64 | no room for the hammer, 1.0 in wide and 6 in long | cab/arm rest board#0 |
| cab_made.windows | cab/front door hinge screw | 6 | no room for the screwdriver, 0.3 in wide and 8 in long | cab/wainscot board ahead of the window#12, cab/wainscot board ahead of the window#13, cab/wainscot board ahead of the window#14 |
| cab_made.fittings | cab/fire iron hook rivet | 3 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cab/roof carline, tee iron#2, cab/roof lining board#8, cab/roof lining board#43 |
| valve_guide.right_4 | cylinders/guide liner bolt | 1 | no room for a spanner 1.02 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | cylinders/liner of the valve crosshead guide#0, cylinders/back valve chest cover#0 |
| valve_guide.right_5 | cylinders/guide liner bolt | 1 | no room for a spanner 1.02 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | cylinders/liner of the valve crosshead guide#2, cylinders/back valve chest cover#0 |
| valve_guide.left_4 | cylinders/guide liner bolt | 1 | no room for a spanner 1.02 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | cylinders/liner of the valve crosshead guide#1, cylinders/back valve chest cover#1 |
| valve_guide.left_5 | cylinders/guide liner bolt | 1 | no room for a spanner 1.02 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | cylinders/liner of the valve crosshead guide#3, cylinders/back valve chest cover#1 |
| pistons.right_head | cylinders/piston nut lock pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | cylinders/piston nut#0 |
| pistons.left_head | cylinders/piston nut lock pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | cylinders/piston nut#1 |
| fg_cylinders.cock_air_1 | cylinders/cock air cylinder tap bolt | 1 | no room for a spanner 0.87 in across flats, 9 in long (its handle finds none), nor for a socket 1.4 in wide | cylinders/half-saddle cylinder casting#0, cylinders/cock air cylinder#0, cylinders/cock air cylinder cover#0 |
| boxes.front_right_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#0, drivers/grease follower plate#0 |
| boxes.front_left_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#3, drivers/grease follower plate#3 |
| boxes.main_right_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#1, drivers/grease follower plate#1 |
| boxes.main_left_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#4, drivers/grease follower plate#4 |
| boxes.rear_right_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#2, drivers/grease follower plate#2 |
| boxes.rear_left_grease | drivers/indicator rod cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | drivers/cellar, cast iron#5, drivers/grease follower plate#5 |
| firebox.box_rivets | firebox/crown seam rivet | 25 | no room for what holds against it, 2.0 in wide and 4 in long; no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/crown sheet#0, firebox/left inner side sheet#0 |
| firebox.box_rivets | firebox/crown seam rivet | 73 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for what holds against it, 2.0 in wide and 4 in long | firebox/crown sheet#0, firebox/right inner side sheet#0 |
| firebox.box_rivets | firebox/door sheet flange rivet | 26 | no room for what holds against it, 2.0 in wide and 4 in long | firebox/crown sheet#0 |
| firebox.box_rivets | firebox/inner throat flange rivet | 2 | no room for what holds against it, 2.0 in wide and 4 in long | firebox/left inner side sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 44 | no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 1 | no room for what holds against it, 2.0 in wide and 4 in long; no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/combustion chamber sheet#0, firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 30 | no room for the hand behind it, 4.0 in wide and 22.25 in long | firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 1 | no room for what holds against it, 2.0 in wide and 4 in long; no room for the tool that makes the end, 2.0 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | firebox/combustion chamber sheet#0, firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 7 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 7 | no room for the tool that makes the end, 2.0 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | firebox/back tube sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 1 | no room for the hand behind it, 4.0 in wide and 18.25 in long; no room for what holds against it, 2.0 in wide and 4 in long | firebox/back tube sheet#0, firebox/crown sheet#0 |
| firebox.box_rivets | firebox/tube sheet flange rivet | 1 | no room for the tool that makes the end, 2.0 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long; no room for what holds against it, 2.0 in wide and 4 in long | firebox/back tube sheet#0, firebox/crown sheet#0 |
| bm_fit.throttle_rod_pin | boiler/throttle rod pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | boiler/throttle rod jaw#0 |
| back_head.liner_rivets | firebox/back head liner rivet | 2 | no room for what holds against it, 2.0 in wide and 4 in long | firebox/back head sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 47 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long; no room for the hand behind it, 4.0 in wide and 20.25 in long; no room for what holds against it, 2.1 in wide and 4 in long | firebox/door sheet#0, firebox/left side sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 9 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long; no room for the hand behind it, 4.0 in wide and 20.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/door sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 2 | no room for the hand behind it, 4.0 in wide and 20.25 in long; no room for what holds against it, 2.1 in wide and 4 in long | firebox/door sheet#0, firebox/left side sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 3 | no room for what holds against it, 2.1 in wide and 4 in long | firebox/left side sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 8 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long | firebox/back head sheet#0 |
| firebox.back_rivets | firebox/back head flange rivet | 1 | no room for the tool that makes the end, 2.1 in wide and 20.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/throttle rod#0 |
| firebox.back_rivets | firebox/mud ring rivet | 28 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/door sheet#0 |
| firebox.back_rivets | firebox/mud ring rivet | 2 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/inner throat sheet#0, firebox/mud ring#0 |
| firebox.braces_back_foot_rivets | firebox/long stay crowfoot rivet | 10 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/long stay crowfoot#0 |
| firebox.braces_back_foot_rivets | firebox/long stay crowfoot rivet | 10 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/long stay crowfoot#2, firebox/crown sheet#0 |
| firebox.braces_back_foot_rivets | firebox/side brace crowfoot rivet | 20 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | firebox/side brace crowfoot#0, firebox/left inner side sheet#0, firebox/crown sheet#0 |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 9 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/long stay#0 |
| firebox.braces_back_pins | firebox/long stay gusset pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/long stay#2 |
| firebox.braces_back_pins | firebox/brace pin cotter | 5 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/long stay crowfoot#2 |
| firebox.braces_back_pins | firebox/brace pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/long stay crowfoot#5 |
| firebox.braces_back_rivets | firebox/side brace palm rivet | 11 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/crown sheet#0, firebox/left inner side sheet#0 |
| firebox.braces_back_rivets | firebox/side brace palm rivet | 9 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/left side sheet#0 |
| bm_fit.blow_off | boiler/blow-off cock nut | 4 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/blow-off cock body#0 |
| bm_fit.blow_off | boiler/blow-off cock gland stud | 8 | no room for the stud box, 0.8 in wide and 6 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/throat sheet#0, firebox/inner throat sheet#0 |
| bm_fit.blow_off | boiler/blow-off cock gland nut | 8 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | boiler/blow-off cock gland#0 |
| stays.bolts | firebox/staybolt | 27 | no room for the tool that makes the end, 2.0 in wide and 18 in long; no room for what holds against it, 2.0 in wide and 8 in long | firebox/inner throat sheet#0 |
| stays.bolts | firebox/staybolt, painted head | 54 | no room for the tool that makes the end, 2.0 in wide and 18 in long; no room for what holds against it, 2.0 in wide and 8 in long | firebox/inner throat flange rivet#3 |
| stays.bolts | firebox/staybolt, painted head | 2 | no room for the tool that makes the end, 2.0 in wide and 18 in long; no room for what holds against it, 2.0 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/blow-off cock gland#1, boiler/blow-off cock body#1, boiler/blow-off cock lever#1 |
| stays.bolts | firebox/staybolt, painted head | 2 | no room for the hand behind it, 4.0 in wide and 18 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/staybolt#601, firebox/right inner side sheet#0 |
| stays.flex | firebox/flexible stay body | 63 | no room for the tool that makes the end, 2.0 in wide and 18 in long | firebox/door sheet#0 |
| stays.flex | firebox/flexible stay body | 26 | no room for what holds against it, 2.0 in wide and 8 in long | firebox/door sheet flange rivet#29 |
| stays.flex | firebox/flexible stay body | 2 | no room for the hand behind it, 4.0 in wide and 18 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/staybolt, painted head#494 |
| bm_fit.throttle_rigging | backhead/throttle stuffing box flange stud | 2 | no room for the stud box, 1.5 in wide and 6 in long | backhead/throttle gland#0, backhead/throttle stuffing box#0 |
| bm_fit.throttle_rigging | backhead/fulcrum stud nut | 2 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | backhead/throttle lever fulcrum#0 |
| bm_fit.throttle_rigging | backhead/fulcrum pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/throttle lever fulcrum#0 |
| bm_fit.throttle_rigging | backhead/fulcrum pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/throttle lever fulcrum#0 |
| bm_fit.throttle_rigging | backhead/lever end cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/fulcrum link#1 |
| bm_fit.fire_door | backhead/fire door frame screw | 1 | no room for the screwdriver, 1.4 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | backhead/fire door liner#0, backhead/hinge pin#0, backhead/fire door leaf#0 |
| bm_fit.fire_door | backhead/keeper screw | 2 | no room for a spanner 0.78 in across flats, 8 in long (its head finds none), nor for a socket 1.3 in wide | backhead/latch keeper#0 |
| bm_fit.fire_door | backhead/hinge pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | backhead/hinge pin#0, backhead/fire door leaf#0, backhead/fire door frame#0 |
| bm_fit.turret | backhead/turret supply flange bolt | 6 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | backhead/turret supply flange#0 |
| bm_fit.turret | backhead/turret supply flange bolt nut | 6 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | backhead/cab turret head#0 |
| stays.cross_inner_left | firebox/cross stay nut | 2 | no room for a spanner 2.00 in across flats, 20 in long (its handle finds none), nor for a socket 2.7 in wide | firebox/side seam inside strap#1, firebox/roof sheet#0, boiler/dome course, upper sheet#0 |
| stays.cross_inner_right | firebox/cross stay nut | 2 | no room for a spanner 2.00 in across flats, 20 in long (its handle finds none), nor for a socket 2.7 in wide | firebox/side seam inside strap#0, boiler/dome course, upper sheet#0, firebox/roof sheet#0 |
| bm_fit.front_braces | firebox/brace crowfoot rivet | 14 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | firebox/brace crowfoot#0 |
| bm_fit.front_braces | firebox/brace crowfoot rivet | 2 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | boiler/dry pipe hanger#3, boiler/front ring rivet#14, firebox/brace crowfoot#0 |
| bm_fit.front_braces | firebox/brace pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | firebox/brace crowfoot#0 |
| bm_fit.front_braces | firebox/brace pin cotter | 5 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | boiler/third course sheet#0, firebox/brace crowfoot#1 |
| bm_fit.front_braces | firebox/brace pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/brace crowfoot#2 |
| bm_fit.front_braces | firebox/brace pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/brace crowfoot#3 |
| bm_fit.front_braces | firebox/brace palm rivet | 12 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/brace rod#2, firebox/fire tube#1, firebox/fire tube#0 |
| bm_fit.feed_pipe | firebox/feed pipe flange stud | 1 | no room for the stud box, 2.0 in wide and 6 in long | firebox/back head sheet#0, firebox/back head liner sheet#0 |
| bm_fit.injectors | backhead/injector bracket stud | 7 | no room for the stud box, 1.3 in wide and 6 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | backhead/injector body#0 |
| bm_fit.injectors | backhead/injector bracket nut | 8 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | backhead/injector bracket#0 |
| bm_fit.injectors | backhead/injector bracket cap screw | 2 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | backhead/injector bracket#0, backhead/injector body#0 |
| ash_pan.rivets | firebox/ash pan rivet | 2 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | firebox/ash pan corner angle, front#0, firebox/ash pan front plate#0 |
| ash_pan.rivets | firebox/ash pan rivet | 18 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/ash pan front plate#0 |
| ash_pan.rivets | firebox/ash pan rivet | 96 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for what holds against it, 1.6 in wide and 4 in long | firebox/ash pan corner angle, slope#0, firebox/ash pan wing angle#0, firebox/ash pan side plate, upper#0 |
| ash_pan.rivets | firebox/ash pan rivet | 34 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long | firebox/ash pan wing angle#0 |
| ash_pan.rivets | firebox/ash pan rivet | 6 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/ash pan front plate#0, firebox/ash pan corner angle, front#1, firebox/ash pan rivet#106 |
| fg_rigging.upright_cylinder | brakes/upright cylinder flange bolt | 2 | no room for a spanner 1.44 in across flats, 14 in long (its head finds none), nor for a socket 2.0 in wide | brakes/brake cylinder deck casting#0, brakes/brake cylinder barrel#0 |
| fg_rigging.brake_cylinders | brakes/level cylinder foot bolt nut | 1 | no room for a spanner 1.62 in across flats, 16 in long (its handle finds none), nor for a socket 2.3 in wide | brakes/brake cylinder barrel#1, frame/main frame#0, brakes/brake cylinder deck casting#0 |
| fg_cylinders.right_nuts | cylinders/cylinder frame bolt nut | 6 | no room for a spanner 2.19 in across flats, 22 in long (its head finds none), nor for a socket 2.9 in wide | cylinders/half-saddle cylinder casting#0 |
| fg_cylinders.left_nuts | cylinders/cylinder frame bolt nut | 6 | no room for a spanner 2.19 in across flats, 22 in long (its head finds none), nor for a socket 2.9 in wide | cylinders/half-saddle cylinder casting#1 |
| fg_cylinders.right_drains | cylinders/drain pipe strap bolts | 1 | no room for a spanner 0.69 in across flats, 7 in long (its handle finds none), nor for a socket 1.2 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cylinders/half-saddle cylinder casting#0, cylinders/chest drain pipe#2, cylinders/cylinder frame bolt nut#1 |
| fg_cylinders.left_drains | cylinders/drain pipe strap bolts | 1 | no room for a spanner 0.69 in across flats, 7 in long (its handle finds none), nor for a socket 1.2 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | cylinders/half-saddle cylinder casting#1, cylinders/chest drain pipe#3, cylinders/cylinder frame bolt nut#13 |
| fg_frames.deck | frame/deck casting nut | 6 | no room for a spanner 2.00 in across flats, 20 in long (its head finds none), nor for a socket 2.7 in wide | frame/rear deck casting#0 |
| fg_waist.2 | frame/waist sheet foot bolt nut | 1 | no room for a spanner 1.44 in across flats, 14 in long (its handle finds none), nor for a socket 2.0 in wide | brakes/brake cylinder barrel#0, frame/cross-tie between the drivers#1, frame/main frame#1 |
| fg_waist.2 | frame/waist sheet foot bolt nut | 6 | no room for a spanner 1.44 in across flats, 14 in long (its head finds none), nor for a socket 2.0 in wide |  |
| fg_frames.back_sheet | frame/expansion plate bracket nut | 2 | no room for a spanner 1.81 in across flats, 18 in long (its handle finds none), nor for a socket 2.5 in wide | frame/rear deck casting#0, frame/expansion plate bracket nut#0, frame/expansion plate bracket bolt#0 |
| fg_frames.back_sheet | frame/expansion plate bracket nut | 4 | no room for a spanner 1.81 in across flats, 18 in long (its head finds none), nor for a socket 2.5 in wide | frame/rear deck casting#0 |
| fg_rigging.rivet_front_right | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#18, frame/driving spring leaf#24, frame/driving spring leaf#12 |
| fg_rigging.rivet_front_left | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#21, frame/driving spring leaf#27, frame/driving spring leaf#15 |
| fg_rigging.rivet_main_right | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#19, frame/driving spring leaf#25, frame/driving spring leaf#7 |
| fg_rigging.rivet_main_left | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#22, frame/driving spring leaf#28, frame/driving spring leaf#10 |
| fg_rigging.rivet_rear_right | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#20, frame/driving spring leaf#26, frame/driving spring leaf#2 |
| fg_rigging.rivet_rear_left | frame/band rivet | 1 | no room for what holds against it, 1.7 in wide and 4 in long | frame/driving spring leaf#23, frame/driving spring leaf#29, frame/driving spring leaf#5 |
| fg_rigging.cross_levers | brakes/cross lever guide nut | 1 | no room for a spanner 1.40 in across flats, 14 in long (its head finds none), nor for a socket 2.0 in wide | brakes/brake cylinder deck casting#0 |
| fg_rigging.cross_levers | brakes/cross lever centre pin split pin | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; something stands between the straight leg and the spread one | brakes/cross lever guide#0 |
| fg_rigging.cross_levers | brakes/cross lever pin split pin | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | brakes/cross lever guide#0, brakes/cross lever rub block#1 |
| fg_rigging.loop_pins | frame/hanger loop pin cotter | 5 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | frame/spring hanger loop#1 |
| fg_rigging.loop_pins | frame/hanger loop pin cotter | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | frame/spring hanger loop#10 |
| fg_rigging.links | frame/hanger pin cotter | 2 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | frame/waist sheet#2 |
| pilot_parts.pilot | frontend/slat foot bolt nut | 9 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | frontend/pilot slat#3 |
| pilot_parts.pilot | frontend/middle rail hanger bolt | 8 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | frontend/pilot middle rail hanger#0 |
| pilot_parts.pilot | frontend/pilot bracket bolt | 6 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | frontend/pilot top rail, angle iron#0, frontend/pilot slat#20, frontend/pilot slat#21 |
| pilot_parts.pilot | frontend/back brace foot bolt | 6 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | frontend/pilot back brace#0, frontend/slat foot bolt#13, frontend/slat foot bolt nut#13 |
| pilot_parts.pilot | frontend/back tie bar bolt | 2 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | frontend/pilot slat#32 |
| pilot_parts.pilot | frontend/dummy coupling bolt nut | 2 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | frontend/pilot slat#13, frontend/pilot bottom rail#1 |
| pilot_parts.lever | frontend/collar set screw | 4 | no room for a spanner 0.57 in across flats, 6 in long (its head finds none), nor for a socket 1.0 in wide | frontend/lever stanchion on the deck#0, frontend/uncoupling lever collar#0 |
| fg_rigging.pipe_brackets | mountings/sand bracket bolt | 4 | no room for a spanner 1.02 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | mountings/sand pipe bracket, driver 1#0 |
| fg_rigging.pipe_brackets | mountings/pipe bracket bolt | 2 | no room for a spanner 1.02 in across flats, 11 in long (its handle finds none), nor for a socket 1.6 in wide | frame/rear expansion plate bracket#1, frame/rear frame#1, frame/expansion plate bracket bolt#4 |
| mountings.lamp_roof | mountings/ventilator flange rivet | 6 | no room for the tool that makes the end, 1.1 in wide and 15.75 in long; no room for what holds against it, 1.1 in wide and 4 in long | mountings/ventilator#0, mountings/case roof#0 |
| mountings.lamp_roof | mountings/ventilator flange rivet | 4 | no room for the tool that makes the end, 1.1 in wide and 15.75 in long; no room for what holds against it, 1.1 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | mountings/ventilator#0 |
| mountings.lamp_roof | mountings/ventilator cap rivet | 6 | no room for what holds against it, 1.0 in wide and 4 in long; no room for the tool that makes the end, 1.0 in wide and 15.75 in long | mountings/ventilator hood, scalloped#0, mountings/ventilator cap#0 |
| mountings.headlight | mountings/case rivet | 73 | no room for the tool that makes the end, 1.2 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | mountings/headlight case#0, mountings/case corner angle#3 |
| mountings.headlight | mountings/case rivet | 6 | no room for the tool that makes the end, 1.2 in wide and 15.75 in long | mountings/headlight case#0, mountings/case corner angle#2 |
| mountings.headlight | mountings/case rivet | 12 | no room for what holds against it, 1.2 in wide and 4 in long; no room for the tool that makes the end, 1.2 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | mountings/case foot angle#0, mountings/headlight case#0 |
| mountings.headlight | mountings/case door rivet | 3 | no room for the hand behind it, 4.0 in wide and 15.75 in long | mountings/headlight case#0 |
| mountings.headlight | mountings/slide guide rivet | 5 | no room for the tool that makes the end, 1.0 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | mountings/headlight case#0, mountings/case front angle, foot#0, mountings/case rivet#55 |
| mountings.headlight | mountings/casing rivet | 4 | no room for the tool that makes the end, 1.0 in wide and 15.75 in long; no room for what holds against it, 1.0 in wide and 4 in long | mountings/front glass casing#0, mountings/case corner angle#2 |
| mountings.headlight | mountings/casing rivet | 12 | no room for the tool that makes the end, 1.0 in wide and 15.75 in long | mountings/front glass casing#0 |
| mountings.headlight | mountings/reflector stud | 2 | no room for the stud box, 2.2 in wide and 6 in long | mountings/reflector#0 |
| mountings.headlight | mountings/font shelf rivet | 4 | no room for the tool that makes the end, 1.2 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | mountings/oil in the font#0, mountings/oil font#0, mountings/font shelf#0 |
| mountings.whistle | mountings/lever pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | mountings/whistle lever#0, mountings/whistle lever pin#0, mountings/whistle valve body#0 |
| mountings.rail_over_the_smokebox | mountings/stanchion cotter | 5 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | mountings/stanchion base#0 |
| mountings.grab_iron_left | mountings/stanchion cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | mountings/stanchion base#2 |
| mountings.grab_iron_right | mountings/stanchion cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | mountings/stanchion base#6 |
| fg_frames.yoke_plate_bolts | frame/yoke plate bolt nut | 1 | no room for a spanner 1.44 in across flats, 14 in long (its handle finds none), nor for a socket 2.0 in wide | frame/main frame#0, frame/cross casting under the guide yoke#0, rods/guide yoke#0 |
| fg_motion.yoke_bolts | rods/yoke foot bolt split pin | 3 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | frame/cross casting under the guide yoke#0 |
| fg_motion.yoke_bolts | rods/yoke foot bolt split pin | 3 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | rods/yoke foot bolt nut#1 |
| fg_motion.right_upper_bolts | rods/guide bolt | 2 | no room for a spanner 2.34 in across flats, 24 in long (its head finds none), nor for a socket 3.1 in wide | rods/upper guide bar#0 |
| fg_motion.right_upper_bolts | rods/guide bolt split pin | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; something stands between the straight leg and the spread one | rods/guide bolt castle nut#1 |
| fg_motion.left_upper_bolts | rods/guide bolt | 2 | no room for a spanner 2.34 in across flats, 24 in long (its head finds none), nor for a socket 3.1 in wide | rods/upper guide bar#1 |
| fg_motion.left_upper_bolts | rods/guide bolt split pin | 1 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; something stands between the straight leg and the spread one | rods/guide bolt castle nut#3 |
| steam_test.valves | boiler/safety valve cap screw | 12 | no room for a spanner 0.57 in across flats, 6 in long (its head finds none), nor for a socket 1.0 in wide | boiler/safety valve cap#0 |
| lag.posts | boiler/hand rail socket screw | 20 | no room for the screwdriver, 0.5 in wide and 8 in long | boiler/hand rail post socket#0 |
| lag.posts | boiler/jacket foot angle stud | 2 | no room for the stud box, 2.0 in wide and 6 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/flexible stay cap, painted#31, firebox/flexible stay sleeve, painted#30 |
| lag.screws | boiler/jacket screw | 1 | no room for the screwdriver, 0.6 in wide and 8 in long | boiler/waist tee#5 |
| lag.screws | boiler/hip casing screw | 20 | no room for the screwdriver, 0.6 in wide and 8 in long | boiler/hip casing#0 |
| lag.band_bolts | boiler/band clamp bolt | 8 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | boiler/band clamp lug#0, boiler/jacket band#1 |
| lag.band_bolts | boiler/band clamp bolt nut | 8 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | boiler/band clamp lug#1, boiler/jacket band#0 |
| lag.band_bolts | boiler/band draw bolt | 6 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | boiler/band draw bolt ear#0, boiler/band clamp lug rivet#32, boiler/band clamp lug rivet#33 |
| superheat.studs_1 | firebox/element clamp stud | 8 | no room for the stud box, 1.5 in wide and 6 in long | firebox/element return pipe, row 1#0, firebox/element steam pipe, row 1#0 |
| superheat.clamps_1 | firebox/element clamp nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | firebox/element steam pipe, row 1#0, firebox/element return pipe, row 1#0 |
| superheat.studs_2 | firebox/element clamp stud | 8 | no room for the stud box, 1.5 in wide and 6 in long | firebox/element return pipe, row 2#0, firebox/element steam pipe, row 2#0 |
| superheat.clamps_2 | firebox/element clamp nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/element return pipe, row 2#0, firebox/element steam pipe, row 2#0 |
| superheat.clamps_3 | firebox/element clamp nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/element return pipe, row 3#0, firebox/element steam pipe, row 3#0 |
| superheat.clamps_4 | firebox/element clamp nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/element return pipe, row 4#0, firebox/element steam pipe, row 4#0 |
| superheat.clamps | firebox/element clamp nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | firebox/element return pipe, row 5#0, firebox/element steam pipe, row 5#0 |
| smokebox.drain | smokebox/lifting eye bolt | 4 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | smokebox/smokebox lifting eye#0 |
| smokebox.drain | smokebox/lifting eye bolt nut | 4 | no room for a spanner 1.25 in across flats, 12 in long (its handle finds none), nor for a socket 1.8 in wide | smokebox/smokebox shell plate#0, smokebox/front ring#0, smokebox/front ring rivet#73 |
| smokebox.drain | smokebox/cleaning hole bolt | 24 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/cleaning hole flange#0 |
| superheat.steam_pipes | smokebox/steam pipe header nut | 14 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | smokebox/steam pipe header branch#0 |
| superheat.steam_pipes | smokebox/steam pipe header nut | 2 | no room for a spanner 1.32 in across flats, 13 in long (its head finds none), nor for a socket 1.9 in wide | smokebox/steam pipe header branch#0 |
| superheat.pipe_bolts | smokebox/steam pipe flange bolt | 6 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | smokebox/steam pipe loose flange#0 |
| superheat.pipe_bolts | smokebox/steam pipe flange bolt nut | 16 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | smokebox/steam pipe header branch#0 |
| superheat.diaphragm | smokebox/diaphragm ring bolt nut | 4 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | smokebox/steam pipe header nut#15, smokebox/steam pipe header stud#11 |
| superheat.diaphragm | smokebox/collar plate bolt nut | 2 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | smokebox/diaphragm ring angle#0, smokebox/smokebox shell plate#0, smokebox/smokebox liner plate#0 |
| superheat.diaphragm | smokebox/collar plate bolt nut | 6 | no room for a spanner 0.78 in across flats, 8 in long (its head finds none), nor for a socket 1.3 in wide | smokebox/diaphragm plate, middle#0, smokebox/steam pipe header stud#8 |
| superheat.damper | smokebox/damper bushing bolt | 3 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | smokebox/damper shaft bushing#0 |
| superheat.damper | smokebox/damper bushing bolt nut | 2 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | smokebox/diaphragm plate, wing#0, smokebox/diaphragm foot angle#0 |
| superheat.damper | smokebox/damper bearing bolt | 2 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/damper shaft bearing#0 |
| superheat.damper | smokebox/damper bearing bolt nut | 4 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/diaphragm ring angle#0, boiler/front ring#0, smokebox/smokebox liner plate#0 |
| superheat.damper_cylinder | smokebox/damper cylinder bracket bolt nut | 1 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/smokebox liner plate#0 |
| superheat.damper_cylinder | smokebox/damper cylinder clamp bolt nut | 2 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | smokebox/damper cylinder#0, smokebox/damper cylinder clamp#0, smokebox/damper piston#0 |
| superheat.damper_cylinder | smokebox/damper clevis cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | smokebox/damper rod clevis#0 |
| front.door | smokebox/hinge strap bolt nut | 2 | no room for a spanner 1.06 in across flats, 11 in long (its handle finds none), nor for a socket 1.6 in wide. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | smokebox/smokebox door, pressed#0, smokebox/smokebox front, pressed plate#0, smokebox/door ring#0 |
| front.door | smokebox/hinge strap bolt nut | 4 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/smokebox door, pressed#0 |
| front.door | smokebox/door hinge pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | smokebox/smokebox door, pressed#0 |
| front.door | smokebox/number plate tap bolt | 3 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | smokebox/smokebox door, pressed#0 |
| tender_parts.water_leg_right | tender/leg slant sheet rivet | 13 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long | tender/leg corner angle#1 |
| tender_parts.water_leg_left | tender/leg slant sheet rivet | 1 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/closet floor#0 |
| tender_parts.water_leg_left | tender/leg slant sheet rivet | 1 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/closet shelf#0 |
| tender_parts.water_leg_left | tender/leg slant sheet rivet | 13 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long | tender/leg corner angle#3 |
| tender_parts.water_leg_left | tender/leg inner sheet rivet | 2 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/closet floor#0 |
| tender_parts.water_leg_left | tender/water leg rivet | 8 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/water leg sheet round the front corner#1, tender/leg top angle#1, tender/leg seam strap#1 |
| tender_parts.water_leg_left | tender/water leg rivet | 2 | no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/leg top angle#1 |
| tender_parts.water_leg_left | tender/water leg rivet, level of the closet floor | 2 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg inner sheet#1, tender/closet floor#0 |
| tender_parts.water_leg_left | tender/water leg rivet, level of the closet floor | 3 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/leg inner sheet#1, tender/leg seam strap#1, tender/water leg sheet round the front corner#1 |
| tender_parts.water_leg_left | tender/water leg rivet, level of the closet floor | 2 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/closet floor#0 |
| tender_parts.manhole_curb | tender/manhole curb rivet | 5 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long | tender/manhole curb#0 |
| tender_build.tank_bottom | tender/tank bottom rivet | 24 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/water bottom front angle#1 |
| tender_build.tank_braces | tender/frame foot rivet | 22 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/corner brace plate, foot#0 |
| tender_build.tank_braces | tender/swash plate rivet | 4 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long | tender/corner brace plate, top#2 |
| tender_build.tank_braces | tender/lengthwise swash rivet | 38 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate#0, tender/swash plate upright#4, tender/diagonal brace#2 |
| tender_build.tank_braces | tender/upright brace rivet | 6 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, middle#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot | 97 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, rear#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot | 9 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/frame foot angle#0, tender/corner brace plate, foot#0, tender/gusset rivet#5 |
| tender_build.tank_sides | tender/side sheet rivet, foot | 91 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, rear#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot | 10 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/frame foot angle#0, tender/corner brace plate, foot#1, tender/gusset rivet#31 |
| tender_build.tank_sides | tender/back sheet rivet | 29 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, rear#0 |
| tender_build.tank_sides | tender/corner rivet | 4 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, rear#0 |
| tender_build.tank_sides | tender/corner rivet | 4 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, rear#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame | 7 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/corner brace plate, foot#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame | 2 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/lengthwise swash plate#2, tender/swash plate upright#2, tender/swash plate#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame | 4 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/lengthwise swash post#2 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, low head | 17 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/diagonal brace, crossing#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, low head | 14 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/diagonal brace, crossing#1 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, low head | 8 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate hole ring#0, tender/swash ring rivet#2, tender/swash ring rivet#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, low head | 10 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate upright#2, tender/lengthwise swash plate#2, tender/swash plate hole ring#8 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, countersunk | 6 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate rivet#53, tender/swash plate#0 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, countersunk | 6 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate upright#2, tender/lengthwise swash plate#2, tender/lengthwise swash rivet#37 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, countersunk | 2 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/diagonal brace#4 |
| tender_build.tank_sides | tender/side sheet rivet, cross frame, countersunk | 3 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/diagonal brace#5, tender/lengthwise swash post#2, tender/crossing rivet#5 |
| tender_build.tank_sides | tender/water bottom front rivet | 24 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, front#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg, low head | 12 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long | tender/leg slant sheet#0, tender/leg corner angle#1, tender/leg slant sheet rivet#15 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg, low head | 12 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long | tender/leg slant sheet#1, tender/leg corner angle#3, tender/leg slant sheet rivet#43 |
| tender_build.tank_sides | tender/side seam rivet | 2 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank valve strainer#0 |
| tender_build.tank_sides | tender/side seam rivet | 2 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank valve strainer#1 |
| tender_build.tank_sides | tender/side seam rivet | 3 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg inner sheet#1, tender/leg corner angle#2 |
| tender_build.tank_sides | tender/side seam rivet, countersunk | 11 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg inner sheet#1, tender/closet floor#0, tender/leg corner angle#2 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg | 2 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/foot sheet over the water bottom#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg | 1 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/foot sheet over the water bottom#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg | 1 | no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/foot sheet over the water bottom#0, tender/water leg sheet round the front corner#1 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg, countersunk | 3 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/foot sheet over the water bottom#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot sheet and leg, countersunk | 3 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/water leg sheet round the front corner#1, tender/foot sheet over the water bottom#0 |
| tender_build.tank_sides | tender/side sheet rivet, foot | 5 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/water leg sheet round the front corner#1, tender/tank bottom sheet, front#0 |
| tender_build.tank_sides | tender/water leg rivet | 10 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, front#0 |
| tender_build.tank_sides | tender/water leg rivet | 1 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for what holds against it, 1.8 in wide and 4 in long | tender/water leg rivet#7 |
| tender_build.tank_sides | tender/water leg rivet | 2 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/leg foot angle#1, tender/water leg sheet round the front corner#1, tender/tank bottom sheet, front#0 |
| tender_build.tank_sides | tender/water leg rivet | 8 | no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, front#0 |
| tender_build.tank_sides | tender/water leg rivet | 1 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for what holds against it, 1.8 in wide and 4 in long | tender/water leg rivet#21 |
| tender_build.tank_top | tender/top sheet rivet | 136 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/side butt strap, rear#0, tender/tank back sheet with its rounded corners#0, tender/side seam rivet, low head#40 |
| tender_build.tank_top | tender/top sheet rivet | 28 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/frame side angle#0, tender/gusset rivet#10, tender/gusset rivet#9 |
| tender_build.tank_top | tender/top sheet rivet | 2 | no room for what holds against it, 1.6 in wide and 4 in long | tender/corner brace plate, top#4, tender/frame side angle#4 |
| tender_build.tank_top | tender/top sheet rivet | 2 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate hole ring#4, tender/swash ring rivet#27 |
| tender_build.tank_top | tender/foot sheet rivet | 32 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank bottom sheet, front#0, tender/tank screen angle#0, tender/tank screen angle rivet#0 |
| tender_build.tank_top | tender/slope sheet lap rivet | 14 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/corner brace plate, top#6 |
| tender_build.tank_top | tender/slope sheet lap rivet | 20 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate hole ring#13, tender/corner brace plate, top#6, tender/swash plate#1 |
| tender_build.tank_top | tender/slope sheet lap rivet | 2 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate hole ring#16, tender/swash ring rivet#91 |
| tender_build.tank_top | tender/slope angle rivet | 14 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/tank side sheet, front#0 |
| tender_build.tank_top | tender/slope angle rivet | 28 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/cross tie#9, tender/cross tie bolt#36, tender/side stiffening angle#2 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 2 | no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/coal back stiffener#2 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 1 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long | tender/coal back plate#0, tender/coal back stiffener#2, tender/coal back rivet#46 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 2 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg slant sheet#0 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 1 | no room for the tool that makes the end, 1.8 in wide and 18.25 in long; no room for the hand behind it, 4.0 in wide and 18.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg slant sheet#0 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 3 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/coal back step#2 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 1 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tender/coal back plate#0, tender/coal back step#2, tender/coal back stiffener#3 |
| tender_build.tank_top | tender/side sheet rivet, coping lap | 2 | no room for the tool that makes the end, 1.8 in wide and 22.25 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/leg slant sheet#1 |
| tender_build.tank_top | tender/scoop bonnet rivet | 7 | no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate#1, tender/swash ring rivet#90 |
| tender_build.tank_top | tender/scoop bonnet rivet | 2 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/swash plate upright#9, tender/swash plate#1, tender/swash plate rivet#69 |
| tender_build.fittings | tender/lid hinge strap rivet | 4 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/manhole curb#0 |
| tender_build.fittings | tender/lid hinge pin cotter | 4 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/lid hinge lug#1 |
| tender_build.fittings | tender/lid hinge pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/lid hinge lug#9, tender/manhole lid, side, thrown open#0 |
| tender_build.fittings | tender/lid hinge lug rivet | 12 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | tender/manhole curb angle, upright leg#0, tender/tank top sheet, rear#0 |
| tender_build.fittings | tender/lid hinge lug rivet | 12 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long; no room for what holds against it, 1.6 in wide and 4 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/lid hinge lug rivet#0, tender/tank top sheet, rear#0 |
| tender_build.fittings | tender/strainer hanger rivet | 6 | no room for what holds against it, 1.6 in wide and 4 in long | tender/manhole curb angle, upright leg#0, tender/tank top sheet, rear#0 |
| tender_build.fittings | tender/closet hinge rivet | 2 | no room for what holds against it, 1.6 in wide and 4 in long | tender/closet shelf#0 |
| tender_build.fittings | tender/door latch screw | 2 | no room for the screwdriver, 0.6 in wide and 8 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tender/door latch handle#0 |
| tender_build.fittings | tender/scoop valve cover bolt | 6 | no room for a spanner 0.72 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | tender/scoop valve cover#0 |
| tender_build.fittings | tender/scoop valve bracket bolt | 4 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | tender/scoop valve body#0, tender/scoop valve bracket#0, tender/coal board slide rivet#20 |
| tender_build.fittings | tender/scoop pipe strap bolt | 12 | no room for a spanner 0.69 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | tender/scoop pipe pipe strap#0, tender/scoop valve air pipe#0 |
| tender_build.fittings | tender/tool box rivet | 7 | no room for what holds against it, 1.4 in wide and 4 in long | tender/tool box body#0 |
| tender_build.fittings | tender/tool box rivet | 4 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for what holds against it, 1.4 in wide and 4 in long | tender/manhole curb#0, tender/manhole curb angle, upright leg#0, tender/manhole curb rivet#74 |
| tender_build.fittings | tender/tool box rivet | 1 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long; no room for what holds against it, 1.4 in wide and 4 in long | tender/manhole lid, side#0, tender/lid stiffening angle#0, tender/tool box body#0 |
| tender_build.irons | tender/ladder bolt nut | 2 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | tender/back stiffening angle#0 |
| tender_build.irons | tender/ladder bolt, coping nut | 2 | no room for a spanner 0.87 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | tender/coping sheet#1, tender/coping angle inside, back#0 |
| tender_build.irons | tender/tank step bolt | 4 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | tender/tank step foot#0 |
| tender_build.irons | tender/marker bracket bolt | 4 | no room for a spanner 0.88 in across flats, 9 in long (its head finds none), nor for a socket 1.4 in wide | tender/marker bracket#0 |
| tender_build.irons | tender/lamp bracket bolt | 2 | no room for a spanner 1.06 in across flats, 11 in long (its head finds none), nor for a socket 1.6 in wide | tender/lamp bracket on the back#0 |
| tender_build.irons | tender/hose hook screw | 2 | no room for a spanner 0.72 in across flats, 7 in long (its head finds none), nor for a socket 1.2 in wide | tender/hose hook foot#0, tender/hose hook#0 |
| trucks.t1_boxes | tendertrucks/hinge pin cotter | 3 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/journal box#0 |
| trucks.t1_boxes | tendertrucks/hinge pin cotter | 1 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/journal box#4, tendertrucks/journal box lid#7 |
| trucks.t1_boxes | tendertrucks/lid spring rivet | 6 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/tender axle#1, tendertrucks/journal brass#0, tendertrucks/journal brass lining#0 |
| trucks.t1_frame | tendertrucks/liner rivet | 8 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | tendertrucks/truck side frame#0, tendertrucks/pedestal liner#1 |
| trucks.t1_frame | tendertrucks/liner rivet | 2 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tendertrucks/truck side frame#2, tendertrucks/pedestal liner#9 |
| trucks.t1_frame | tendertrucks/liner rivet | 6 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long | tendertrucks/truck side frame#2, tendertrucks/pedestal liner#9 |
| trucks.t1_frame | tendertrucks/column bolt nut | 8 | no room for a spanner 1.62 in across flats, 16 in long (its head finds none), nor for a socket 2.3 in wide | tendertrucks/truck transom#0 |
| trucks.t1_frame | tendertrucks/column bolt lock nut | 8 | no room for a spanner 1.62 in across flats, 16 in long (its head finds none), nor for a socket 2.3 in wide | tendertrucks/truck transom#0 |
| trucks.t1_bolster | tendertrucks/centre plate rivet | 4 | no room for the tool that makes the end, 2.2 in wide and 20.25 in long | tendertrucks/truck bolster#0 |
| trucks.t1_bolster | tendertrucks/side bearing rivet | 4 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | tendertrucks/side bearing wear plate#0 |
| trucks.t1_bolster | tendertrucks/side bearing rivet | 4 | no room for the tool that makes the end, 2.0 in wide and 22.25 in long | tendertrucks/side bearing wear plate#2 |
| trucks.t1_bolster | tendertrucks/chafing plate rivet | 8 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | tendertrucks/truck bolster#0, tendertrucks/bolster chafing plate#1 |
| trucks.t1_bolster | tendertrucks/chafing plate rivet | 8 | no room for the tool that makes the end, 1.6 in wide and 22.25 in long | tendertrucks/truck bolster#0, tendertrucks/bolster chafing plate#5 |
| trucks.t1_swing | tendertrucks/spring plank rivet | 4 | no room for the snap and hammer: head and 3/8 in round it, 18.25 in long (or for the holder-up on the other head). TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/truck transom#0 |
| trucks.t1_swing | tendertrucks/swing link pin cotter | 4 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/truck transom#0 |
| trucks.t1_brake | tendertrucks/hanger bracket bolt nut | 8 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | tendertrucks/truck transom#0, tendertrucks/brake hanger bracket#0 |
| trucks.t1_brake | tendertrucks/hanger pin cotter | 4 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/brake hanger#0 |
| trucks.t1_brake | tendertrucks/fulcrum pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/brake beam strut#0 |
| trucks.t1_brake | tendertrucks/jaw pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/bottom rod jaw#0 |
| trucks.t1_springs | tendertrucks/yoke pin cotter | 6 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/spring yoke#0 |
| trucks.t1_springs | tendertrucks/yoke pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/rolled steel tender wheel#3, tendertrucks/spring yoke#8 |
| trucks.t2_boxes | tendertrucks/hinge pin cotter | 4 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/journal box#2 |
| trucks.t2_boxes | tendertrucks/lid spring rivet | 8 | no room for the tool that makes the end, 1.4 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/tender axle#3, tendertrucks/journal brass#2, tendertrucks/journal brass lining#2 |
| trucks.t2_frame | tendertrucks/liner rivet | 8 | no room for the tool that makes the end, 1.5 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | tendertrucks/truck side frame#1, tendertrucks/pedestal liner#5 |
| trucks.t2_frame | tendertrucks/liner rivet | 2 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long; no room for the hand behind it, 4.0 in wide and 22.25 in long | tendertrucks/truck side frame#3, tendertrucks/pedestal liner#13 |
| trucks.t2_frame | tendertrucks/liner rivet | 6 | no room for the tool that makes the end, 1.5 in wide and 22.25 in long | tendertrucks/truck side frame#3, tendertrucks/pedestal liner#13 |
| trucks.t2_frame | tendertrucks/column bolt nut | 8 | no room for a spanner 1.62 in across flats, 16 in long (its head finds none), nor for a socket 2.3 in wide | tendertrucks/truck transom#1 |
| trucks.t2_frame | tendertrucks/column bolt lock nut | 8 | no room for a spanner 1.62 in across flats, 16 in long (its head finds none), nor for a socket 2.3 in wide | tendertrucks/truck transom#1 |
| trucks.t2_bolster | tendertrucks/centre plate rivet | 4 | no room for the tool that makes the end, 2.2 in wide and 20.25 in long | tendertrucks/truck bolster#1 |
| trucks.t2_bolster | tendertrucks/side bearing rivet | 4 | no room for the tool that makes the end, 2.0 in wide and 18.25 in long | tendertrucks/side bearing wear plate#1 |
| trucks.t2_bolster | tendertrucks/side bearing rivet | 4 | no room for the tool that makes the end, 2.0 in wide and 22.25 in long | tendertrucks/side bearing wear plate#3 |
| trucks.t2_bolster | tendertrucks/chafing plate rivet | 8 | no room for the tool that makes the end, 1.6 in wide and 15.75 in long; no room for the hand behind it, 4.0 in wide and 15.75 in long | tendertrucks/truck bolster#1, tendertrucks/bolster chafing plate#3 |
| trucks.t2_bolster | tendertrucks/chafing plate rivet | 8 | no room for the tool that makes the end, 1.6 in wide and 22.25 in long | tendertrucks/truck bolster#1, tendertrucks/bolster chafing plate#7 |
| trucks.t2_swing | tendertrucks/spring plank rivet | 4 | no room for the snap and hammer: head and 3/8 in round it, 18.25 in long (or for the holder-up on the other head). TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/truck transom#1 |
| trucks.t2_swing | tendertrucks/swing link pin cotter | 4 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/truck transom#1 |
| trucks.t2_brake | tendertrucks/hanger bracket bolt nut | 7 | no room for a spanner 1.25 in across flats, 12 in long (its head finds none), nor for a socket 1.8 in wide | tendertrucks/truck transom#1, tendertrucks/brake hanger bracket#4 |
| trucks.t2_brake | tendertrucks/hanger bracket bolt nut | 1 | no room for a spanner 1.25 in across flats, 13 in long (its head finds none), nor for a socket 1.8 in wide | tendertrucks/truck transom#1, tendertrucks/brake hanger bracket#5 |
| trucks.t2_brake | tendertrucks/hanger pin cotter | 4 | no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/brake hanger#4 |
| trucks.t2_brake | tendertrucks/fulcrum pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/brake beam strut#2 |
| trucks.t2_brake | tendertrucks/jaw pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/bottom rod jaw#2 |
| trucks.t2_springs | tendertrucks/yoke pin cotter | 6 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it | tendertrucks/spring yoke#4 |
| trucks.t2_springs | tendertrucks/yoke pin cotter | 2 | no room to spread its legs: pliers or a light hammer 1 in wide and 3 long, and the hand behind it; no room to hold it by the eye: pliers or a light hammer 1 in wide and 3 long, and the hand behind it. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later | tendertrucks/rolled steel tender wheel#7, tendertrucks/spring yoke#12 |

414 more rows in proof.json.

## Backwards on the solids: meets something

None.

## Share space, no joint declared

| piece | with | places | most, cu in |
|---|---|---|---|
| backhead/lantern guard wire | backhead/lantern hood | 3 | 0.001 |
| backhead/double-heading cock handle | backhead/governor pipe from the brake valve | 1 | 0.0009 |
| brakes/brake valve branch pipe | brakes/dead engine pipe from the brake pipe | 1 | 0.0009 |
| cab/cold chisel | cab/tool box | 1 | 0.0009 |
| cab/clothes hook, long, for the lantern | cab/lantern bail | 2 | 0.0009 |
| backhead/steam gauge figures | backhead/steam gauge lettering | 1 | 0.0008 |
| backhead/air gauge figures | backhead/air gauge lettering | 1 | 0.0008 |
| backhead/floor flange | backhead/shaker bar | 1 | 0.0008 |
| backhead/brake cylinder gauge figures | backhead/brake cylinder gauge lettering | 1 | 0.0008 |
| mountings/oil pipe to the right steam chest | mountings/pipe to the stack, right side | 1 | 0.0007 |
| tendertrucks/balance spring lug | tendertrucks/dipper side bar | 2 | 0.0006 |
| tendertrucks/frog hook | tendertrucks/rerailing frog | 4 | 0.0006 |
| backhead/tallow pot | backhead/tallow pot handle | 1 | 0.0005 |
| brakes/brake pipe | frontend/bumper beam | 1 | 0.0005 |
| smokebox/cleaning hole cover chain | smokebox/cleaning hole cover chain | 2 | 0.0005 |
| brakes/pipe clip | brakes/reservoir band | 2 | 0.0004 |
| backhead/steam gauge figures | backhead/steam gauge working pressure mark | 1 | 0.0003 |
| backhead/air gauge figures | backhead/air gauge graduations | 1 | 0.0003 |
| backhead/steam gauge figures | backhead/steam gauge graduations | 1 | 0.0002 |
| backhead/steam heat gauge figures | backhead/steam heat gauge lettering | 1 | 0.0002 |
| backhead/brake cylinder gauge figures | backhead/brake cylinder gauge graduations | 1 | 0.0002 |
| brakes/hose nipple | frontend/dummy coupling | 1 | 0.0002 |
| backhead/steam gauge graduations | backhead/steam gauge working pressure mark | 1 | 0.0001 |
| backhead/steam heat gauge figures | backhead/steam heat gauge graduations | 1 | 0.0001 |

## Not judged by the test

| step | body | how many | how | reason |
|---|---|---|---|---|
| sheet_metal.sand_box | boiler/sand box skirt | 1 | bent | Thin sheet dressed and riveted together on the bench. |
| sheet_metal.sand_box | boiler/sand strainer bar | 6 | bent | Thin sheet dressed and riveted together on the bench. |
| sheet_metal.sand_box | boiler/sand box lid strap | 1 | bent | Thin sheet dressed and riveted together on the bench. |
| pump.air_end_8 | brakes/air packing ring | 8 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pump.air_end_8 | brakes/steam packing ring | 8 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pump.air_end_8 | brakes/piston ring | 4 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pump.air_end_8 | brakes/piston ring, small, air | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pump.air_end_8 | brakes/piston ring, small | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pump.air_end_8 | brakes/jacket band | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| pistons.right_rings | cylinders/piston packing ring | 2 | bent | the split ring is opened over the head |
| valves.right_body | cylinders/valve body tube | 1 | laid | welded |
| valves.right_body | cylinders/valve body flange | 2 | laid | welded |
| valves.right_body | cylinders/valve weld bead | 2 | laid | welded |
| valves.right_rings | cylinders/valve packing ring | 4 | bent | the split rings are opened over the bull ring |
| pistons.left_rings | cylinders/piston packing ring | 2 | bent | the split ring is opened over the head |
| valves.left_body | cylinders/valve body tube | 1 | laid | welded |
| valves.left_body | cylinders/valve body flange | 2 | laid | welded |
| valves.left_body | cylinders/valve weld bead | 2 | laid | welded |
| valves.left_rings | cylinders/valve packing ring | 4 | bent | the split rings are opened over the bull ring |
| press_wheels.front_right_lead | drivers/lead in the counterbalance pocket | 4 | poured | poured in as metal |
| press_wheels.front_left_lead | drivers/lead in the counterbalance pocket | 4 | poured | poured in as metal |
| boxes.front_right_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.front_right_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.front_right_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.front_left_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.front_left_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.front_left_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| press_wheels.main_right_lead | drivers/lead in the counterbalance pocket | 6 | poured | poured in as metal |
| press_wheels.main_left_lead | drivers/lead in the counterbalance pocket | 6 | poured | poured in as metal |
| boxes.main_right_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.main_right_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.main_right_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.main_left_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.main_left_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.main_left_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| press_wheels.rear_right_lead | drivers/lead in the counterbalance pocket | 4 | poured | poured in as metal |
| press_wheels.rear_left_lead | drivers/lead in the counterbalance pocket | 4 | poured | poured in as metal |
| boxes.rear_right_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.rear_right_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.rear_right_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.rear_left_brass_babbitt | drivers/babbitt strip of the crown brass | 4 | poured | poured in as metal |
| boxes.rear_left_guard_ring | drivers/dust guard felt ring | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| boxes.rear_left_guard_ring | drivers/felt ring keeper | 1 | bent | a felt ring and its thin keeper, both cut open and sprung round the axle: assumed |
| firebox.box_rivets | firebox/inner throat flange rivet | 2 | hot rivet | one end is made in place, but no shape before can be made from it: it falls into several pieces |
| firebox.braces_back | firebox/long stay crowfoot | 10 | bent | Carried in by hand through the dome and over the crown; the way is not worked out. |
| firebox.braces_back | firebox/side brace crowfoot | 10 | bent | Carried in by hand through the dome and over the crown; the way is not worked out. |
| firebox.long_stays | firebox/long stay | 10 | bent | The rods are fed in between the crown stay holes and turned in place; the way is not worked out. |
| firebox.long_stays | firebox/side brace | 10 | bent | The rods are fed in between the crown stay holes and turned in place; the way is not worked out. |
| firebox.braces_back_pins | firebox/long stay pin | 10 | bent | Small pieces put in by hand; the reach of the hand is not worked out. |
| firebox.braces_back_pins | firebox/long stay gusset pin | 10 | bent | Small pieces put in by hand; the reach of the hand is not worked out. |
| firebox.braces_back_pins | firebox/side brace pin | 10 | bent | Small pieces put in by hand; the reach of the hand is not worked out. |
| tubes.flues | firebox/fire tube | 237 | bent | The beads are formed after the tube is in place, so the finished tube is wider at its ends than the holes it went through. The plain tube is .02 in smaller than the hole of the front sheet. |
| tubes.flues | firebox/superheater flue | 40 | bent | The beads are formed after the tube is in place, so the finished tube is wider at its ends than the holes it went through. The plain tube is .02 in smaller than the hole of the front sheet. |
| tubes.arch | firebox/arch tube | 4 | bent | The tube is turned and sprung on its way through the plug hole; its beads are formed in place. |
| tubes.arch | firebox/arch tube bead | 8 | bent | The tube is turned and sprung on its way through the plug hole; its beads are formed in place. |
| bm_fit.feed_pipe | firebox/feed pipe flange stud | 12 | bent | The long pipe is sprung between the stays as it is fed in from the dome. |
| bm_fit.feed_pipe | firebox/feed pipe flange in the back head | 2 | bent | The long pipe is sprung between the stays as it is fed in from the dome. |
| bm_fit.feed_pipe | firebox/feed pipe inside | 2 | bent | The long pipe is sprung between the stays as it is fed in from the dome. |
| bm_fit.feed_pipe | firebox/feed pipe union nut | 2 | bent | The long pipe is sprung between the stays as it is fed in from the dome. |
| bm_fit.feed_pipe | firebox/feed pipe hanger, roof | 6 | bent | The long pipe is sprung between the stays as it is fed in from the dome. |
| fg_cylinders.right_drains | cylinders/chest drain elbow | 2 | bent | bent or sprung to its place |
| fg_cylinders.right_drains | cylinders/chest drain pipe | 1 | bent | bent or sprung to its place |
| fg_cylinders.right_drains | cylinders/drain pipe pipe strap | 1 | bent | bent or sprung to its place |
| fg_cylinders.right_drains | cylinders/drain pipe strap bolts | 2 | bent | bent or sprung to its place |
| fg_cylinders.right_lagging | cylinders/lagging block | 38 | laid | soft blocks, cut to fit |
| fg_cylinders.right_jacket | cylinders/jacket end sheet | 2 | bent | bent or sprung to its place |
| fg_cylinders.right_jacket | cylinders/cylinder jacket | 1 | bent | bent or sprung to its place |
| fg_cylinders.left_drains | cylinders/chest drain elbow | 2 | bent | bent or sprung to its place |
| fg_cylinders.left_drains | cylinders/chest drain pipe | 1 | bent | bent or sprung to its place |
| fg_cylinders.left_drains | cylinders/drain pipe pipe strap | 1 | bent | bent or sprung to its place |
| fg_cylinders.left_drains | cylinders/drain pipe strap bolts | 2 | bent | bent or sprung to its place |
| fg_cylinders.left_lagging | cylinders/lagging block | 38 | laid | soft blocks, cut to fit |
| fg_cylinders.left_jacket | cylinders/jacket end sheet | 2 | bent | bent or sprung to its place |
| fg_cylinders.left_jacket | cylinders/cylinder jacket | 1 | bent | bent or sprung to its place |
| fg_rigging.key_front_right | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| fg_rigging.key_front_left | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| fg_rigging.key_main_right | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| fg_rigging.key_main_left | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| fg_rigging.key_rear_right | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| fg_rigging.key_rear_left | frame/spring band key | 1 | bent | the leaves are pressed flat for it |
| crossheads.right_tin | rods/crosshead body | 1 | poured | poured on as metal and planed |
| crossheads.right_tin | rods/tin anchor in shoe | 4 | poured | poured on as metal and planed |
| crossheads.right_tin | rods/crosshead shoe tin, top face | 1 | poured | poured on as metal and planed |
| crossheads.right_tin | rods/crosshead shoe tin, lower face | 2 | poured | poured on as metal and planed |
| crossheads.right_tin | rods/crosshead web tin | 2 | poured | poured on as metal and planed |
| rods.right_main_mark | rods/main rod | 1 | laid | marks and oil, no pieces |
| rods.right_main_wire | rods/locking wire | 1 | bent | the wire is drawn through the heads and twisted |
| crossheads.left_tin | rods/crosshead body | 1 | poured | poured on as metal and planed |
| crossheads.left_tin | rods/tin anchor in shoe | 4 | poured | poured on as metal and planed |
| crossheads.left_tin | rods/crosshead shoe tin, top face | 1 | poured | poured on as metal and planed |
| crossheads.left_tin | rods/crosshead shoe tin, lower face | 2 | poured | poured on as metal and planed |
| crossheads.left_tin | rods/crosshead web tin | 2 | poured | poured on as metal and planed |
| rods.left_main_mark | rods/main rod | 1 | laid | marks and oil, no pieces |
| rods.left_main_wire | rods/locking wire | 1 | bent | the wire is drawn through the heads and twisted |
| lag.inner | boiler/inner lagging block | 16 | bent | Soft blocks, sawn out on the spot round whatever stands there. |
| lag.inner | boiler/hip lagging block | 2 | bent | Soft blocks, sawn out on the spot round whatever stands there. |
| lag.outer | boiler/outer lagging block | 1 | bent | Soft blocks and wire, fitted on the spot. |
| lag.outer | boiler/firebox side lagging block | 10 | bent | Soft blocks and wire, fitted on the spot. |
| lag.outer | boiler/firebox roof lagging block | 4 | bent | Soft blocks and wire, fitted on the spot. |
| lag.outer | boiler/lagging wire | 12 | bent | Soft blocks and wire, fitted on the spot. |
| lag.outer | boiler/lagging end strip | 1 | bent | Soft blocks and wire, fitted on the spot. |
| lag.jacket | boiler/jacket sheet, barrel, right | 3 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/jacket sheet, barrel, left | 3 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/belly jacket sheet | 1 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/hip casing | 1 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/jacket sheet, firebox side, left | 2 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/jacket sheet, firebox side, right | 2 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/jacket sheet, firebox roof | 3 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/throat casing plate | 2 | bent | Thin sheet, sprung open to go round. |
| lag.jacket | boiler/jacket front closing ring | 1 | bent | Thin sheet, sprung open to go round. |
| lag.bands | boiler/jacket band | 4 | bent | A thin strap is bent round the boiler; its lugs are riveted to it before. |
| lag.bands | boiler/jacket band, firebox | 3 | bent | A thin strap is bent round the boiler; its lugs are riveted to it before. |
| lag.bands | boiler/band draw bolt ear | 6 | bent | A thin strap is bent round the boiler; its lugs are riveted to it before. |
| lag.dome | boiler/dome lagging stave | 1 | bent | Soft staves and wire; the casing is sprung over them. |
| lag.dome | boiler/dome lagging wire | 2 | bent | Soft staves and wire; the casing is sprung over them. |
| lag.dome | boiler/dome casing bead | 1 | bent | Soft staves and wire; the casing is sprung over them. |
| lag.dome | boiler/dome casing screw | 2 | bent | Soft staves and wire; the casing is sprung over them. |
| smokebox.drain | smokebox/lifting eye bolt | 4 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/lifting eye bolt nut | 4 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/side step rod foot | 4 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/side step rod nut | 4 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/cleaning hole bolt | 24 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/cleaning hole bolt nut | 24 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/cleaning hole cover handle | 2 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/cleaning hole cover | 2 | bent | The chain links are closed and the step rods sprung in place. |
| smokebox.drain | smokebox/cleaning hole cover chain | 8 | bent | The chain links are closed and the step rods sprung in place. |
| superheat.diaphragm | smokebox/diaphragm ring angle | 1 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm foot side bolt nut | 11 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm plate, wing | 2 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm plate, middle | 1 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm seam bolt nut | 36 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm ring bolt | 22 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm ring bolt nut | 22 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm foot bolt | 13 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm foot bolt nut | 13 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm steam pipe collar plate | 2 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/collar plate bolt | 14 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/collar plate bolt nut | 14 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.diaphragm | smokebox/diaphragm door bolt nut | 16 | bent | The plates are tilted and sprung past the front ring; the way of each is not worked out. |
| superheat.damper | smokebox/damper table foot angle | 1 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper table plate | 1 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper opening stop bar | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper stop bar bolt | 16 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper stop bar bolt nut | 16 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper box foot angle | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper box corner angle | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper box side plate | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper box side bolt | 14 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper box side bolt nut | 14 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper shaft bushing | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper bushing bolt | 4 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper bushing bolt nut | 4 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper bearing bolt | 2 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper bearing bolt nut | 4 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/superheater damper flap | 1 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper flap arm | 3 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper flap bolt | 6 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper flap bolt nut | 6 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/damper arm set screw | 3 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper | smokebox/balance weight bolt nut | 1 | bent | Plates are tilted in; the shaft is pushed through from the right side. |
| superheat.damper_cylinder | smokebox/damper cylinder bracket bolt nut | 4 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder cover | 1 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder cover stud | 2 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder cover nut | 3 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder clamp | 1 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder clamp bolt | 2 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper cylinder clamp bolt nut | 2 | bent | Piston and covers are put together on the bench and go up as one. |
| superheat.damper_cylinder | smokebox/damper rod clevis | 1 | bent | Piston and covers are put together on the bench and go up as one. |
| front.door | smokebox/smokebox door, pressed | 1 | bent | The rope is pressed into its groove and the rail sprung into its feet. |
| front.door | smokebox/door hinge pin | 1 | bent | The rope is pressed into its groove and the rail sprung into its feet. |
| front.door | smokebox/curved grab rail | 1 | bent | The rope is pressed into its groove and the rail sprung into its feet. |
| front.door | smokebox/grab rail collar nut | 2 | bent | The rope is pressed into its groove and the rail sprung into its feet. |
| front.door | smokebox/number plate tap bolt | 3 | bent | The rope is pressed into its groove and the rail sprung into its feet. |
| trucks.t1_swing | tendertrucks/spring plank seat | 2 | bent | sprung or bent in place |
| trucks.t1_swing | tendertrucks/spring plank rivet | 4 | bent | sprung or bent in place |
| trucks.t1_swing | tendertrucks/swing link collar | 4 | bent | sprung or bent in place |
| trucks.t1_beam_ahead | tendertrucks/brake beam truss rod | 1 | bent | The truss rod is sprung over its strut |
| trucks.t1_beam_behind | tendertrucks/brake beam truss rod | 1 | bent | The truss rod is sprung over its strut |
| trucks.t1_brake | tendertrucks/hanger bracket bolt nut | 8 | bent | sprung or bent in place |
| trucks.t1_brake | tendertrucks/brake hanger | 4 | bent | sprung or bent in place |
| trucks.t1_brake | tendertrucks/brake hanger pin | 2 | bent | sprung or bent in place |
| trucks.t1_brake | tendertrucks/dead lever pin | 1 | bent | sprung or bent in place |
| trucks.t2_swing | tendertrucks/spring plank seat | 2 | bent | sprung or bent in place |
| trucks.t2_swing | tendertrucks/spring plank rivet | 4 | bent | sprung or bent in place |
| trucks.t2_swing | tendertrucks/swing link collar | 4 | bent | sprung or bent in place |
| trucks.t2_beam_ahead | tendertrucks/brake beam truss rod | 1 | bent | The truss rod is sprung over its strut |
| trucks.t2_beam_behind | tendertrucks/brake beam truss rod | 1 | bent | The truss rod is sprung over its strut |
| trucks.t2_brake | tendertrucks/hanger bracket bolt nut | 8 | bent | sprung or bent in place |
| trucks.t2_brake | tendertrucks/brake hanger | 4 | bent | sprung or bent in place |
| trucks.t2_brake | tendertrucks/brake hanger pin | 2 | bent | sprung or bent in place |
| trucks.t2_brake | tendertrucks/dead lever pin | 1 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/cylinder bracket plate | 1 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/cylinder bracket bolt | 4 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/push rod | 1 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/lever carrier bolt nut | 4 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/tie rod | 1 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/lever pin | 6 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/pull rod weld collar | 4 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/pull rod jaw | 2 | bent | sprung or bent in place |
| tender_parts.brake | tendertrucks/pull rod hanger | 2 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/reservoir saddle block | 2 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/strap bolt | 4 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/strap nut | 4 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/triple valve bracket | 1 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/air strainer tee | 1 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/cross pipe to the triple valve | 1 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/pipe union | 3 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/pipe from triple valve to reservoir | 1 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/small pipe union | 2 | bent | sprung or bent in place |
| tender_parts.reservoir | tendertrucks/auxiliary release rod | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake shaft step | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake pawl | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/chain eye bolt | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake sheave | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake rod | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake lever pin | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake chain link | 54 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/shaft step bolt | 2 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/hand brake shaft collar | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/shaft collar pin | 1 | bent | sprung or bent in place |
| tender_parts.hand_brake | tendertrucks/pawl boss | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/tender brake pipe | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/brake pipe coupling | 4 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/brake pipe union | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/tender signal pipe | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/signal pipe coupling | 4 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/signal pipe union | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/tender steam heat pipe | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/steam heat pipe coupling | 4 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/steam heat pipe union | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/train pipe clamp | 4 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/steam pipe clamp | 7 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/pipe clamp bolt | 56 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/front pipe carrier | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/cut-out cock key | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/cut-out cock handle | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/angle cock key | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/angle cock handle | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/end valve handle | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/train pipe clamp, three pipes | 3 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/third pipe of the tender | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/third pipe coupling | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/third pipe union | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/third pipe clip nut | 2 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/third pipe clip distance piece | 1 | bent | sprung or bent in place |
| tender_parts.pipes | tendertrucks/drain cock boss | 1 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/pipe from triple valve to double check valve | 1 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/double check valve pipe | 1 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/high-speed reducing valve bracket | 1 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/high-speed reducing valve bracket bolt | 4 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/high-speed reducing valve bolt | 1 | bent | sprung or bent in place |
| tender_parts.check_valve | tendertrucks/reducing valve pipe | 1 | bent | sprung or bent in place |
| tender_build.chains | tendertrucks/truck safety chain eye | 6 | bent | sprung or bent in place |
| tender_build.chains | tendertrucks/truck safety chain link | 72 | bent | sprung or bent in place |
| tender_build.tools | tendertrucks/rerailing frog | 2 | bent | sprung or bent in place |
| tender_build.tools | tendertrucks/frog hook nut | 4 | bent | sprung or bent in place |
| tender_build.tools | tendertrucks/jack chain link | 13 | bent | sprung or bent in place |
| tender_build.water | tendertrucks/suction pipe flange ring | 2 | bent | sprung or bent in place |
| tender_build.water | tendertrucks/suction pipe coupling nut | 2 | bent | sprung or bent in place |
| tender_build.water | tendertrucks/tender suction pipe | 2 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/air hose | 1 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/hose clamp | 2 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/hose clamp screw | 6 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/hose coupling (gladhand) | 1 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/steam heat hose | 1 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/steam hose coupler | 1 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/hose chain eye nut | 3 | bent | sprung or bent in place |
| tender_build.hoses | tendertrucks/hose support chain link | 111 | bent | sprung or bent in place |
| small_wheels.trk1_turn | trucks/tread and flange of the rolled wheel | 2 | laid | a machined or painted surface of the piece it lies on, drawn as a skin; no separate piece goes in |
| small_wheels.trk1_turn | trucks/hub face ring, engine truck wheel | 2 | laid | a machined or painted surface of the piece it lies on, drawn as a skin; no separate piece goes in |
| small_wheels.trk2_turn | trucks/tread and flange of the rolled wheel | 2 | laid | a machined or painted surface of the piece it lies on, drawn as a skin; no separate piece goes in |
| small_wheels.trk2_turn | trucks/hub face ring, engine truck wheel | 2 | laid | a machined or painted surface of the piece it lies on, drawn as a skin; no separate piece goes in |
| trucks.et_springs | trucks/spring band | 2 | bent | sprung or bent in place |
| trucks.et_springs | trucks/spring band rivet | 2 | bent | sprung or bent in place |
| trucks.et_springs | trucks/spring hanger with its gib | 4 | bent | sprung or bent in place |
| trucks.et_springs | trucks/equaliser pin washer | 4 | bent | sprung or bent in place |
| small_wheels.trl_turn | trucks/hub face ring, turned | 2 | laid | a machined or painted surface of the piece it lies on, drawn as a skin; no separate piece goes in |
| trucks.tt_brass_lined_right | trucks/journal brass | 1 | poured | white metal is poured into the brass |
| trucks.tt_brass_lined_right | trucks/white metal lining of the brass | 1 | poured | white metal is poured into the brass |
| trucks.tt_brass_lined_left | trucks/journal brass | 1 | poured | white metal is poured into the brass |
| trucks.tt_brass_lined_left | trucks/white metal lining of the brass | 1 | poured | white metal is poured into the brass |
| trucks.tt_springs | trucks/trailing spring band | 2 | bent | sprung or bent in place |
| trucks.tt_springs | trucks/spring hanger, trailing truck | 2 | bent | sprung or bent in place |
| reverse_shaft.journals | valvegear/reverse shaft | 1 | laid | the journals are the shaft itself, turned bright |
| reverse_shaft.journals | valvegear/shaft journal | 4 | laid | the journals are the shaft itself, turned bright |
| er_brake.release_springs_4 | brakes/release spring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_brake.release_springs_7 | brakes/release spring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_brake.release_springs_10 | brakes/release spring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_brake.release_springs | brakes/release spring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.train_pipes | brakes/brake pipe | 2 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/signal pipe | 3 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/pipe coupling | 10 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/pipe tee | 2 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/twin pipe clamp | 1 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/twin clamp bolt nut | 6 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/brake pipe U clip | 4 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/U clip nut | 14 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/signal pipe strap | 1 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/brake pipe union tail | 1 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/brake pipe union ring | 1 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/signal pipe union tail | 1 | bent | sprung or bent in place |
| er_pipe.train_pipes | brakes/signal pipe union ring | 1 | bent | sprung or bent in place |
| er_pipe.steam_heat | brakes/steam heat pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.steam_heat | brakes/lagging band | 8 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_5 | brakes/truck brake pipe to the cut-out cock | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_7 | brakes/trailing truck brake pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union spud | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union tail | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_7 | brakes/truck brake pipe to the cut-out cock union ring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.truck_brake_pipe_9 | brakes/trailing truck brake pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.third_pipe_3 | brakes/independent brake pipe to the tender | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union ring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union tail | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.third_pipe_5 | brakes/independent brake pipe to the tender union spud | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_1 | brakes/reservoir crossover pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_5 | brakes/reservoir crossover pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_5 | brakes/left reservoir inlet pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_8 | brakes/left reservoir inlet pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_8 | brakes/reservoir outlet pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve union tail | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.reservoirs_8 | brakes/main reservoir pipe to the distributing valve union ring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake branch cut-out cock body | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake branch cut-out cock key | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake branch cut-out cock spring | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake branch cut-out cock cap | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake branch cut-out cock handle | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/dirt collector | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/dirt collector drain cock body | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/dirt collector drain cock plug | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/dirt collector drain cock nut | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/dirt collector drain cock handle | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/brake pipe riser | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/cylinder pipe clip | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/pipe tee | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_3 | brakes/distributing valve release pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_5 | brakes/distributing valve release pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_7 | brakes/distributing valve application pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_9 | brakes/distributing valve application pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_11 | brakes/brake cylinder pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_13 | brakes/brake cylinder pipe | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_16 | brakes/driver brake cylinder pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.valve_pipes_19 | brakes/driver brake cylinder pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.governor | brakes/governor air pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.governor | brakes/pump discharge pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.air_pipes_6 | brakes/sander air pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.air_pipes_10 | brakes/sander air pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.air_pipes_12 | brakes/sander air pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.air_pipes_12 | brakes/cylinder cock air pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.air_pipes_17 | brakes/cylinder cock air pipe | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.cab_branches | brakes/signal valve branch pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.cab_branches | brakes/brake valve branch pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.dead_engine_1 | brakes/pipe tee | 2 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.dead_engine_1 | brakes/dead engine pipe from the brake pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.dead_engine | brakes/dead engine pipe to the main reservoir pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_mount.grate_frame | firebox/grate carrier stud | 22 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate cross bar stud | 4 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate carrier, side | 2 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate carrier, back | 1 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate carrier, front | 1 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate cross bar | 2 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate side bearer | 2 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate centre bearer, back | 1 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate centre bearer, middle | 1 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.grate_frame | firebox/grate centre bearer, front | 1 | bent | Every piece is narrower than the fire door, 20 by 13 in, by our measurement; how the long ones are turned in is not worked out. |
| er_mount.drop_grate | firebox/drop grate | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate hanger bolt | 4 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate shaft hanger, inner | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate shaft hanger, outer | 1 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate shaft collar | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate arm | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate arm taper pin | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate link | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate pin | 4 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate lever catch | 1 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.drop_grate | firebox/drop grate catch stud | 2 | bent | The small gear goes in by hand from below through the pan; the reach is not worked out. |
| er_mount.shaker | firebox/grate connecting bar, back | 2 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.shaker | firebox/grate connecting bar, front | 2 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.shaker | firebox/grate lever pin | 28 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.shaker | firebox/shaker rod | 2 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.shaker | firebox/shaker rod, front section | 2 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.shaker | firebox/shaker rod pin | 4 | bent | Pinned by hand from below through the open hopper; the reach is not worked out. |
| er_mount.arch | firebox/arch brick, middle | 7 | bent | Every brick is turned in through the fire door and set on two tubes; the way is not worked out piece by piece. |
| er_mount.arch | firebox/arch brick, intermediate | 14 | bent | Every brick is turned in through the fire door and set on two tubes; the way is not worked out piece by piece. |
| er_mount.arch | firebox/arch brick, side | 14 | bent | Every brick is turned in through the fire door and set on two tubes; the way is not worked out piece by piece. |
| er_pipe.box_oil | drivers/oil box for the driving box | 6 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil box bolt | 2 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe to the hub liner | 6 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe to the shoe | 6 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe to the cellar side | 6 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe union spud | 18 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe union tail | 18 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe union ring | 18 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe clamp block | 12 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe strap | 10 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil pipe strap screw | 17 | bent | sprung or bent in place |
| er_pipe.box_oil | drivers/oil box lid | 5 | bent | sprung or bent in place |
| er_rods.right_packing_rings | cylinders/packing ring | 3 | bent | the cut rings are opened round the rod, with the gland slid back |
| er_rods.right_packing_rings | cylinders/swab | 1 | bent | the cut rings are opened round the rod, with the gland slid back |
| er_rods.right_drain_front | cylinders/chest drain pipe | 1 | bent | bent or sprung to its place |
| er_rods.right_drain_front | cylinders/drain pipe pipe strap | 1 | bent | bent or sprung to its place |
| er_rods.right_drain_front | cylinders/drain pipe strap bolts | 2 | bent | bent or sprung to its place |
| er_rods.left_packing_rings | cylinders/packing ring | 3 | bent | the cut rings are opened round the rod, with the gland slid back |
| er_rods.left_packing_rings | cylinders/swab | 1 | bent | the cut rings are opened round the rod, with the gland slid back |
| er_rods.left_drain_front | cylinders/chest drain pipe | 1 | bent | bent or sprung to its place |
| er_rods.left_drain_front | cylinders/drain pipe pipe strap | 1 | bent | bent or sprung to its place |
| er_rods.left_drain_front | cylinders/drain pipe strap bolts | 2 | bent | bent or sprung to its place |
| er_pipe.front_cocks_3 | brakes/brake pipe hose | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.front_cocks_5 | brakes/signal pipe hose | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.front_cocks_7 | brakes/brake pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.front_cocks | brakes/signal pipe | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.front_cocks | brakes/signal pipe angle cock key | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.front_cocks | brakes/signal pipe angle cock handle | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| er_pipe.steam_pipes | smokebox/outside steam pipe upper flange | 2 | bent | The loose flanges are slipped over the pipe before its ends are belled. |
| er_pipe.steam_pipes | smokebox/outside steam pipe | 2 | bent | The loose flanges are slipped over the pipe before its ends are belled. |
| er_pipe.steam_pipes | smokebox/lower joint bolt | 14 | bent | The loose flanges are slipped over the pipe before its ends are belled. |
| er_pipe.steam_pipes | smokebox/lower joint bolt nut | 4 | bent | The loose flanges are slipped over the pipe before its ends are belled. |
| er_mount.steam_pipe_casing | smokebox/steam pipe lagging | 2 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.steam_pipe_casing | smokebox/casing saddle ring, inside | 2 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.steam_pipe_casing | smokebox/casing foot angle, inside | 2 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.steam_pipe_casing | smokebox/casing foot bolt | 16 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.steam_pipe_casing | smokebox/steam pipe casing | 2 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.steam_pipe_casing | smokebox/casing flush screw | 48 | bent | Soft lagging and thin sheet, sprung round the pipe. |
| er_mount.table | smokebox/table side angle | 2 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table side angle bolt | 14 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table side angle bolt nut | 14 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table plate side bracket | 6 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table plate, wing | 2 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table plate, middle | 1 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table plate bolt | 12 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/table plate bolt nut | 12 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/nozzle pan bolt nut | 12 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/apron slot washer | 9 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.table | smokebox/apron slotted bolt nut | 9 | bent | The plates come in through the open front and are tilted into place. |
| er_mount.stack | smokebox/petticoat hanger | 1 | bent | The petticoat is held up from inside while the stack is lowered; its bead is rolled on. |
| er_mount.stack | smokebox/stack base bolt nut | 10 | bent | The petticoat is held up from inside while the stack is lowered; its bead is rolled on. |
| er_mount.stack | smokebox/stack base bolt, long | 1 | bent | The petticoat is held up from inside while the stack is lowered; its bead is rolled on. |
| er_mount.stack | smokebox/stack base bolt, long nut | 1 | bent | The petticoat is held up from inside while the stack is lowered; its bead is rolled on. |
| er_mount.stack | smokebox/stack base tap bolt | 1 | bent | The petticoat is held up from inside while the stack is lowered; its bead is rolled on. |
| er_pipe.blower | smokebox/blower fitting bolt nut | 2 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe union spud | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe union tail | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe union ring | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe outside | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe outside union spud | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe outside union tail | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/blower pipe outside union ring | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust boss bolt nut | 4 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust elbow | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust union spud | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust union tail | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust union ring | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust bracket bolt | 2 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust bracket bolt nut | 2 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust pipe inside | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust pipe coupling | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust tip | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.blower | smokebox/pump exhaust pipe strap | 1 | bent | Pipes are turned in through the open front. |
| er_pipe.stack_pipe | smokebox/stack pipe elbow bead | 5 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe pipe strap | 2 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe clamp | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe end union spud | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe end union tail | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe end union ring | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe union spud | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe union tail | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/stack pipe union ring | 1 | bent | Bent pipes, sprung into their unions. |
| er_pipe.stack_pipe | smokebox/damper cylinder steam pipe | 1 | bent | Bent pipes, sprung into their unions. |
| er_mount.netting | smokebox/netting frame clip | 4 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/netting clip stud bolt nut | 8 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/netting frame, back | 1 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/smokebox netting, 2 1/2 mesh | 5 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/netting clamp bar, front | 1 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/netting frame bolt | 24 | bent | The panels are bent a little to pass the front ring. |
| er_mount.netting | smokebox/netting frame bolt nut | 59 | bent | The panels are bent a little to pass the front ring. |
| er_wheel.chains | trucks/safety chain staple in the frame | 2 | bent | sprung or bent in place |
| er_wheel.chains | trucks/safety chain link | 16 | bent | sprung or bent in place |
| er_pipe.truck_hose | brakes/truck brake hose | 1 | bent | A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not |
| couple.hoses | tendertrucks/hose nipple | 4 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/air hose | 3 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/hose clamp | 10 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/hose clamp screw | 16 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/steam heat hose | 1 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/feed hose nipple | 2 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/feed hose union nut | 2 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/feed hose | 2 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/hose spiral wire | 32 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/safety chain eye bolt | 4 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/safety chain eye nut | 2 | bent | sprung or bent in place |
| couple.hoses | tendertrucks/engine safety chain link | 18 | bent | sprung or bent in place |
| valve_gear.right_crank_web | valvegear/return crank | 1 | laid | the web is the crank itself, milled |
| valve_gear.right_rod_web | valvegear/eccentric rod | 1 | laid | the web is the rod itself, milled |
| valve_gear.right_rod_web | valvegear/eccentric rod fluted web | 1 | laid | the web is the rod itself, milled |
| er_rods.right_oil_box | valvegear/oil feed union tail | 1 | bent | bent or sprung to its place |
| er_rods.right_oil_box | valvegear/outer link bearing oil feed pipe | 1 | bent | bent or sprung to its place |
| er_rods.right_oil_box | valvegear/inner link bearing oil feed pipe | 1 | bent | bent or sprung to its place |
| valve_gear.left_crank_web | valvegear/return crank | 1 | laid | the web is the crank itself, milled |
| valve_gear.left_rod_web | valvegear/eccentric rod | 1 | laid | the web is the rod itself, milled |
| valve_gear.left_rod_web | valvegear/eccentric rod fluted web | 1 | laid | the web is the rod itself, milled |
| er_valves.right_chest_lagging | cylinders/chest end lagging | 2 | laid | soft blocks, cut to fit |
| er_valves.right_chest_casing | cylinders/chest end casing | 2 | bent | bent or sprung to its place |
| er_valves.left_chest_lagging | cylinders/chest end lagging | 2 | laid | soft blocks, cut to fit |
| er_valves.left_chest_casing | cylinders/chest end casing | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/chest oil plug | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/oil pipe elbow union | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/deck ferrule | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/cylinder oil pipe | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/valve chest oil pipe | 2 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/oil pipe union | 4 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/cock air pipe | 1 | bent | bent or sprung to its place |
| er_valves.oil_pipes | cylinders/cock air pipe union | 2 | bent | bent or sprung to its place |
| er_rods.left_oil_box | valvegear/oil feed union tail | 1 | bent | bent or sprung to its place |
| er_rods.left_oil_box | valvegear/outer link bearing oil feed pipe | 1 | bent | bent or sprung to its place |
| er_rods.left_oil_box | valvegear/inner link bearing oil feed pipe | 1 | bent | bent or sprung to its place |
| bm_fit.dome_studs | boiler/safety valve saddle | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.dome_studs | boiler/whistle elbow stub | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.dome_studs | boiler/whistle stub joint | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| press_wheels.front_right_cover | drivers/lead hole plug | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| press_wheels.front_left_cover | drivers/lead hole plug | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| boxes.front_right_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| boxes.front_left_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| press_wheels.main_right_cover | drivers/lead hole plug | 6 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| press_wheels.main_left_cover | drivers/lead hole plug | 6 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| boxes.main_right_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| boxes.main_left_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| press_wheels.rear_right_cover | drivers/lead hole plug | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| press_wheels.rear_left_cover | drivers/lead hole plug | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| boxes.rear_right_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| boxes.rear_left_liner | drivers/hub liner stud, riveted over | 9 | tool | press, hand hammer |
| er_shoes.wedge_front_right | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_front_right | drivers/wedge bolt upper nut | 1 | tool | by hand |
| er_shoes.wedge_front_left | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_front_left | drivers/wedge bolt upper nut | 1 | tool | by hand |
| er_shoes.wedge_main_right | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_main_right | drivers/wedge bolt upper nut | 1 | tool | by hand |
| er_shoes.wedge_main_left | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_main_left | drivers/wedge bolt upper nut | 1 | tool | by hand |
| er_shoes.wedge_rear_right | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_rear_right | drivers/wedge bolt upper nut | 1 | tool | by hand |
| er_shoes.wedge_rear_left | drivers/wedge bolt | 1 | tool | by hand |
| er_shoes.wedge_rear_left | drivers/wedge bolt upper nut | 1 | tool | by hand |
| stays.seats | firebox/flexible stay sleeve | 110 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.seats | firebox/flexible stay sleeve, painted | 58 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.seats | firebox/expansion stay sleeve | 34 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.seats | firebox/washout seat bushing, painted | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/washout sleeve body | 7 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/washout sleeve | 9 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/washout plug | 9 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/hand hole casing ring | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/hand hole ring | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/hand hole plate | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/hand hole yoke | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.flex | firebox/flexible stay cap | 110 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.flex | firebox/flexible stay cap, painted | 58 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.nuts | firebox/expansion stay cap | 34 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| stays.cross_nuts | firebox/fusible plug | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| tubes.plugs | firebox/arch tube plug, throat | 4 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.plugs_low | firebox/washout sleeve | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.plugs_low | firebox/washout plug | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| fg_frames.rear_bolts_drive | frame/splice bolt, head sunk | 12 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.tie_bolts_drive | frame/cross-tie bolt | 24 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.lower_bolts_drive | frame/cross-tie foot bolt | 8 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.front_bolts_drive | frame/fulcrum casting bolt | 12 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.yoke_tie_drive | frame/cross casting bolt | 4 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.hinge_drive | frame/hinge casting bolt | 16 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.deck_drive | frame/deck casting bolt | 24 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.cab_brackets_drive | frame/cab bracket bolt | 8 | tool | sledge: a bolt driven into a reamed hole is held by its fit |
| fg_frames.binder_bolts | frame/binder bolt | 28 | tool | by hand: it hangs by its head |
| tender_build.water | tendertrucks/suction pipe coupling nut | 2 | tool | has no axis that can be found |
| trucks.tt_frame | trucks/liner screw | 24 | tool | press |
| er_pipe.cab_pipes | backhead/main reservoir pipe coupling nut | 1 | tool | has no axis that can be found |
| er_pipe.cab_pipes | backhead/brake reducing valve pipe coupling nut | 1 | tool | has no axis that can be found |
| er_pipe.cab_pipes | backhead/gauge air pipe coupling nut | 2 | tool | has no axis that can be found |
| er_pipe.sand | mountings/sand pipe U bolt | 2 | tool | has no axis that can be found |
| er_pipe.water | mountings/pipe U bolt | 2 | tool | has no axis that can be found |
| er_mount.hand_rails | mountings/socket thumb screw | 3 | tool | has no axis that can be found |
| er_mount.plates | smokebox/builder's plate | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| er_mount.plates | smokebox/builder's plate border | 2 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_1 | valvegear/reach rod front jaw, forged with its offset | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_1 | valvegear/reach rod pipe socket | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_2 | valvegear/reach rod pipe, front length | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_4 | valvegear/reach rod turnbuckle | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_5 | valvegear/reach rod pipe, middle length | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_6 | valvegear/reach rod pipe coupling | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_7 | valvegear/reach rod pipe, cab length | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front_8 | valvegear/reach rod pipe socket | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front | valvegear/reach rod rear end, bent up to the screw | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front | valvegear/reach rod rear bushing | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| reach_rod.front | valvegear/reach rod rear oil plug | 1 | tool | its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked |
| bm_fit.washout_plugs | boiler/hand hole ring | 2 | turning | no axis can be found in its shape |
| bm_fit.washout_plugs | boiler/hand hole plate | 2 | turning | no axis can be found in its shape |
| bm_fit.washout_plugs | boiler/hand hole yoke | 2 | turning | no axis can be found in its shape |
| er_mount.plates | smokebox/builder's plate | 2 | turning | no axis can be found in its shape |
| er_mount.plates | smokebox/builder's plate border | 2 | turning | no axis can be found in its shape |
| reach_rod.front_4 | valvegear/reach rod turnbuckle | 1 | turning | no axis can be found in its shape |
| reach_rod.front_4 | valvegear/turnbuckle jam nut | 1 | turning | no axis can be found in its shape |
| reach_rod.front | valvegear/reach rod rear end, bent up to the screw | 1 | turning | no axis can be found in its shape |

## Rivets of which only a head is drawn

| step | body | how many |
|---|---|---|
| lag.bands | boiler/band clamp lug rivet | 44 |

## Load and thick finish: no parts, counted apart

| step | body | how many | of these would be blocked |
|---|---|---|---|
| bm_fit.water_gauge | backhead/water in the glass | 1 | 1 |
| boxes.front_left_grease | drivers/grease cake | 1 | 1 |
| boxes.front_right_grease | drivers/grease cake | 1 | 1 |
| boxes.main_left_grease | drivers/grease cake | 1 | 1 |
| boxes.main_right_grease | drivers/grease cake | 1 | 1 |
| boxes.rear_left_grease | drivers/grease cake | 1 | 1 |
| boxes.rear_right_grease | drivers/grease cake | 1 | 1 |
| couple.coal | tender/coal fines in the load | 1 | 1 |
| couple.coal | tender/coal, broken lump | 1 | 1 |
| couple.coal | tender/coal, inside the load | 104 | 104 |
| couple.coal | tender/coal, large lump | 288 | 283 |
| couple.coal | tender/coal, spilled on the deck | 34 | 9 |
| couple.coal | tender/coal, spilled through the gate | 24 | 24 |
| er_mount.gauge_lamp | backhead/lamp wick flame | 1 | 1 |
| er_mount.lubricator_bench | backhead/oil drop | 3 | 3 |
| er_mount.plates | smokebox/builder's plate lettering | 2 | 0 |
| er_pipe.box_oil | drivers/oil in the box | 6 | 0 |
| er_pipe.sand | mountings/sand in the trap | 2 | 2 |
| front.door | smokebox/number plate figures 1737 | 1 | 0 |
| mountings.headlight | mountings/headlight flame | 1 | 0 |
| mountings.headlight | mountings/number stencil, 1737 | 2 | 2 |
| mountings.headlight | mountings/oil in the font | 1 | 1 |
| paint_colour.cab | cab/class plate raised letters | 2 | 2 |
| paint_colour.cab | cab/road number figure 1 | 2 | 0 |
| paint_colour.cab | cab/road number figure 3 | 2 | 0 |
| paint_colour.cab | cab/road number figure 7 | 4 | 0 |
| quarter.front_turn | drivers/axle end, blackened with oil | 2 | 0 |
| quarter.front_turn | drivers/class letters on the counterbalance | 2 | 0 |
| quarter.front_turn | drivers/crank boss face, machined | 2 | 0 |
| quarter.front_turn | drivers/hub step ring, turned | 2 | 0 |
| quarter.main_turn | drivers/axle end, blackened with oil | 2 | 0 |
| quarter.main_turn | drivers/class letters on the counterbalance | 2 | 0 |
| quarter.main_turn | drivers/crank boss face, machined | 2 | 0 |
| quarter.main_turn | drivers/hub step ring, turned | 2 | 0 |
| quarter.rear_turn | drivers/axle end, blackened with oil | 2 | 0 |
| quarter.rear_turn | drivers/class letters on the counterbalance | 2 | 0 |
| quarter.rear_turn | drivers/crank boss face, machined | 2 | 0 |
| quarter.rear_turn | drivers/hub step ring, turned | 2 | 0 |
| rods.left_front_grease_ways | rods/grease stick in side rod bush | 10 | 0 |
| rods.left_main_grease_ways | rods/grease stick in main brass | 4 | 0 |
| rods.left_rear_grease_ways | rods/grease stick in side rod bush | 4 | 0 |
| rods.right_front_grease_ways | rods/grease stick in side rod bush | 10 | 0 |
| rods.right_main_grease_ways | rods/grease stick in main brass | 4 | 0 |
| rods.right_rear_grease_ways | rods/grease stick in side rod bush | 4 | 0 |
| small_wheels.tnd1_turn | tendertrucks/painted line round the wheel | 2 | 0 |
| small_wheels.tnd1_turn | tendertrucks/raised mark on wheel rim | 22 | 0 |
| small_wheels.tnd2_turn | tendertrucks/painted line round the wheel | 2 | 0 |
| small_wheels.tnd2_turn | tendertrucks/raised mark on wheel rim | 22 | 0 |
| small_wheels.tnd3_turn | tendertrucks/painted line round the wheel | 2 | 0 |
| small_wheels.tnd3_turn | tendertrucks/raised mark on wheel rim | 22 | 0 |
| small_wheels.tnd4_turn | tendertrucks/painted line round the wheel | 2 | 0 |
| small_wheels.tnd4_turn | tendertrucks/raised mark on wheel rim | 22 | 0 |
| small_wheels.trk1_turn | trucks/date stamped on the rim | 2 | 0 |
| small_wheels.trk1_turn | trucks/painted end of the truck axle | 2 | 0 |
| small_wheels.trk1_turn | trucks/tread of the rolled wheel, run bright | 2 | 0 |
| small_wheels.trk1_turn | trucks/turned line on the rim | 2 | 0 |
| small_wheels.trk2_turn | trucks/date stamped on the rim | 2 | 0 |
| small_wheels.trk2_turn | trucks/painted end of the truck axle | 2 | 0 |
| small_wheels.trk2_turn | trucks/tread of the rolled wheel, run bright | 2 | 0 |
| small_wheels.trk2_turn | trucks/turned line on the rim | 2 | 0 |
| small_wheels.trl_turn | trucks/tread of the trailing tyre, run bright | 2 | 0 |
| small_wheels.trl_turn | trucks/turned line where tyre meets rim | 2 | 0 |
| steam_up.cinders | smokebox/cinders on the smokebox floor | 1 | 0 |
| steam_up.fire | firebox/ash | 336 | 51 |
| steam_up.fire | firebox/ash in the hopper | 2 | 0 |
| steam_up.fire | firebox/clinker | 821 | 15 |
| steam_up.fire | firebox/coal, dark | 692 | 379 |
| steam_up.fire | firebox/coal, dull red | 586 | 224 |
| steam_up.fire | firebox/glowing coal | 599 | 252 |
| steam_up.fire | firebox/mud and scale on the ring | 1 | 0 |
| steam_up.hand_lantern | backhead/lantern flame | 1 | 1 |
| steam_up.left_oil | rods/oil drop | 7 | 0 |
| steam_up.right_oil | rods/oil drop | 7 | 0 |
| steam_up.sand | boiler/sand | 1 | 0 |
| trucks.et_frame | trucks/foundry mark on the pedestal | 8 | 0 |
| trucks.t1_boxes | tendertrucks/raised road initials | 4 | 0 |
| trucks.t1_frame | tendertrucks/raised road initials on truck frame | 2 | 0 |
| trucks.t2_boxes | tendertrucks/raised road initials | 4 | 0 |
| trucks.t2_frame | tendertrucks/raised road initials on truck frame | 2 | 0 |
| trucks.tt_cover_left | trucks/foundry mark on the lid | 1 | 0 |
| trucks.tt_cover_right | trucks/foundry mark on the lid | 1 | 0 |
| trucks.tt_frame | trucks/cast mark on the truck frame | 4 | 0 |
| valve_gear.left_crank_web | valvegear/return crank milled flute | 1 | 0 |
| valve_gear.right_crank_web | valvegear/return crank milled flute | 1 | 0 |

## Ends made in place

A rivet has one head when it goes in, and a stay riveted over is a plain bar; the other end is made in place. Such a piece goes in as it was BEFORE: the finished solid, with the made end  
taken away and the shank going on instead, as long as holds the same metal. Nobody draws this shape: it is made from the piece's own finished solid, and it is accepted only if (is_before)  
  the piece is called a rivet or a stay; it is round about one axis at the made end (a hexagon is not); that end is at most 1.1 shank diameters high and 2.2 wide;  
  before and finished are the same metal below the made end; what is new lies within the shank's own circle beyond it; and it holds as much metal as the made end did, within 2 %.  
Which end is made is not asked: with one made end both are tried, and the way in and the room for the tools must be there for the same one.  
A rivet as drawn fills its hole, a cold one is 1/16 in thinner: the test asks for more room than there was.  
Room: a rivet's snap goes round the head and stands on the plate, so its room begins there, .06 in clear. A stay is hammered over, and hammer and bar stand on its end: their room begins at the tip.  
Going out, the made end comes off first (chipped, or drilled and punched), and the same body goes out by the same way. That the end can be cut off is not tested apart from the room for the tools.

## Split pins

A split pin is drawn with a leg spread, but goes in with both legs straight. It is judged by that shape, which nobody draws: it is made from the finished solid, and only if (make_pin, pin_before)  
  the solid is, but for 1 % of its metal, the split pin of dense/kit.py in some size: eye, two half round legs, flat to flat, together one round, one of them bent away. Anything else called split pin or cotter is not guessed at;  
  above the bend the two shapes are the same metal; the straightened leg lies within its own section drawn on; and it holds as much metal as the bent one did, within 2 % of the leg.  
Room, in inches, ASSUMED: nothing stands between the straight leg and the spread one (the hull of both); at the spread end, straight on or up to 45 degrees to one side, pliers or a light hammer 1 wide and 3 long, and behind them the hand, 4 wide up to 8; at the eye the same, straight on or  
to one side, for it is held there going in and drawn there coming out. Going out, the leg is straightened first; then the pin is drawn out by the eye in the same shape.

## How it is tested

THE TEST. A body is one piece, or a finished bench as one rigid body. It goes in along `way`; that is the same as coming out along -way, and that is what is computed.  
Rays run along the way, h apart. On every ray, how near does the body begin and how far does each piece already there reach? If on a patch of rays w wide a piece reaches  
farther than the body begins by more than eps, it stands in the way. The whole straight path from outside the engine is decided at once; nothing is stepped.  
For a way of several legs all but the first are finite: there each ray keeps every stretch of metal of both bodies, and the body's stretches are drawn out by the length of the leg.  
Without `way`, or if the declared one fails, straight ways are tried: the axes of the engine, then the body's own axes and flat faces. A failed declaration is reported even if another way is free.  
  
TOLERANCES, and why (inches)  
  h   .010  rays. The bolts are 1/2 to 1 1/2 in, their holes 1/32 to 1/16 larger, the thinnest sheets .03. For a pair with a thinner piece h is a third of that thickness, down to .002.  
  w   2 h   = .020: two neighbouring rays both ways. Any overlap .028 wide is seen at any slant, .020 wide along the grid; under .010 none is. Circles are polygons of 10 to 160 sides:  
            a 1 in shank drawn with 10 sides misses its circle by .024, and two such polygons turned against each other meet by about as much though the true cylinders clear.  
  eps .020  along the way. A jacket of 40 in radius drawn with 160 sides leaves its circle by .008; two such sheets in contact cross by twice that.  
  No joint is forgiven anything: fitup.py bores a declared thread or press fit to the outside of the piece that goes in, so a screw is judged as if it slid.  
  graze .012  two solids meet when what they share is thicker than this in the mean (twice its volume over its skin); used for the exact cuts, backwards and for pieces that turn.  
            It is the limit of joints.json for two faces bearing on each other.  
            The solids have the last word both ways. Whatever the rays stop is slid out again as solids, looked at every .02 in of the way: the block stands if they meet by this measure, or by  
            half the thickness of the thinner piece where that is less. If they share only a film the body passes, and such bodies are counted. What they share is measured whole and in parts down to 1/4 in, and the thickest part  
            counts, so that a real overlap at one place is not thinned out by a film beside it; less than .0001 cu in is nothing.  
            A wedge can be thicker at its edge than in the mean. The thickest place (the widest ball that goes into it) of every body that passed as a film is measured too; those over .012 pass, but are listed by name, and there is no yes until each has a reason in its step: `thick`, good up to the thickness it names. (Rays measure along the way: along a wall that is  
            nearly parallel to it a film .002 thick is deep.) Whatever the rays let pass is slid out as a solid as well; if it meets something it is blocked.  
  A piece whose step says `screw` must also turn: its solid, turned about its axis by 12 angles, may meet nothing. In its place, not on the way there. If it has no axis of its own that is listed as not judged.  
  touch .030  a piece touches what is within this of it: two shanks and holes drawn with 10 sides stand .024 apart where the true ones meet.  
  tool  see TOOLS below, taken from Machinery's Handbook, 6th ed. 1924, pp. 412, 832 and 848, https://archive.org/details/machineryshandbo00indu ; what is assumed there says so.  
What the test cannot judge is listed by name with the reason, and is never counted as passed. The word on the step frees only what it is true of:  
  hot rivet   nothing: a rivet is judged by its shape before one head was made, see ENDS MADE IN PLACE. Only one from which no such shape can be made is listed, with the reason  
  bent        a piece that has a free way in as drawn is judged and passes; the rest is listed. A bench never bends: it is judged  
  poured, laid   the pieces of the step, not a bench  
  a split pin is judged by its shape before the legs were spread, see SPLIT PINS. One from which no such shape can be made is listed if nothing but the pieces it goes through stops it, else it is blocked.

## What the backward run adds

The moves are straight slides of rigid bodies, so sliding out along the declared way reversed meets the same metal as sliding in: by itself that proves nothing new.
What is new is this. (1) It starts from the FINISHED engine as it lies in dense/out, so pieces that no step brings are there and stand in the way; the forward run cannot see them. (Not in a run with --only: there the other sections may still be unwritten.)
(2) It is another method: no rays; the two closed solids are intersected exactly (manifold3d) with the body moved out by steps, so the two methods check each other.
(3) A bench leaves whole, past everything the finished engine still holds, and is taken apart afterwards by its own steps reversed; pieces of one step, which arrive one by one, leave one by one in
the reverse order: the last of a ring first. (4) An end made in place is cut off first; then the piece goes out as it came, in its shape before. A cotter is straightened, lagging and brick are broken out.
Between two steps of the slide the solids are not looked at: a step is at most 1/8 in for the first inch, and later at most a quarter of the shorter of the two bodies along the way or 1/2 in, whichever is less.

## Tools

Each fastening, when its turn comes and with everything there that came before it, must have room for one of its tools.  
  open spanner  size from the width across flats A by the table 'Dimensions of Wrenches', Machinery's Handbook 1924 p. 848: head B, thickness H, handle F and L. The head needs a circle of .48 B  
                about the bolt (p. 832), the handle a swing of 30 degrees, for the heads stand at 15 degrees and the spanner is turned over (drawing on p. 832). Head and handle lie in one slab of thickness H.  
  box spanner   for a hexagon: same page, second table: outside A + 2 F_, a swing of 60 degrees; we allow it from 1/2 in up (the table begins at 1 1/2 in) - ASSUMED below that: wall .16 of A.  
  socket        ASSUMED: outside = across corners + 3/8 in, straight free length 10 in over the nut, then the T handle, 10 in long, turns outside: no swing asked.  
  held head     the head of a bolt that has a nut is only held: same spanner, no swing.  
  screwdriver   ASSUMED: as wide as the head, 8 in free. Stud: a stud box as wide as twice the stud, 6 in free. Nail, tack: a hammer face 1 in wide, 6 in free.  
  rivet snap    head + 3/8 in all round: 'one-half the diameter of the head plus 3/8 inch', Cambria Steel rule, same book p. 412. Free length: the hammer's length over all, by the thickness of the shank: 15 3/4 in up to 1/2 in, 18 1/4 up to 3/4, 20 1/4 up to 1, 21 1/4 up to 1 1/4, 22 1/4 above  
                (that one is made for 1 3/8): 'Crown' hammers 55-H, 70-H, 71-H, 72-H and 73-H, Ingersoll-Rand Bulletin 2010, 1910, p. 12, https://archive.org/details/IngersollRandCrownPneumaticHammersBulletin2010 . It does not say whether the set is counted in;  
                we add nothing for it. A shank drawn as thick as its hole is 1/16 in more than the rivet's name says, so the steps lie 1/16 in higher. That the hammer is no wider than the snap: ASSUMED.  
  holder-up     on the other head, as wide as the snap, 4 in long: ASSUMED, a bar or dolly. The one holder-on found in a catalogue is longer, 10 1/2 in at the shortest with its set, on a piston 3 1/8 in thick (Thor, Independent Pneumatic Tool Co.,  
                Catalog 9, 1912, p. 39, https://archive.org/details/IndependentPneumaticToolCoCatNo91912 ); that is what one maker sold, not the least that holds a rivet, so it is not asked. No source for the shortest dolly was found.  
  the hand      4 in wide: 95 of 100 men measure 3.82 in or less over the four knuckles, the widest of 148 measured 3.94 (Anthropometry of the hands of male Air Force flight personnel, AMRL-TR-69-42, 1970, p. 10,  
                https://archive.org/details/DTIC_AD0709883 ); bare, the thumb not counted. It is asked over the last 4 in of a spanner's handle and of the hammer that makes an end in place; that length is ASSUMED. Behind the hammer of a rivet whose step does not say  
                that its end is made in place, only the hammer's own room is asked.  
Straight room (socket, screwdriver, hammer, snap) is first looked at on squares 1/30 of its radius wide; what they stop is cut as a solid cylinder, and a film as defined under graze does not count.  
The room of a spanner is looked at on squares 1/160 of its length wide, .05 in at least; then the solids have the last word, whatever the picture said: head, handle and hand, swept over the angle asked,  
as one solid against every neighbour, where the picture found the room, or else beginning at every 5 degrees.  
Who is asked: by the last word of its name a bolt, nut, stud, screw, rivet, nail or tack, a split pin, and a stay whose step makes an end of it. Any other piece in a step that says `screw` (a cap, a plug, a sleeve) is listed as not judged,  
for no tool is known for it. A piece that screws in while its step does not say so is asked nothing.  
A step may give its own sizes for the tools of an end made in place (`made`, with the source); how many ends passed by such sizes is counted. With a tool 4 in long or less the hand behind it is not asked.  
Whether a man can get to the place is not covered.
