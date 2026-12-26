import json,math,os,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(HERE+'/../machine.json')); _N=json.load(open(HERE+'/pose.json')); NODES={k:v['rest'] for k,v in _N.items()}
def _mat(q): x,y,z,a=q; c,s=math.cos(a),math.sin(a); T=np.eye(4); T[:3,:3]=[[c,0,-s],[0,1,0],[s,0,c]]; T[:3,3]=(x,y,z); return T
def rest(n): return _mat(_N[n]['rest'])
def pose(n): return _mat(_N[n]['photo'])
# ======================================================================= THE SHARED LAYOUT =======================================================================
# Inches. x forward, y LEFT, z up. Rail top z=0. Main axle x=0, z=40. Near side of the camera = right side = NEGATIVE y. Positions below are for the right side; the left is its mirror unless said.
# J is machine.json: every printed dimension with its source. box('node','material') gives the size of the present solids. kit.old('node') gives those solids themselves to keep, cut or measure.
# Tags: P printed, S scaled from the July 1914 photograph (RAG p. 343), C calculated, A assumed.
def box(node,mat=None):
    d=json.loads(str(np.load(HERE+'/old.npz')['meta'])); q=[p['box'] for p in d if p['node']==node and mat in(None,p['material'])]; return [[min(b[0][i] for b in q) for i in range(3)],[max(b[1][i] for b in q) for i in range(3)]]
