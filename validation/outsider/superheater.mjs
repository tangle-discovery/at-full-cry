// Superheated-steam temperature that boiler.mjs gives as the steam flow falls, everything else held. node validation/outsider/superheater.mjs
import {gas,geometry} from '../../physics/boiler.mjs'; import {K4S,CAL} from '../../physics/params.mjs'; import * as S from '../../physics/steam.mjs';
const X=geometry(K4S), pB=218*S.psi; for(const [ma,mc] of [[7,.75],[4.5,.45],[1.5,.13]]) console.log(`air ${ma} kg/s coal ${mc} kg/s: `+[6,4,2,1.5,1,.7,.5,.4,.3,.2,.15,.1,.06].map(ms=>{const r=gas(K4S,CAL,X,ma,mc,ms,pB); return `${ms}kg/s ${(r.Tsh-273.15).toFixed(0)}C`;}).join('  '));
