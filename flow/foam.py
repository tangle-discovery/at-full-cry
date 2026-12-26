"""One way of writing OpenFOAM 2412 cases for everything here, so that the solver tested on published experiments is the solver used on the machine.
Steady: rhoSimpleFoam, compressible, transonic pressure equation, SIMPLEC, under-relaxation .6 on U, h, k, omega. Unsteady: rhoPimpleFoam. Turbulence k-omega SST with blended wall functions.
Convection: second-order upwind for momentum, limited linear for energy, pressure flux and kinetic energy, first-order upwind for k and omega. Gradients cell-limited.
Pressures at an inlet are raised over the first 200 to 600 steps; an outlet holds the static pressure where flow leaves and the total where it comes back.
Gas: perfect, constant cp, Sutherland viscosity. Error against real steam: gasmodel.py. Cells outside 120 to 1500 K are held there; this only acts in the first steps.
Big fields stay in ~/flowrun, outside the repository. Environment: FLOW_RU relaxation, FLOW_SOLVER."""
import os, subprocess, re, json, sys, math, time
import numpy as np
FARM = int(os.environ.get('FARM_CPUS', 0)); RUN = os.path.abspath('flowrun') if FARM else os.path.expanduser('~/flowrun'); INCH = .0254; PSI = 6894.757; ATM = 101325.; LB = .45359237; INH2O = 249.09; R0 = 8314.46
# gases: molar mass, cp = cp + cp1 (T-300), Sutherland. Error against real steam: gasmodel.py
AIR = dict(W=28.96, cp=1005., As=1.458e-6, Ts=110.4)
STEAM = dict(W=18.015, cp=2000., As=2.42e-6, Ts=1110.)       # superheated, 1 to 2 bar
FLUE = dict(W=28.87, cp=1005., cp1=.33, As=1.50e-6, Ts=120.)           # smokebox gas, R 288 as in physics/boiler.mjs
FOAM = os.path.expanduser('~/shop/bin/foam'); FOAM = FOAM if os.path.exists(FOAM) else 'foam'
def of(cmd, case, log=None, check=True, np_=1):
    log = log or 'log.' + cmd.split()[0]
    # always through the shop's foam command: it starts the real parallel library and mends the packaged transpose of a tensor field, without which friction is wrong wherever there is a z direction
    for again in range(6):          # on a crowded machine the environment sometimes opens without its commands (exit 127, 'not found'); nothing has run then, so ask again
        r = subprocess.call(['bash', '-c', f'cd {case} && {FOAM} -n {np_} {cmd}'], stdout=open(f'{case}/{log}', 'a' if log == 'log.' + SOLVER else 'w'), stderr=subprocess.STDOUT, env=dict(os.environ, PATH=os.path.expanduser('~/shop/bin') + ':' + os.environ['PATH'], **({'FOAM_AS_SHIPPED': '1'} if cmd.split()[0] in ('surfaceFeatureExtract', 'topoSet') else {})))          # these two only pick edges and cells and cannot load the mend; every solver runs mended
        if r != 127: break
        time.sleep(3 + 4 * again)
    if check and r: raise RuntimeError(f'{cmd}: exit {r}, see {log} of {case}')
    return r
def hdr(cls, obj): return f'FoamFile{{version 2.0;format ascii;class {cls};object {obj};}}\n'
def put(case, path, cls, body):
    p = f'{case}/{path}'; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(hdr(cls, os.path.basename(p)) + body)
RU = float(os.environ.get('FLOW_RU', .6)); SOLVER = os.environ.get('FLOW_SOLVER', 'rhoSimpleFoam'); TRANS = os.environ.get('FLOW_TRANSONIC', 'yes')
def thermo(case, gas):
    put(case, 'constant/thermophysicalProperties', 'dictionary', f'thermoType{{type hePsiThermo;mixture pureMixture;transport sutherland;thermo hConst;equationOfState perfectGas;specie specie;energy {ENERGY or ('sensibleInternalEnergy' if SOLVER == 'rhoCentralFoam' else 'sensibleEnthalpy')};}}\ndpdt {"no" if SOLVER == "rhoSimpleFoam" else "yes"};mixture{{specie{{molWeight {gas["W"]};}}thermodynamics{{Cp {gas["cp"]};Hf 0;}}transport{{As {gas["As"]};Ts {gas["Ts"]};}}}}\n')
    put(case, 'constant/turbulenceProperties', 'dictionary', f'simulationType RAS;RAS{{RASModel {TURB};turbulence on;printCoeffs off;}}\n')