# ---- boiler (P)
BZ=121.; SBZ=117.6875                 # axis of the barrel (dome course) and of the smokebox, height above rail
X_BTS,X_FTS=-80.,148.                 # back and front tube sheets; tubes 228 long between them
R_JACKET=46.4                         # outside of the jacket on the dome course; box('boiler_shell','jacket') for the taper toward the front (radius about 41 at x=150)
X_DOME=-36.; Z_DOME_TOP=175.6; X_SANDBOX=46.; X_SMOKEBOX=(150.9,223.4); R_SMOKEBOX=41.0; X_STACK=184.; Z_STACK_TOP=180.
Z_MUD_BACK,Z_MUD_FRONT=69.,57.; X_THROAT=-126.; X_BACKHEAD=(-238.8,-261.9)   # the backhead leans: top at -238.8 (z 159), foot at -261.9 (z 69)
FIRE_DOOR=(-258.,0,98.875,19.2,18.8)   # x, y, z centre, width, height
# ---- running gear (P)
AXLES={'truck1':(225.,18),'truck2':(143.,18),'drv1':(83,40),'drv2':(0,40),'drv3':(-83,40),'trl':(-209.,25),'tnd1':(-348.,18),'tnd2':(-425.,18),'tnd3':(-560.,18),'tnd4':(-637.,18)}   # engine PRINTED for the K4s: Engineering 4 Aug 1916 p. 98 fig. 2 and 1 Sept 1916 plate XXII; tender from the printed 71 ft 10 in
_K=J['layout_K4s']; Y_MAINROD=_K['cyl_y']['v']; Y_SIDEROD=_K['siderod_y']['v']; Y_VALVE=Y_MAINROD+_K['valve_outboard']['v']; Y_GEAR=Y_VALVE+_K['gear_outboard']['v']; Y_UNION=Y_VALVE+1.5     # centre planes of the rods and of the valve gear: 44.5, 38, 50.5, 51.75, 52; from machine.json, printed there
CYL=(184.,-Y_MAINROD,41.); CHEST=(184.,-Y_VALVE,67.)                                  # centres of the right cylinder (bore 27) and its valve chest (12 in piston valve). Cylinder covers at x=184 -+ 20 to 28
# ---- frame and boxes (A unless in J)
Y_FRAME=(18.,24.); Z_FRAME_TOP=59.25; Z_FRAME_TOPRAIL_UNDER=53.5; Z_FRAME_LOWRAIL=(29.,33.75)  # over the drivers, PRINTED (Engineering, 1 Sept 1916, plate XXII; the lower rail is printed 4.75 deep, its height is scaled, with a pad .5 high and 7.5 long half way between the drivers); at the guide yoke 51, at the cylinders 47 with the bottom at 35.  # bar frame, 6 in wide, both sides
JAW=17.5; JAW_TOP=8.75; JAW_BOT=(8.875,10.9375)   # pedestal opening, PRINTED for the K4s (Engineering, 1 Sept 1916, plate XXII fig. 97): 8 3/4 each side of the axle at the top, z 53.5; at the foot, z 28.625, 8 7/8 ahead of it and 10 15/16 behind (taper 1 1/2 in 18 1/2: the wedge side). JAW is the width at the top. Frame builder makes jaws and binder; drivers makes shoe, wedge, box 15.5 wide
Z_BOX=(31.,49.5)                      # driving box foot and top; spring saddle stands on the top at z=49.5 (saddle and spring: frame builder)
# ---- joint faces between builders. "gives" = makes the named face; "takes" = fits to it and brings the bolts
PORTS=dict(
 boiler_smokebox  ="x=150.9: boiler gives jacket end and front ring; smokebox takes, brings its shell from x=150.9 and the double zigzag rivet row at x 153 to 162",
 smokebox_saddle  ="cylinder of radius 41.0 (R_SMOKEBOX; ring 39.25 inside and 1 thick, shell 3/4 lapped round it, J14 344) about z=117.6875, x 162 to 206, |y| to 29.5 on the smokebox and 31.7 at the lower edge of the flange (46 degrees from the bottom), corners 5 1/2: cylinders gives the saddle and brings the bolts through it",
 steam_pipe       ="cylinders gives a flat round face, normal up, at CHEST x and y, z=79.4, 14.5 dia, 8 studs of 1 in on a 12.5 circle. smokebox takes: outside steam pipe 7 id with its casing, up and into the smokebox side at (184,-36,122)",
 exhaust          ="cylinders gives a flat face normal up at (184,0,z=78.4), 20 dia; smokebox takes with the exhaust stand and nozzle",
 dry_pipe         ="boiler makes throttle, standpipe and dry pipe (8.5 id, z=150) up to x=149.9; firebox makes superheater header and elements from there; smokebox makes the two steam pipes from the header outlets at (166,-+16,146.7), normal +x, flange 11.5 dia, bore 7 (P, Locomotive Dictionary 1916 fig. 369) down to the outside steam pipe",
 firebox_boiler   ="boiler: everything outside x=-82 to 151, and the jacket, lagging, bands and washout plugs of the whole boiler back to x=-232. firebox: outer wrapper and throat plate, inner box, stays, mud ring, tubes, flues, both tube sheets, superheater, arch, grate, fire, ash pan",
 backhead         ="firebox gives the bare back head plate with its stay heads and the fire door ring; backhead builder brings the door and everything bolted on",
 guides           ="cylinders gives the back cover with two guide lugs at x=158.3, y=CYL, z=52; rods brings guides, guide yoke with its middle at x=125.5 (yoke bolted to the frame's outer face y=-24)",
 link_bracket     ="valvegear brings the link bracket x 35 to 58, bolted to the frame at y=-24 and hung from the running board at z=76",
 reverse_shaft    ="valvegear: shaft at (49.8,z=71.25) across the engine, its two bearings on top of the frame; reach rod from (53,-40..-49,94.5) back to the cab at x=-235, cased on the running board x -93 to 110, y -46 to -52, z 88 to 95 (S)",
 running_board    ="frontend: boards as box('running_boards'), |y| 47 to 60. Brackets from the boiler every 40 to 50 in. Under them the brakes builder hangs the main reservoirs x -106 to -24, y=-49.5, z=77, 18 dia; over them the mountings builder runs pipes",
 truck_centre     ="trucks gives the engine truck centre casting top at (184,0,z=35); cylinders takes with the saddle's centre pin",
 trailer_hinge    ="frame gives the hinge pin lug at (-107,0), ball at z 29.6; trucks takes with the radial frame of the trailing truck",
 drawbar          ="frame gives the rear deck casting with its drawbar pocket and the engine pin at DRAWBAR_PIN['engine'], safety bar pins at y -+ Y_SAFETY_BAR; tendertrucks brings drawbar, safety bars and the front of the tender frame at x=-306.5",
 cab_seat         ="cab: floor z=70, sides |y|=60, x -219 to -334, standing on frame's cab brackets at z=69",
 train_pipes      ="lane under the engine: brake pipe 1.25 in at y=-14, signal pipe .75 in at y=-17, both z=26, from the front hoses at (283,-14/-17,27) to x=-286 (brakes); tendertrucks carries them on at the same y and z to x=-660",
 cocks            ="four cylinder cocks with mouths at (172.2 and 198.6, y of CYL, 18.6): cylinders, with their rigging",
 injector         ="CHANGED 05:35 on evidence (Locomotive Dictionary 1916, D512, D563, D569; July 1914 p. 343, 344): both injectors stand on the back head INSIDE the cab at y=-+24.25, one double check valve between them above the fire door, and one feed pipe runs forward inside the boiler. backhead makes injectors, check valve, their steam pipes, the 2.75 in copper feed pipes and 3 in overflow pipes down through the cab deck to z=62 at (-268, -+30). mountings carries both on under the deck to the hose unions at (-314, -+38, 34) and the overflow mouths near the rail. tendertrucks makes the hoses. firebox makes the feed pipe inside, from the back head at (-242, 0, 146) over the crown stays to x=-80; boiler carries it on to x=60. No injector under the cab, no check valve on the barrel",
 sand             ="mountings: sand box at x 27.6 to 65.2 on the boiler top is boiler's; its traps and pipes to the rails ahead of drivers 1 and 2 are mountings'",
)
# ---- lanes on the near side, from the boiler outward, so that pipes do not meet: jacket surface +0 to 1.5: handrail posts and bands; +1.5 to 4: pipes of mountings; under the board z 60 to 76: brakes' air pipes at |y| 47 to 56, valvegear inside |y| 47 to 56 at x 20 to 160 only.
# ---- tender heights. PRINTED (Locomotive Dictionary 1916, figs 1763, 1861 to 1863, this road's own 7,000 gallon tender): coupler centre 35 above rail, sills 10 deep, front platform 58 above rail, drawbar 36.75 between pins. MEASURED on the July 1914 photograph (validation/photo/measured.txt; uncertainty of each point there): sill top 40.5, sill bottom 30.8, coping line 113.5; no print we have gives the height of the sills. The body stood 3 in lower until this was seen (faults-found.md L4). Overrides machine.json tender_K4s.deck_z=44, scaled to 4 in
TENDER_TRUCK_WB=77.; TENDER_TRUCK_CENTRES=(-386.5,-598.5); TENDER_FRAME=(-308.5,-659.5)   # P: figs 1763 and 1909 (truck wheelbase 6 ft 5, centres 17 ft 8, frame 29 ft 3, pin 6 in behind the front: wrong, see COUPLING below). Overrides machine.json tender_K4s truck_wb 66, truck_centres 226, front_axle_gap 136, which were scaled or without a recorded source
TENDER_DECK=41.; TENDER_TANK=(41.,105.)      # deck top; tank side bottom and top (beading and coal boards above that). The old tender solids lie 3 in too high for it
Z_BOARD_REAR=89.; Z_BOARD_FRONT=79.      # running board tops, high length and low length ahead of x 112. Scaled from the July 1914 photograph (tops read 89.4 and 79.65 +-.8, step 9.8); the step compared with the L1s side elevation, July 1914 p. 344 (9.6). The drawing of No. 1737 (Engineering, 4 Aug 1916, p. 98, fig. 2) gives 89 and 79. Was 90 and 82, then 80, on 24 Dec 2026
SILL=(30.5,40.5); Z_COUPLER=35.; TENDER_PLATFORM=66.   # sills bottom and top; front platform where the fireman stands, x -306.5 to -320.5: 5 ft 6 in PRINTED for the K4s (Engineering, 4 Aug 1916, p. 98, fig. 2), the photograph of 1737 agrees. The 58 of figs 1763, 1861 is the same tender behind another class
TENDER_DX=2.5                         # how far the whole tender was moved forward on 24 Dec 2026; files that keep their old numbers add it once
# Why it stands there. PRINTED: engine wheelbase 36 ft 2 in, engine and tender 71 ft 10 in (Railway Age Gazette, Mech. Ed., July 1914, p. 347), same tank and tender truck as the E6s (pp. 344, 345, 348). COMPUTED from these: trailing axle to first tender axle 862 - 434 - 289 = 139 in.
# COUPLING, corrected 24 Dec 2026: the printed 36 3/4 in of the drawbar (Locomotive Dictionary 1916, fig. 1854, E6s) runs between the OUTER ends of its two holes; with the 2 3/4 pins under pull the pin centres stand 34.0 apart. Engine frame end -294.25 and the sprung buffer's face 10 1/4 behind it, -304.5, printed for the K4s (Engineering, 4 Aug 1916, fig. 2); the tender's block is 4 thick (fig. 1790), so the tender's front stands at -308.5. Tender pin 11.8 behind that front, scaled +-.2 (fig. 1763); engine pin from it, 7.95 ahead of the frame end. The earlier 36.75, 16.5 and 6 were misread.
# THE PHOTOGRAPH of July 1914, with the tender left free in the camera's fit, has it 2.4 +- 1.4 in further back than this (validation/photo/camera.py). An earlier 7.3 was a wheel read 10 pixels wrong.
# MOVED 2 in back on 24 Dec 2026, when the axles of No. 1737 herself were read (truck 225, trailing -209). The photograph, fitted again, had wanted 2.4 +- 1.4; the buffer's printed place gives the same front of the tender. Figures in the lines above are from before that.
DRAWBAR_PIN=dict(engine=(-286.3,0,33),tender=(-320.3,0,33)); Y_SAFETY_BAR=12.5; SAFETY_PIN_TENDER=(-316.7,18.6); X_BUFFER=-304.5   # safety bar pins: engine |y| 12.5 printed, tender x and |y| scaled (fig. 1852)
SUBS='boiler smokebox firebox cylinders valvegear rods drivers frame frontend trucks brakes cab backhead tender tendertrucks mountings'.split()
EXPLODE=dict(boiler=(0,0,95),smokebox=(95,0,60),firebox=(-60,0,-0),cylinders=(70,-70,0),valvegear=(0,-150,20),rods=(0,-105,-10),drivers=(0,-55,-0),frame=(0,0,0),frontend=(120,-20,-10),trucks=(60,0,-60),brakes=(0,60,-70),cab=(-90,0,130),backhead=(-90,0,50),tender=(-190,0,70),tendertrucks=(-190,0,-20),mountings=(0,-60,165)) # inches; first guess, the picture-maker may better it
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]: print(n,box(n),NODES.get(n))
