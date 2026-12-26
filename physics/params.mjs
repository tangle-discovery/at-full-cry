import {K4S_GEAR,EARLIER_GEAR} from './valvegear.mjs';
import {inch,lb,psi} from './steam.mjs';
const ft2=0.09290304;
// clearance: L1s measured by the plant, 7.7 % (Bulletin 30 Table I); E6s published 10.4 %; K4s 8.3 % is inferred from the L1s cylinder ends over a 28 in stroke.
// tailD: 3 1/2 is printed for K4s and L1s in one table (Railway Age Gazette, Mech. Ed., March 1915, p. 113 fig. 9); the E6s keeps its own.
// One table per locomotive. The L1s and E6s run the SAME code with only published dimensions changed: that is the outside check.
// tubes: 237, the July 1914 print counted tube by tube; Engineering (London) 1916 prints 236. 1914 rules where the two differ.
export const K4S={ name:'K4s', number:'1737', title:'1737 at full cry', about:'Pennsylvania K4s, 1914.', letters:'PENNSYLVANIA', startMph:47.3,
  bore:27, stroke:28, rodD:4.5, tailD:3.5, clear:0.083, driver:80, gear:K4S_GEAR, valveD:12,
  nozzle:38.19, choke:17, stackTop:24, stackLen:70, grate:70, ashpan:7.8, hsFb:288.6, tubes:237, tubeOD:2.25, tubeW:.125, flues:40, flueOD:5.5, flueW:.148, tubeNeck:1.85, flueNeck:4.2, len:228, hsSh:1153.9,
  pBoiler:205, weight:305000, onDrivers:200000, tender:158000, vWater:13.6 };
export const L1S={...K4S, name:'L1s', number:'1165', title:'1165 at full cry', about:'Pennsylvania L1s, 1914.', startMph:28.3, stroke:30, driver:62, nozzle:38.08, hsSh:1171.6, weight:320700, onDrivers:240200, clear:.077, grate:70.27,
  gear:{...EARLIER_GEAR, crank:15, lap:.89, exh:.13, port:2.25, lapArm:2.19} };          // 6 in travel, 7/8 lap published; the rest of its gear is not, see note in validation
// E6s No. 51 (Bulletin 27; validation/data/E6s_dimensions.json). Exhaust clearance assumed equal: one standard valve served 14 classes.
export const E6S={...K4S, tubeNeck:undefined, flueNeck:undefined, name:'E6s', number:'51', title:'51 at full cry', about:'Pennsylvania E6s, 1914.', startMph:46.9, clear:.104, bore:23.5, stroke:26, rodD:4, tailD:3.25, nozzle:28.27, choke:18.5, stackTop:20, grate:55.79, hsFb:195.7, tubes:242, tubeOD:2, flues:36, flueOD:5.375, len:179.71, hsSh:721, weight:240000, onDrivers:133100,
  gear:{...EARLIER_GEAR, crank:13, rod:135.875, eccRod:55, bar:91.78125, foot:17, footOff:4.1, lapArm:3.5, valveArm:25, valveZ:25, trZ:16.5, union:13.125, liftLink:13.1875} };
// ---- MAKE IT YOURS -------------------------------------------------------------------------------------------------
// Uncomment this, change what you like, point ENGINE at it, and run `node page/build.mjs`. Lengths in inches, areas in square feet, weights in pounds.
// const MINE={...K4S, name:'Mud Hen', number:'3062', title:'Mud Hen 3062', about:'A freight engine that never was.', letters:'MUD HEN LINES', startMph:28, driver:62, bore:30, stroke:30, hsSh:1 };
export const ENGINE=ready(K4S);                  // the engine on the page
function ready(P){ return {...P, gear:{...P.gear, crank:P.stroke/2}}; }   // the crank is half the stroke, so you only have to change one of them
export const CAL={
  // cylinders: handbook values, not fitted. cdPort sharp-edged port; hCyl wall film at 5 bar, W/m2K; hWet times that where the wall is colder than boiling and the steam condenses on it (handbook film condensation, about 10 kW/m2K; it matters only in engines without superheat); perim open share of the port ring: 29.94 in of 37.7 measured on the L1s (Bulletin 30); kPipe boiler to branch pipe, dp = K m2 v: least squares on eleven L1s runs of Bulletin 30, same boiler
  cdPort:0.62, cdNoz:0.95, hCyl:1200, hWet:8, perim:0.794, kPipe:17700, kChest:0,
  // gas side: fitted to the L1s curves of Bulletin 28 and the gas flow of eight L1s runs (Vincent 1938), nothing from the K4s (validation/fit_boiler.mjs). Fitted again on 24 December with the tube necks in, same L1s runs: only kLoss moved, 1.30 to 1.23; the other nine came back within the spread between starts
  spark:0.424, sparkN:1.10, lambdaMin:1.24, kTube:1.57, kSh:0.423, epsF:0.417, kGrate:5.45, kFront:10.7, kLoss:1.23, kAsh:3.40,
  // jet: jetEff on eight L1s runs with the lugged nozzle (validation/vincent.mjs fit), jetPlain on the one L1s run with a plain nozzle (same script). No K4s run is used.
  jetEff:0.860, jetPlain:0.708, diffEff:0.96 };
export {inch,lb,psi,ft2};