TURB = 'kOmegaSST'; ENERGY = os.environ.get('FLOW_ENERGY')          # dpdt: the work of compression; needed in every unsteady run (slide_test.py closed fails without it)
def system(case, end, write, lts=True, Co=.5, dt=1e-6, funcs='', maxDt=1., outer=1, ncorr=2, purge=2, start='latestTime', np_=1):
    simple = SOLVER == 'rhoSimpleFoam'
    put(case, 'system/controlDict', 'dictionary', f'application {SOLVER};startFrom {start};startTime 0;stopAt endTime;endTime {end};deltaT {1 if lts else dt};writeControl {"timeStep" if lts else "adjustable"};writeInterval {write};purgeWrite {purge};writeFormat binary;writePrecision 10;timePrecision 10;runTimeModifiable yes;adjustTimeStep {"no" if lts else "yes"};maxCo {Co};maxDeltaT {maxDt};rDeltaTSmoothingCoeff .1;\nfunctions{{{funcs}}}\n')
    B = 'bounded ' if lts and SOLVER != 'rhoCentralFoam' else ''
    put(case, 'system/fvSchemes', 'dictionary', f'ddtSchemes{{default {"steadyState" if simple else "localEuler" if lts else "Euler"};}}gradSchemes{{default cellLimited Gauss linear 1;}}\nfluxScheme Kurganov;'
        f'divSchemes{{default none;div(phi,U) {B}Gauss linearUpwindV grad(U);div(phid,p) Gauss limitedLinear 1;div(phiv,p) Gauss limitedLinear 1;div(phi,K) {B}Gauss limitedLinear 1;div(meshPhi,p) Gauss linear;div(phi,Ekp) {B}Gauss limitedLinear 1;div(phi,h) {B}Gauss limitedLinear 1;div(phi,e) {B}Gauss limitedLinear 1;div(phi,k) {B}Gauss upwind;div(phi,omega) {B}Gauss upwind;div(phi,epsilon) {B}Gauss upwind;div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear;div(tauMC) Gauss linear;}}\n'
        'laplacianSchemes{default Gauss linear limited corrected .5;}interpolationSchemes{default linear;reconstruct(rho) vanLeer;reconstruct(U) vanLeerV;reconstruct(T) vanLeer;}snGradSchemes{default limited corrected .5;}wallDist{method meshWave;}\n')
    con = os.environ.get('FLOW_CONS', 'yes'); rel = ('fields{p .3;rho .05;}equations{p 1;U .7;h .5;"(k|omega|epsilon)" .7;}' if con == 'no' else f'fields{{p 1;rho 1;}}equations{{p 1;U {RU};h {RU};"(k|omega|epsilon)" {RU};}}') if simple else 'equations{".*" 1;}'
    put(case, 'system/fvSolution', 'dictionary', 'solvers{"(p|pcorr)"{solver GAMG;smoother symGaussSeidel;tolerance 1e-9;relTol .1;}"(p|pcorr)Final"{$p;relTol .01;}"rho.*"{solver diagonal;}"(U|h|k|omega|epsilon|e)"{solver smoothSolver;smoother symGaussSeidel;tolerance 1e-10;relTol .05;}"(U|h|k|omega|epsilon|e)Final"{$U;relTol .05;}}\n'
        f'SIMPLE{{transonic {TRANS};consistent {con};nNonOrthogonalCorrectors 0;pMin 2000;pMax 3e6;}}PIMPLE{{momentumPredictor yes;transonic {TRANS};nOuterCorrectors {outer};nCorrectors {ncorr};nNonOrthogonalCorrectors 0;maxCo {Co};rDeltaTSmoothingCoeff .1;rDeltaTDampingCoeff 1;maxDeltaT {maxDt};pMin 2000;pMax 3e6;}}\nrelaxationFactors{{{rel}}}\n')
    put(case, 'constant/fvOptions', 'dictionary', 'lim{type limitTemperature;active yes;limitTemperatureCoeffs{selectionMode all;min 120;max 1500;}}\n')          # a guard for the first steps; every report counts the cells it still holds at the end
    put(case, 'system/decomposeParDict', 'dictionary', f'numberOfSubdomains {np_};method scotch;\n')
DIM = dict(p='[1 -1 -2 0 0 0 0]', U='[0 1 -1 0 0 0 0]', T='[0 0 0 1 0 0 0]', k='[0 2 -2 0 0 0 0]', omega='[0 0 -1 0 0 0 0]', epsilon='[0 2 -3 0 0 0 0]', nut='[0 2 -1 0 0 0 0]', alphat='[1 -1 -1 0 0 0 0]')
def fields(case, init, bcs, species=(), d='0'):
    """bcs: patch -> dict(kind=..., ...). kinds: wall, ptot (p0,T0,Y,gamma,L), mdot (m,T,Y,L), pout (p,T,Y), sym, wedge, empty, axis"""
    F = {f: {} for f in ['p', 'U', 'T', 'k', 'omega', 'nut', 'alphat'] + list(species)}
    for pt, b in bcs.items():
        K = b['kind']; Y = b.get('Y', {}); L = b.get('L', .01); I = b.get('I', .05); calc = 'type calculated;value uniform 0;'
        if K in ('sym', 'wedge', 'empty'):
            t = {'sym': 'symmetryPlane'}.get(K, K); [F[f].__setitem__(pt, f'type {t};') for f in F]; continue
        if K == 'acmi': [F[f].__setitem__(pt, 'type cyclicACMI;' + ('value uniform (0 0 0);' if f == 'U' else 'value uniform 1;')) for f in F]; continue
        F['nut'][pt] = F['alphat'][pt] = calc
        if K == 'wall':
            F['p'][pt] = F['T'][pt] = 'type zeroGradient;'; F['U'][pt] = f'type {b.get("U", "noSlip")};' + (b.get('Ux', '')); F['k'][pt] = 'type kqRWallFunction;value uniform 1;'; F['omega'][pt] = 'type omegaWallFunction;blended true;value uniform 1e4;'
            F['nut'][pt] = 'type nutUSpaldingWallFunction;value uniform 0;'; F['alphat'][pt] = 'type compressible::alphatWallFunction;Prt .85;value uniform 0;'; [F[s].__setitem__(pt, 'type zeroGradient;') for s in species]; continue
        ys = {s: Y.get(s, 0.) for s in species}
        if K == 'ptot':
            F['p'][pt] = f'type totalPressure;rho none;psi thermo:psi;gamma {b["gamma"]};p0 uniform {b["p0"]};value uniform {b["p0"]};' if 'ramp' not in b else f'type uniformTotalPressure;rho none;psi thermo:psi;gamma {b["gamma"]};p0 table ((0 {b["ramp"][0]})({b["ramp"][1]} {b["p0"]})(1e9 {b["p0"]}));value uniform {b["ramp"][0]};'; F['U'][pt] = 'type pressureInletOutletVelocity;value uniform (0 0 0);'
            F['T'][pt] = f'type totalTemperature;psi thermo:psi;gamma {b["gamma"]};T0 uniform {b["T0"]};value uniform {b["T0"]};'
        elif K == 'mdot':
            F['p'][pt] = 'type zeroGradient;'; F['U'][pt] = b.get('Uraw') or f'type flowRateInletVelocity;massFlowRate {b["m"]};extrapolateProfile no;rhoInlet .5;value uniform (0 0 0);'; F['T'][pt] = f'type fixedValue;value uniform {b["T"]};'
        elif K == 'pout':
            F['p'][pt] = f'type uniformTotalPressure;rho none;psi thermo:psi;gamma 1.33;p0 table ({"".join("(%g %g)" % q for q in b["tab"])});value uniform {b["p"]};' if 'tab' in b else f'type totalPressure;rho none;psi thermo:psi;gamma 1.33;p0 uniform {b["p"]};value uniform {b["p"]};' if not b.get('wave') else f'type waveTransmissive;psi thermo:psi;gamma 1.3;fieldInf {b["p"]};lInf {b["wave"]};value uniform {b["p"]};'; F['U'][pt] = 'type pressureInletOutletVelocity;value uniform (0 0 0);'; F['T'][pt] = f'type inletOutlet;inletValue uniform {b["T"]};value uniform {b["T"]};'
        io = 'inletOutlet;inletValue' if K == 'pout' else 'fixedValue;value'
        for s in species: F[s][pt] = f'type inletOutlet;inletValue uniform {ys[s]};value uniform {ys[s]};'
        k = 1.5 * (I * b.get('Uref', 50.)) ** 2; w = k ** .5 / (.548 * .07 * L)      # the same formulas as OpenFOAM's inlet types, at a named speed, so that still gas at the start does no harm
        F['k'][pt] = f'type inletOutlet;inletValue uniform {k:.5g};value uniform {k:.5g};'; F['omega'][pt] = f'type inletOutlet;inletValue uniform {w:.5g};value uniform {w:.5g};'
    I0 = dict(p=ATM, T=300., U='(0 0 0)', k=1., omega=1e4, nut=0, alphat=0); I0.update(init)
    for f, B in F.items():
        put(case, f'{d}/{f}', 'volVectorField' if f == 'U' else 'volScalarField', f'dimensions {DIM.get(f, "[0 0 0 0 0 0 0]")};internalField uniform {I0.get(f, 0.)};\nboundaryField{{' + ''.join(f'{q}{{{v}}}' for q, v in B.items()) + '}\n')
def flow_fn(patches):  # mass flow, and averaged pressure, through patches, every step
    return ''.join(f'm_{p}{{type surfaceFieldValue;libs (fieldFunctionObjects);regionType patch;name {p};operation sum;fields (phi);writeFields no;log no;writeControl timeStep;writeInterval 10;}}p_{p}{{type surfaceFieldValue;libs (fieldFunctionObjects);regionType patch;name {p};operation areaAverage;fields (p);writeFields no;log no;writeControl timeStep;writeInterval 10;}}' for p in patches)
def tail(case, fn, col=1):
    import glob
    X = []
    for f in sorted(glob.glob(f'{case}/postProcessing/{fn}/*/surfaceFieldValue*.dat'), key=lambda f: float(f.split('/')[-2])): X += [[float(v) for v in l.replace('(', ' ').replace(')', ' ').split()] for l in open(f) if l[0] != '#']
    return np.array(X)
def mesh2d(case, build, axi=False, angle=2.5, depth=.01, layers=None):
    """build(gmsh, occ) draws the plane x,y (y radius when axi) and returns (surface tags, {patch: test(xm,ym)->bool in order}, size callback); one layer deep, or a wedge; layers: heights as shares of depth, from the middle plane to a side wall, for a true third dimension"""
    import gmsh, shutil
    shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/system')          # always from nothing: an old end time would be handed back as a new result
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.model.add('m'); occ = gmsh.model.occ; surf, patches, size = build(gmsh, occ); occ.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeExtendFromBoundary', 0); gmsh.option.setNumber('Mesh.MeshSizeFromPoints', 0); gmsh.option.setNumber('Mesh.Algorithm', 8); gmsh.option.setNumber('Mesh.RecombinationAlgorithm', 1); gmsh.option.setNumber('Mesh.MshFileVersion', 2.2)
    a = math.radians(angle); s2 = [(2, s) for s in surf]
    if axi: occ.rotate(s2, 0, 0, 0, 1, 0, 0, -a / 2); ex = occ.revolve(s2, 0, 0, 0, 1, 0, 0, a, [1], recombine=True)
    else: ex = occ.extrude(s2, 0, 0, depth, [1] * len(layers) if layers is not None else [1], list(layers) if layers is not None else [], recombine=True)
    occ.synchronize(); gmsh.model.mesh.setSizeCallback(lambda d, t, x, y, z, lc: size(x, math.hypot(y, z) if axi else y)); [gmsh.model.mesh.setRecombine(2, s) for s in surf]
    vols = [t for d, t in gmsh.model.getEntities(3)]; bnd = {}; ends = {-1: [], 1: []}
    for d, t in gmsh.model.getBoundary([(3, v) for v in vols], combined=True, oriented=False):
        x, y, z = occ.getCenterOfMass(2, t); bb = gmsh.model.getBoundingBox(2, t); flat = False
        if axi:
            n = None; lo, hi = gmsh.model.getParametrizationBounds(2, t); n = gmsh.model.getNormal(t, [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2])
            for s in (-1, 1): 
                N = np.array([0, -s * math.sin(a / 2), math.cos(a / 2)])
                if abs(abs(np.dot(n, N)) - 1) < 1e-9 and abs(np.dot(N, (x, y, z))) < 1e-9: ends[s].append(t); flat = True
        else:
            if bb[5] - bb[2] < depth / 10: ends[-1 if z < depth / 2 else 1].append(t); flat = True
        if flat: continue
        r = math.hypot(y, z)
        for q, f in patches.items():
            if f(x, r if axi else y, bb): bnd.setdefault(q, []).append(t); break
        else: raise RuntimeError(f'no patch for face at {x:.4f} {r:.4f}')
    [gmsh.model.setPhysicalName(2, gmsh.model.addPhysicalGroup(2, T), q) for q, T in list(bnd.items()) + [('back' if layers is None else 'symz', ends[-1]), ('front' if layers is None else 'wall_side', ends[1])]]; gmsh.model.setPhysicalName(3, gmsh.model.addPhysicalGroup(3, vols), 'fluid')
    gmsh.model.mesh.generate(3); gmsh.write(f'{case}/m.msh'); gmsh.finalize(); system(case, 1, 1); of('gmshToFoam m.msh', case, 'log.gmshToFoam')
    retype(case, {**{q: 'patch' for q in bnd}, **{q: 'wall' for q in bnd if q.startswith('wall')}, **{q: 'symmetryPlane' for q in bnd if q.startswith('sym')}, **({'symz': 'symmetryPlane', 'wall_side': 'wall'} if layers is not None else {'back': 'wedge' if axi else 'empty', 'front': 'wedge' if axi else 'empty'})})
    of('checkMesh', case, 'log.checkMesh', check=False); s = open(f'{case}/log.checkMesh').read(); return int(re.search(r'cells:\s+(\d+)', s)[1])
def retype(case, T):
    f = f'{case}/constant/polyMesh/boundary'; s = open(f).read()
    for q, t in T.items(): s = re.sub(r'(\n\s*' + q + r'\s*\n\s*\{\s*\n\s*type\s+)\w+;(\s*\n\s*physicalType\s+\w+;)?', lambda m: m[1] + t + ';', s)
    open(f, 'w').write(s)
def sett(case, f, **kw):
    p = f'{case}/system/{f}'; s = open(p).read()
    for k, v in kw.items(): s = re.sub(r'(?<![A-Za-z])' + k + r' [^;]*;', f'{k} {v};', s)
    open(p, 'w').write(s)
START = [(60, 2e-7, .2), (150, 2e-6, .3), (300, 2e-5, .4)]                # (until step, longest local step s, Courant): the jet starts against still gas
def check_patches(case):
    "a patch named wall... is a wall and nothing else is; every patch has its condition. The turbulence model measures its distance from whatever is typed wall"
    b = dict(re.findall(r'\n\s+(\w+)\s*\n\s+\{\s*\n\s*type\s+(\w+);', open(case + '/constant/polyMesh/boundary').read())); u = open(case + '/0/U', 'rb').read().split(b'boundaryField')[1].decode(); have = set(re.findall(r'(\w+)\{type', u))
    bad = [q for q, t in b.items() if q.startswith('wall') != (t == 'wall')]; assert not bad, f'patches of the wrong type: {bad}'; assert b and set(b) == have, f'patches {sorted(b)}, conditions {sorted(have)}'
def solve(case, np_=3, end=None, maxDt=1e-3, Co=float(os.environ.get('FLOW_CO', .5)), start=os.environ.get('FLOW_START') == '1'):
    "steady: three gentle stages, then the run"
    check_patches(case)
    if np_ > 1: of('decomposePar -force', case, 'log.decomposePar')
    for e, d, c in (START if start else []): sett(case, 'controlDict', endTime=e, maxDeltaT=d, maxCo=c); sett(case, 'fvSolution', maxDeltaT=d, maxCo=c); of(SOLVER, case, np_=np_)
    if end: sett(case, 'controlDict', endTime=end, maxDeltaT=maxDt, maxCo=Co); sett(case, 'fvSolution', maxDeltaT=maxDt, maxCo=Co)
    return of(SOLVER, case, np_=np_)
